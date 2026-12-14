# Thamara Live Walk-Forward Verification Benchmarks (`Play #3`)

- **Updated (UTC):** `2026-12-14T04:25:45+00:00`
- **Live Endpoint:** `https://thamara.onrender.com/v1/risk/forecast`
- **Probes:** `21` causal walk-forward windows across `BTC/USD, ETH/USD, SOL/USD`
- **Integrity:** SHA-256 `forecast_hash` `21/21` · Quantile monotonicity `21/21` · Drawdown threshold monotonicity `21/21`
- **HTTP Wall-Clock Latency:** p50 `5057.3 ms` · p90 `5468.2 ms`
- **Pooled CRPS:** Thamara **0.004023** vs Causal EWMA **0.003951** (`-1.82%` improvement · pair win rate `61.9%`)

## Horizon Breakdown (Strictly Out-of-Sample Public Bars)

| Horizon | Probes | Thamara CRPS ↓ | EWMA CRPS ↓ | CRPS Diff | Thamara MACE ↓ | EWMA MACE ↓ | Cov90 (Ideal `90%`) | `≥2%` DD Brier (Th / EW) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `h1` | 21 | **0.002136** | 0.002286 | `+6.57%` | **0.0805** | 0.0885 | 100.0% / 100.0% | 0.00126 / 0.00889 |
| `h4` | 21 | **0.006415** | 0.006297 | `-1.88%` | **0.1100** | 0.1100 | 66.7% / 71.4% | 0.27989 / 0.25290 |
| `h16` | 21 | **0.002761** | 0.002697 | `-2.35%` | **0.0340** | 0.0250 | 90.5% / 100.0% | 0.15660 / 0.16523 |
| `h64` | 21 | **0.004781** | 0.004525 | `-5.65%` | **0.0926** | 0.0767 | 81.0% / 81.0% | 0.06829 / 0.08672 |

## Reproduce Independently (Zero Weights / Zero Private Code)

```bash
git clone https://github.com/sriharideveloper/thamara-mcp.git && cd thamara-mcp
python scripts/verify_live_benchmarks.py
```

Each probe passes only the strictly causal trailing bar slice `[t-511 : t+1]` to `https://thamara.onrender.com/v1/risk/forecast`, verifies deterministic `forecast_hash`, and evaluates against realized `[t+1 ... t+64]` market bars fetched live from Alpaca's public data feed.
