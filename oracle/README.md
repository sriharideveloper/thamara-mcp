# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-17T23:39:05+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `18` · **SHA-256 Chain Integrity:** `VALID` (`verified 18 chained records`)
- **OpenTimestamps Proof:** `2026-12-17T233858Z_batch.json.ots` (`upgraded: 8` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **16**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.005419** | 0.005801 | Thamara (+6.58%) |
| Calibration error MACE (lower is better) | **0.08472** | 0.07778 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 62.5% | 68.8% | — |
| ≥2% Drawdown Brier (base rate 12.5%) | **0.124179** | 0.125086 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000001** | 0.000000 | EWMA |

## 4-Hour Horizon (`h4`)
Matured forecasts: **16**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003087** | 0.003262 | Thamara (+5.35%) |
| Calibration error MACE (lower is better) | **0.06611** | 0.08000 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 87.5% | 75.0% | — |
| ≥2% Drawdown Brier (base rate 12.5%) | **0.135356** | 0.142635 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000137** | 0.000005 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **14**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003144** | 0.003195 | Thamara (+1.62%) |
| Calibration error MACE (lower is better) | **0.07937** | 0.07365 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 78.6% | 78.6% | — |
| ≥2% Drawdown Brier (base rate 35.7%) | **0.313293** | 0.295839 | EWMA |
| ≥5% Drawdown Brier (base rate 14.3%) | **0.140693** | 0.141969 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **4**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003006** | 0.002735 | EWMA (-9.90%) |
| Calibration error MACE (lower is better) | **0.19667** | 0.19667 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 50.0% | 50.0% | — |
| ≥2% Drawdown Brier (base rate 100.0%) | **0.011777** | 0.123428 | Thamara |
| ≥5% Drawdown Brier (base rate 100.0%) | **0.414918** | 0.549339 | Thamara |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-17T06:00` | $45,051.56 | 93.8% | `7041dd329c3088` | `fabdb080557a27` |
| ETH/USD | `2026-12-17T06:00` | $1,404.14 | 94.9% | `044a058a63fa06` | `192ce5ad97ea82` |
| BTC/USD | `2026-12-17T14:00` | $45,948.89 | 94.2% | `7770c7a1fd69df` | `509b994fa91cc4` |
| ETH/USD | `2026-12-17T14:00` | $1,477.76 | 98.5% | `50acbb94e9a473` | `44d6fa0068d3c9` |
| BTC/USD | `2026-12-17T22:00` | $45,670.75 | 94.8% | `8ad4c3f57c56bf` | `c750b9caa3996b` |
| ETH/USD | `2026-12-17T22:00` | $1,472.00 | 97.0% | `74ea67c85b555f` | `e0a7bb8d1bee07` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
