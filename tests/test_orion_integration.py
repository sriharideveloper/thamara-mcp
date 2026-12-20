"""Tests for Orion Finance × skfolio sandbox integration kit (zero weights, deterministic)."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORION_DIR = os.path.join(ROOT, "integrations", "orion-skfolio")
sys.path.insert(0, ORION_DIR)
sys.path.insert(0, os.path.join(ROOT, "sdk"))

import benchmark_vs_skfolio  # noqa: E402
from orion_risk_oracle import (  # noqa: E402
    ThamaraVaultRiskAdapter,
    apply_vault_circuit_breaker,
    commit_price_matrix,
)


class _StubPortfolioClient:
    base_url = "https://thamara.onrender.com"
    api_key = "thm_eval_stub"

    def __init__(self, stress: bool = False):
        self.stress = stress

    def portfolio(self, assets, dd_throttle=0.22, dd_strength=1.5, max_weight=0.35, band=0.0):
        n = len(assets)
        w = {a["symbol"]: round(min(max_weight, 0.9 / n), 4) for a in assets}
        per_asset = {}
        for i, a in enumerate(assets):
            per_asset[a["symbol"]] = {
                "weight": w[a["symbol"]],
                "ewma_vol": 0.015,
                "cvar_95_daily": 0.032,
                "p_dd_h16": 0.80 if (self.stress and i == n - 1) else (0.52 if self.stress else 0.12),
            }
        core = {
            "model": "thamara-v14-s30m",
            "n_bars_aligned": min(len(a["closes"]) for a in assets),
            "cash_weight": round(max(0.0, 1.0 - sum(w.values())), 4),
            "weights": w,
            "assets": per_asset,
        }
        core["forecast_hash"] = hashlib.sha256(json.dumps(core, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        core["latency_ms"] = 18.4
        return core


def _panel(n: int = 160):
    t0 = dt.datetime(2026, 11, 1, 0, 0, tzinfo=dt.timezone.utc)
    bars = {}
    for sym, p0 in (("BTC/USD", 88000.0), ("ETH/USD", 3000.0), ("SOL/USD", 170.0)):
        px = p0
        rows = []
        for i in range(n):
            px = round(px * math.exp(0.003 * math.sin(i * 0.2)), 4)
            rows.append([(t0 + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:00"), px, px, 100.0, px * 0.99])
        bars[sym] = rows
    return bars


def test_orion_adapter_privacy_attestation_and_circuit_breaker():
    prices = {
        "SPY": [500.0 + i * 0.3 for i in range(80)],
        "TLT": [92.0 + math.sin(i * 0.2) for i in range(80)],
        "BTC": [60000.0 - i * 10.0 for i in range(80)],
    }
    adapter = ThamaraVaultRiskAdapter(
        client=_StubPortfolioClient(stress=True),
        max_weight=0.35,
        max_single_dd_prob=0.65,
        max_portfolio_dd_prob=0.45,
        stress_cash_floor=0.50,
    )
    adapter.fit(prices, vault_id="orion-dt-test", include_weights_in_public_receipt=False)

    # BTC vetoed due to p_dd_h16=0.80 >= 0.65; portfolio stress forces >=50% cash reserve
    assert adapter.weights_["BTC"] == 0.0
    assert adapter.cash_weight_ >= 0.50 - 1e-6
    assert any("asset_dd_veto:BTC" in ev for ev in adapter.guardrail_events_)
    assert any("portfolio_stress_cash_floor" in ev for ev in adapter.guardrail_events_)

    att = adapter.last_attestation_
    assert att is not None and att["thamara_hash_verified"] is True
    assert "weights" not in att and len(att["weights_sha256"]) == 64
    assert len(att["input_commitment_sha256"]) == 64
    assert len(att["attestation_sha256"]) == 64
    # Confirm raw price values never leak into public attestation JSON
    blob = json.dumps(att)
    assert "60000.0" not in blob and "500.0" not in blob


def test_orion_commit_matrix_deterministic():
    a = [{"symbol": "SPY", "kind": "eq1d", "closes": [100.0, 101.0, 102.0]}]
    assert commit_price_matrix(a) == commit_price_matrix(a)


def test_apply_circuit_breaker_respects_turnover_band():
    w, cash, events = apply_vault_circuit_breaker(
        {"SPY": 0.31, "TLT": 0.29},
        0.40,
        {"SPY": {"p_dd_h16": 0.1}, "TLT": {"p_dd_h16": 0.1}},
        prev_weights={"SPY": 0.30, "TLT": 0.30},
        rebalance_band=0.02,
    )
    assert w == {"SPY": 0.3, "TLT": 0.3} and cash == 0.4 and events == []


def test_orion_walkforward_benchmark_runs_cleanly():
    res = benchmark_vs_skfolio.run_benchmark(
        _panel(n=180),
        symbols=("BTC/USD", "ETH/USD", "SOL/USD"),
        window=80,
        step_bars=16,
        max_steps=4,
        client=_StubPortfolioClient(stress=False),
    )
    assert res["n_rebalances"] == 4
    assert {"thamara_vault", "equal_weight", "inv_vol"} <= set(res["results"])
    assert res["last_attestation"]["thamara_hash_verified"] is True
