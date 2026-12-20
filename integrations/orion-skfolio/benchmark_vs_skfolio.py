"""Reproducible Walk-Forward Benchmark: Thamara Risk Oracle vs skfolio (or Historical CVaR Baseline).

Designed for Orion Finance / skfolio maintainers to evaluate Thamara strictly out-of-sample
with zero lookahead bias:
  - Uses Alpaca's free public crypto bars (or local JSON via --offline).
  - If `skfolio` + `pandas` are installed, runs `skfolio.optimization.MeanRisk(objective_function=MINIMIZE_RISK, risk_measure=CVAR)`
    directly side-by-side against Thamara `/v1/risk/portfolio`.
  - Otherwise runs an exact pure-Python inverse-volatility & equal-weight baseline alongside
    Thamara so the script works immediately with zero installs.

Usage:
    python integrations/orion-skfolio/benchmark_vs_skfolio.py --max-steps 8
"""
from __future__ import annotations

import argparse
import json
import math
import os
import statistics
import sys
from typing import Any, Dict, List, Optional, Sequence

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
sys.path.insert(0, _HERE)
sys.path.insert(0, os.path.join(_ROOT, "scripts"))

from _common import build_client, fetch_alpaca_crypto_bars, utc_now_iso  # noqa: E402
from orion_risk_oracle import ThamaraVaultRiskAdapter  # noqa: E402


def _try_skfolio_min_cvar(window_closes: Dict[str, List[float]], max_weight: float) -> Optional[Dict[str, float]]:
    """Run skfolio MeanRisk (CVaR minimization) when `skfolio` and `pandas` are installed."""
    try:
        import pandas as pd  # type: ignore
        from skfolio import RiskMeasure  # type: ignore
        from skfolio.optimization import MeanRisk, ObjectiveFunction  # type: ignore
    except ImportError:
        return None
    df = pd.DataFrame(window_closes)
    rets = df.pct_change().dropna()
    if len(rets) < 30:
        return None
    model = MeanRisk(
        objective_function=ObjectiveFunction.MINIMIZE_RISK,
        risk_measure=RiskMeasure.CVAR,
        max_weights=max_weight,
    )
    model.fit(rets)
    return {col: float(w) for col, w in zip(rets.columns, model.weights_)}


def _inv_vol_weights(window_closes: Dict[str, List[float]], max_weight: float) -> Dict[str, float]:
    inv_v = {}
    for sym, cs in window_closes.items():
        rs = [math.log(max(cs[i], 1e-12) / max(cs[i - 1], 1e-12)) for i in range(1, len(cs))]
        sd = statistics.stdev(rs) if len(rs) >= 2 else 1.0
        inv_v[sym] = 1.0 / max(sd, 1e-6)
    tot = sum(inv_v.values()) or 1.0
    raw = {s: min(max_weight, v / tot) for s, v in inv_v.items()}
    sraw = sum(raw.values()) or 1.0
    return {s: v / sraw for s, v in raw.items()} if sraw > 1.0 else raw


def _portfolio_stats(step_rets: Sequence[float], turnovers: Sequence[float], periods_per_year: float = 365.0 * 24.0) -> Dict[str, Any]:
    if not step_rets:
        return {"n_steps": 0}
    eq = 1.0
    peak = 1.0
    mdd = 0.0
    for r in step_rets:
        eq *= (1.0 + r)
        peak = max(peak, eq)
        if peak > 0:
            mdd = max(mdd, 1.0 - eq / peak)
    mu = statistics.fmean(step_rets)
    sd = statistics.stdev(step_rets) if len(step_rets) >= 2 else 0.0
    sorted_r = sorted(step_rets)
    k = max(1, int(math.ceil(0.05 * len(sorted_r))))
    cvar95 = -statistics.fmean(sorted_r[:k])
    sharpe = (mu / sd) * math.sqrt(periods_per_year) if sd > 1e-12 else 0.0
    return {
        "n_steps": len(step_rets),
        "cum_return_pct": round((eq - 1.0) * 100.0, 3),
        "max_drawdown_pct": round(mdd * 100.0, 3),
        "cvar_95_step_pct": round(cvar95 * 100.0, 3),
        "sharpe_ann": round(sharpe, 2),
        "avg_turnover": round(statistics.fmean(turnovers), 4) if turnovers else 0.0,
    }


def run_benchmark(
    bars: Dict[str, List[list]],
    *,
    symbols: Sequence[str],
    window: int = 120,
    step_bars: int = 16,
    max_steps: int = 8,
    max_weight: float = 0.45,
    client: Any = None,
    kind: str = "spot1h",
) -> Dict[str, Any]:
    min_len = min(len(bars.get(s) or []) for s in symbols)
    if min_len < window + step_bars + 2:
        raise ValueError(f"Insufficient aligned bars ({min_len}) for window={window} step={step_bars}")

    if client is None:
        client, auth_mode = build_client(min_credits=max_steps)
    else:
        auth_mode = "injected"

    adapter = ThamaraVaultRiskAdapter(client=client, kind=kind, max_weight=max_weight, band=0.02)
    idxs = list(range(window, min_len - step_bars, step_bars))[-max_steps:]

    strats = ["thamara_vault", "equal_weight", "inv_vol"]
    rets: Dict[str, List[float]] = {k: [] for k in strats}
    turns: Dict[str, List[float]] = {k: [] for k in strats}
    prev: Dict[str, Dict[str, float]] = {k: {} for k in strats}
    cash_hist: List[float] = []
    skfolio_used = False
    sk_rets: List[float] = []
    sk_turns: List[float] = []
    sk_prev: Dict[str, float] = {}

    for idx in idxs:
        win = {s: [float(bars[s][j][2]) for j in range(idx - window, idx)] for s in symbols}
        fwd = {
            s: (float(bars[s][idx + step_bars][2]) / max(float(bars[s][idx][2]), 1e-12)) - 1.0
            for s in symbols
        }

        adapter.fit(win, vault_id="orion-benchmark", prev_weights=prev["thamara_vault"])
        w_map: Dict[str, Dict[str, float]] = {
            "thamara_vault": adapter.weights_,
            "equal_weight": {s: min(max_weight, 1.0 / len(symbols)) for s in symbols},
            "inv_vol": _inv_vol_weights(win, max_weight=max_weight),
        }
        cash_hist.append(adapter.cash_weight_)

        for name in strats:
            w = w_map[name]
            step_r = sum(w.get(s, 0.0) * fwd[s] for s in symbols)
            tv = sum(abs(w.get(s, 0.0) - prev[name].get(s, 0.0)) for s in symbols)
            rets[name].append(step_r)
            turns[name].append(tv)
            prev[name] = dict(w)

        w_sk = _try_skfolio_min_cvar(win, max_weight=max_weight)
        if w_sk is not None:
            skfolio_used = True
            sk_rets.append(sum(w_sk.get(s, 0.0) * fwd[s] for s in symbols))
            sk_turns.append(sum(abs(w_sk.get(s, 0.0) - sk_prev.get(s, 0.0)) for s in symbols))
            sk_prev = dict(w_sk)

    periods_yr = (365.0 * 24.0) / step_bars
    summary: Dict[str, Any] = {
        "updated_utc": utc_now_iso(),
        "auth_mode": auth_mode,
        "symbols": list(symbols),
        "window_bars": window,
        "rebalance_every_bars": step_bars,
        "n_rebalances": len(idxs),
        "skfolio_installed": skfolio_used,
        "avg_thamara_cash_weight_pct": round(statistics.fmean(cash_hist) * 100.0, 2) if cash_hist else 0.0,
        "results": {k: _portfolio_stats(rets[k], turns[k], periods_yr) for k in strats},
        "last_attestation": adapter.last_attestation_,
    }
    if skfolio_used:
        summary["results"]["skfolio_min_cvar"] = _portfolio_stats(sk_rets, sk_turns, periods_yr)
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description="Walk-forward benchmark: Thamara Vault Adapter vs skfolio / baselines")
    ap.add_argument("--symbols", default="BTC/USD,ETH/USD,SOL/USD")
    ap.add_argument("--window", type=int, default=120)
    ap.add_argument("--step-bars", type=int, default=16)
    ap.add_argument("--max-steps", type=int, default=8)
    ap.add_argument("--offline", default=None)
    args = ap.parse_args()

    syms = tuple(s.strip() for s in args.symbols.split(",") if s.strip())
    bars = json.load(open(args.offline, encoding="utf-8")) if args.offline else fetch_alpaca_crypto_bars(syms, days=30)
    res = run_benchmark(bars, symbols=syms, window=args.window, step_bars=args.step_bars, max_steps=args.max_steps)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
