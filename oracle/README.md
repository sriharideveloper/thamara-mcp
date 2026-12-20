# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-20T06:21:36+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `36` · **SHA-256 Chain Integrity:** `VALID` (`verified 36 chained records`)
- **OpenTimestamps Proof:** `2026-12-20T062128Z_batch.json.ots` (`upgraded: 17` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **34**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004663** | 0.004804 | Thamara (+2.93%) |
| Calibration error MACE (lower is better) | **0.06248** | 0.05163 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 70.6% | 73.5% | — |
| ≥2% Drawdown Brier (base rate 8.8%) | **0.087459** | 0.087674 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **34**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003371** | 0.003314 | EWMA (-1.74%) |
| Calibration error MACE (lower is better) | **0.06471** | 0.07346 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 85.3% | 79.4% | — |
| ≥2% Drawdown Brier (base rate 11.8%) | **0.121838** | 0.124879 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000092** | 0.000027 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **28**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003316** | 0.003255 | EWMA (-1.86%) |
| Calibration error MACE (lower is better) | **0.08333** | 0.07143 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 82.1% | 82.1% | — |
| ≥2% Drawdown Brier (base rate 32.1%) | **0.323609** | 0.284474 | EWMA |
| ≥5% Drawdown Brier (base rate 7.1%) | **0.077339** | 0.080504 | Thamara |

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
| BTC/USD | `2026-12-19T21:00` | $47,184.75 | 93.5% | `b55bbe9d4dab55` | `d424e9f1a6a5f6` |
| ETH/USD | `2026-12-19T21:00` | $1,560.62 | 97.3% | `8ccc64ad28aaab` | `959cfebd994915` |
| BTC/USD | `2026-12-19T23:00` | $47,043.59 | 92.2% | `5077b07ffb58cc` | `07067d13a25f34` |
| ETH/USD | `2026-12-19T23:00` | $1,563.15 | 96.9% | `b06da93311ede3` | `7c070278bc4a7b` |
| BTC/USD | `2026-12-20T05:00` | $46,437.86 | 89.3% | `a90e22f6f53062` | `b81a2b451141e7` |
| ETH/USD | `2026-12-20T05:00` | $1,544.49 | 93.7% | `dd43335f4fab9b` | `126b8fa615d244` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
