"""Orion Finance × skfolio-compatible Sandbox Adapter for Thamara Risk Oracle.

Zero required dependencies beyond Python 3.9+ stdlib (optional scikit-learn / skfolio BaseEstimator
mixin when installed). Designed for institutional onchain vaults that need:
  1. Calibrated forward tail-loss (CVaR 95), drawdown odds (P_dd_h16), and cash-throttled weights.
  2. Privacy-preserving, SHA-256 verifiable rebalance attestations (no raw prices or alpha leaked).
  3. Deterministic crash circuit-breakers before smart-contract vault execution.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import sys
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if os.path.join(_ROOT, "sdk") not in sys.path:
    sys.path.insert(0, os.path.join(_ROOT, "sdk"))

from thamara import ThamaraClient  # noqa: E402


def _canonical_json(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def commit_price_matrix(assets: Sequence[Mapping[str, Any]]) -> str:
    """Compute a privacy-preserving SHA-256 commitment of input asset series.

    Onchain vaults / digital twins can publish this commitment alongside the Thamara
    forecast_hash to prove point-in-time evaluation without exposing raw strategy data.
    """
    payload = [
        {
            "symbol": str(a["symbol"]),
            "kind": str(a.get("kind", "eq1d")),
            "n_bars": len(a["closes"]),
            "series_sha256": _sha256_hex(_canonical_json([round(float(x), 8) for x in a["closes"]])),
        }
        for a in assets
    ]
    return _sha256_hex(_canonical_json(payload))


def apply_vault_circuit_breaker(
    weights: Mapping[str, float],
    cash_weight: float,
    per_asset_risk: Mapping[str, Mapping[str, float]],
    *,
    max_single_dd_prob: float = 0.65,
    max_portfolio_dd_prob: float = 0.45,
    max_weight: float = 0.35,
    stress_cash_floor: float = 0.50,
    prev_weights: Optional[Mapping[str, float]] = None,
    rebalance_band: float = 0.0,
) -> Tuple[Dict[str, float], float, List[str]]:
    """Enforce hard institutional vault risk guardrails on top of Thamara weights."""
    reasons: List[str] = []
    out: Dict[str, float] = {s: max(0.0, min(max_weight, float(w))) for s, w in weights.items()}

    # 1. Per-asset tail-crash veto: halve/zero assets whose h16 drawdown risk exceeds mandate limit
    for sym in list(out.keys()):
        p_dd = float(per_asset_risk.get(sym, {}).get("p_dd_h16", 0.0))
        if p_dd >= max_single_dd_prob:
            if out[sym] > 0.0:
                reasons.append(f"asset_dd_veto:{sym}:{p_dd:.3f}>={max_single_dd_prob:.2f}")
            out[sym] = 0.0

    # 2. Optional turnover hysteresis band around prior vault weights
    if prev_weights and rebalance_band > 0.0:
        for sym, w in list(out.items()):
            w_prev = float(prev_weights.get(sym, 0.0))
            if abs(w - w_prev) < rebalance_band:
                out[sym] = w_prev

    # 3. Portfolio-level stress check -> enforce minimum defensive cash reserve
    total_w = sum(out.values())
    if total_w > 1e-9:
        w_avg_dd = sum(
            (out[s] / total_w) * float(per_asset_risk.get(s, {}).get("p_dd_h16", 0.0))
            for s in out
        )
    else:
        w_avg_dd = 0.0

    max_invested = max(0.0, 1.0 - max(0.0, float(cash_weight)))
    if w_avg_dd >= max_portfolio_dd_prob:
        cap_invested = max(0.0, 1.0 - stress_cash_floor)
        if cap_invested < max_invested:
            reasons.append(f"portfolio_stress_cash_floor:{w_avg_dd:.3f}>={max_portfolio_dd_prob:.2f}")
            max_invested = cap_invested

    max_invested = min(1.0, max_invested)
    if total_w > max_invested and total_w > 1e-9:
        scale = max_invested / total_w
        out = {s: round(w * scale, 6) for s, w in out.items()}
    else:
        out = {s: round(w, 6) for s, w in out.items()}

    final_cash = round(max(0.0, 1.0 - sum(out.values())), 6)
    return out, final_cash, reasons


def build_rebalance_attestation(
    vault_id: str,
    assets: Sequence[Mapping[str, Any]],
    api_response: Mapping[str, Any],
    *,
    final_weights: Mapping[str, float],
    final_cash_weight: float,
    guardrail_events: Sequence[str],
    include_weights_in_public_receipt: bool = True,
) -> Dict[str, Any]:
    """Build a verifiable, zero-PII vault rebalance attestation for Orion's sandbox/digital twin.

    Never stores raw historical prices. Set `include_weights_in_public_receipt=False` to emit a
    privacy-preserving commitment (`weights_sha256`) instead of revealing live allocations.
    """
    hash_ok = ThamaraClient.verify_hash(dict(api_response))
    if not hash_ok:
        raise RuntimeError("Thamara forecast_hash verification failed; refusing to attest rebalance.")

    weights_obj = {s: round(float(w), 6) for s, w in sorted(final_weights.items())}
    body: Dict[str, Any] = {
        "schema": "thamara.orion.vault-attestation.v1",
        "vault_id": vault_id,
        "asof_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "model": api_response.get("model"),
        "n_bars_aligned": api_response.get("n_bars_aligned"),
        "input_commitment_sha256": commit_price_matrix(assets),
        "thamara_forecast_hash": api_response["forecast_hash"],
        "thamara_hash_verified": True,
        "weights_sha256": _sha256_hex(_canonical_json({"weights": weights_obj, "cash_weight": round(float(final_cash_weight), 6)})),
        "guardrail_events": list(guardrail_events),
        "summary_risk": {
            "n_assets": len(assets),
            "cash_weight": round(float(final_cash_weight), 6),
            "max_p_dd_h16": round(max((float(v.get("p_dd_h16", 0.0)) for v in api_response.get("assets", {}).values()), default=0.0), 4),
            "mean_cvar_95_daily": round(
                sum(float(v.get("cvar_95_daily", 0.0)) for v in api_response.get("assets", {}).values())
                / max(len(api_response.get("assets", {})), 1),
                6,
            ),
        },
        "disclaimer": "Informational probabilistic risk attestation only; not investment advice.",
    }
    if include_weights_in_public_receipt:
        body["weights"] = weights_obj
    body["attestation_sha256"] = _sha256_hex(_canonical_json(body))
    return body


class ThamaraVaultRiskAdapter:
    """Drop-in risk engine adapter following skfolio / scikit-learn fit-predict conventions.

    Accepts any price matrix `X` (2D array-like or pandas DataFrame of shape `[T, N_assets]`).
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = "https://thamara.onrender.com",
        kind: str = "eq1d",
        dd_throttle: float = 0.22,
        dd_strength: float = 1.5,
        max_weight: float = 0.35,
        band: float = 0.02,
        max_single_dd_prob: float = 0.65,
        max_portfolio_dd_prob: float = 0.45,
        stress_cash_floor: float = 0.50,
        client: Optional[ThamaraClient] = None,
    ) -> None:
        self.base_url = base_url
        self.kind = kind
        self.dd_throttle = dd_throttle
        self.dd_strength = dd_strength
        self.max_weight = max_weight
        self.band = band
        self.max_single_dd_prob = max_single_dd_prob
        self.max_portfolio_dd_prob = max_portfolio_dd_prob
        self.stress_cash_floor = stress_cash_floor
        self.client = client or ThamaraClient(api_key=api_key or os.environ.get("THAMARA_API_KEY"), base_url=base_url, timeout=45.0)
        self.weights_: Dict[str, float] = {}
        self.cash_weight_: float = 1.0
        self.last_response_: Optional[Dict[str, Any]] = None
        self.last_attestation_: Optional[Dict[str, Any]] = None
        self.guardrail_events_: List[str] = []

    def _ensure_auth(self) -> None:
        if hasattr(self.client, "api_key") and not self.client.api_key and hasattr(self.client, "mint_trial"):
            self.client.mint_trial()

    @staticmethod
    def _coerce_assets(
        prices: Any,
        asset_names: Optional[Sequence[str]] = None,
        kind: str = "eq1d",
    ) -> List[Dict[str, Any]]:
        """Accept dict[symbol->closes], pandas DataFrame, or 2D sequence [T][N]."""
        if isinstance(prices, Mapping):
            return [{"symbol": str(k), "kind": kind, "closes": [float(x) for x in v]} for k, v in prices.items()]
        # pandas DataFrame duck-typing without hard dependency
        if hasattr(prices, "columns") and hasattr(prices, "to_dict"):
            return [
                {"symbol": str(col), "kind": kind, "closes": [float(x) for x in prices[col].tolist()]}
                for col in prices.columns
            ]
        rows = list(prices)
        if not rows:
            raise ValueError("Empty price matrix")
        n_assets = len(rows[0])
        names = list(asset_names) if asset_names is not None else [f"ASSET_{i}" for i in range(n_assets)]
        return [
            {"symbol": str(names[j]), "kind": kind, "closes": [float(r[j]) for r in rows]}
            for j in range(n_assets)
        ]

    def fit(
        self,
        prices: Any,
        y: Any = None,  # noqa: ARG002 - scikit-learn / skfolio signature compatibility
        *,
        asset_names: Optional[Sequence[str]] = None,
        vault_id: str = "orion-sandbox-vault",
        prev_weights: Optional[Mapping[str, float]] = None,
        include_weights_in_public_receipt: bool = True,
    ) -> "ThamaraVaultRiskAdapter":
        del y
        self._ensure_auth()
        assets = self._coerce_assets(prices, asset_names=asset_names, kind=self.kind)
        resp = self.client.portfolio(
            assets=assets,
            dd_throttle=self.dd_throttle,
            dd_strength=self.dd_strength,
            max_weight=self.max_weight,
            band=self.band,
        )
        final_w, final_cash, events = apply_vault_circuit_breaker(
            resp["weights"],
            resp["cash_weight"],
            resp.get("assets", {}),
            max_single_dd_prob=self.max_single_dd_prob,
            max_portfolio_dd_prob=self.max_portfolio_dd_prob,
            max_weight=self.max_weight,
            stress_cash_floor=self.stress_cash_floor,
            prev_weights=prev_weights,
            rebalance_band=self.band,
        )
        self.last_response_ = resp
        self.weights_ = final_w
        self.cash_weight_ = final_cash
        self.guardrail_events_ = events
        self.last_attestation_ = build_rebalance_attestation(
            vault_id=vault_id,
            assets=assets,
            api_response=resp,
            final_weights=final_w,
            final_cash_weight=final_cash,
            guardrail_events=events,
            include_weights_in_public_receipt=include_weights_in_public_receipt,
        )
        return self


def _demo_cli() -> None:
    import math

    # Build a small 4-asset sandbox panel (calm Treasury/equity vs stressed crypto)
    n = 120
    panel = {
        "SPY": [500.0 * math.exp(0.0005 * i + 0.006 * math.sin(i * 0.25)) for i in range(n)],
        "TLT": [92.0 * math.exp(0.0002 * i + 0.004 * math.cos(i * 0.20)) for i in range(n)],
        "GLD": [220.0 * math.exp(0.0004 * i + 0.005 * math.sin(i * 0.17 + 1.0)) for i in range(n)],
        "BTC": [60000.0 * math.exp(-0.0004 * i + 0.025 * math.sin(i * 0.40)) for i in range(n)],
    }
    adapter = ThamaraVaultRiskAdapter(kind="eq1d", max_weight=0.35, band=0.02)
    adapter.fit(panel, vault_id="orion-sandbox-demo-01", include_weights_in_public_receipt=True)
    print(json.dumps(adapter.last_attestation_, indent=2))


if __name__ == "__main__":
    _demo_cli()
