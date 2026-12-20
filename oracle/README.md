# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-20T00:59:34+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `34` · **SHA-256 Chain Integrity:** `VALID` (`verified 34 chained records`)
- **OpenTimestamps Proof:** `2026-12-20T005925Z_batch.json.ots` (`upgraded: 16` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **32**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004896** | 0.005033 | Thamara (+2.73%) |
| Calibration error MACE (lower is better) | **0.06514** | 0.05347 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 68.8% | 71.9% | — |
| ≥2% Drawdown Brier (base rate 9.4%) | **0.092924** | 0.093153 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **30**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003599** | 0.003538 | EWMA (-1.72%) |
| Calibration error MACE (lower is better) | **0.08148** | 0.08741 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 83.3% | 76.7% | — |
| ≥2% Drawdown Brier (base rate 13.3%) | **0.137164** | 0.140198 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000103** | 0.000030 | EWMA |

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
Matured forecasts: **14**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004065** | 0.003984 | EWMA (-2.03%) |
| Calibration error MACE (lower is better) | **0.14921** | 0.13333 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 64.3% | 64.3% | — |
| ≥2% Drawdown Brier (base rate 64.3%) | **0.334466** | 0.263053 | EWMA |
| ≥5% Drawdown Brier (base rate 50.0%) | **0.332818** | 0.319900 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-19T17:00` | $46,817.72 | 93.1% | `26722ddf0810f0` | `d2f4da37042e2b` |
| ETH/USD | `2026-12-19T17:00` | $1,544.74 | 97.2% | `24770c687e705e` | `800d76e2dc3158` |
| BTC/USD | `2026-12-19T21:00` | $47,184.75 | 93.5% | `b55bbe9d4dab55` | `d424e9f1a6a5f6` |
| ETH/USD | `2026-12-19T21:00` | $1,560.62 | 97.3% | `8ccc64ad28aaab` | `959cfebd994915` |
| BTC/USD | `2026-12-19T23:00` | $47,043.59 | 92.2% | `5077b07ffb58cc` | `07067d13a25f34` |
| ETH/USD | `2026-12-19T23:00` | $1,563.15 | 96.9% | `b06da93311ede3` | `7c070278bc4a7b` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
