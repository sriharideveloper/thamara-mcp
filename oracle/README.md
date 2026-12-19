# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-19T18:28:21+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `30` · **SHA-256 Chain Integrity:** `VALID` (`verified 30 chained records`)
- **OpenTimestamps Proof:** `2026-12-19T182813Z_batch.json.ots` (`upgraded: 14` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **28**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.005438** | 0.005583 | Thamara (+2.60%) |
| Calibration error MACE (lower is better) | **0.08746** | 0.07381 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 64.3% | 67.9% | — |
| ≥2% Drawdown Brier (base rate 10.7%) | **0.106184** | 0.106458 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **28**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003728** | 0.003670 | EWMA (-1.57%) |
| Calibration error MACE (lower is better) | **0.08175** | 0.08794 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 82.1% | 75.0% | — |
| ≥2% Drawdown Brier (base rate 14.3%) | **0.145957** | 0.148921 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000108** | 0.000032 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **26**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003433** | 0.003377 | EWMA (-1.66%) |
| Calibration error MACE (lower is better) | **0.09829** | 0.08547 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 80.8% | 80.8% | — |
| ≥2% Drawdown Brier (base rate 34.6%) | **0.320911** | 0.289893 | EWMA |
| ≥5% Drawdown Brier (base rate 7.7%) | **0.082298** | 0.086192 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **12**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004060** | 0.004032 | EWMA (-0.72%) |
| Calibration error MACE (lower is better) | **0.13333** | 0.12407 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 66.7% | 58.3% | — |
| ≥2% Drawdown Brier (base rate 66.7%) | **0.314846** | 0.252700 | EWMA |
| ≥5% Drawdown Brier (base rate 58.3%) | **0.353293** | 0.344945 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-19T00:00` | $46,215.93 | 94.2% | `6be9a06d4a24e9` | `bbd21d0f48d304` |
| ETH/USD | `2026-12-19T00:00` | $1,541.82 | 99.0% | `42202233f4cf23` | `ba02752d189eea` |
| BTC/USD | `2026-12-19T13:00` | $47,267.60 | 93.5% | `61b46430c54378` | `0f983c87f17605` |
| ETH/USD | `2026-12-19T13:00` | $1,562.00 | 97.9% | `2a845d2b1575c4` | `984e8cb74bc2b1` |
| BTC/USD | `2026-12-19T17:00` | $46,817.72 | 93.1% | `26722ddf0810f0` | `d2f4da37042e2b` |
| ETH/USD | `2026-12-19T17:00` | $1,544.74 | 97.2% | `24770c687e705e` | `800d76e2dc3158` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
