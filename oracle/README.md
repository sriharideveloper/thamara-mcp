# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-21T02:07:10+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `44` · **SHA-256 Chain Integrity:** `VALID` (`verified 44 chained records`)
- **OpenTimestamps Proof:** `2026-12-21T020700Z_batch.json.ots` (`upgraded: 21` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **42**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004255** | 0.004403 | Thamara (+3.37%) |
| Calibration error MACE (lower is better) | **0.05175** | 0.03852 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 73.8% | 76.2% | — |
| ≥2% Drawdown Brier (base rate 7.1%) | **0.070805** | 0.070976 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000001** | 0.000000 | EWMA |

## 4-Hour Horizon (`h4`)
Matured forecasts: **42**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002992** | 0.002949 | EWMA (-1.47%) |
| Calibration error MACE (lower is better) | **0.04233** | 0.04825 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 88.1% | 83.3% | — |
| ≥2% Drawdown Brier (base rate 9.5%) | **0.099515** | 0.103153 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000076** | 0.000022 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **36**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002874** | 0.002812 | EWMA (-2.21%) |
| Calibration error MACE (lower is better) | **0.05864** | 0.04938 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 86.1% | 86.1% | — |
| ≥2% Drawdown Brier (base rate 27.8%) | **0.307698** | 0.257657 | EWMA |
| ≥5% Drawdown Brier (base rate 5.6%) | **0.061258** | 0.063109 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **18**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003504** | 0.003484 | EWMA (-0.58%) |
| Calibration error MACE (lower is better) | **0.13333** | 0.10864 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 72.2% | 72.2% | — |
| ≥2% Drawdown Brier (base rate 72.2%) | **0.260544** | 0.219521 | EWMA |
| ≥5% Drawdown Brier (base rate 38.9%) | **0.325185** | 0.287501 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-20T17:00` | $46,679.90 | 90.3% | `ed9271ae0def18` | `7d8a4cf406979a` |
| ETH/USD | `2026-12-20T17:00` | $1,547.04 | 94.5% | `58da3b559c4167` | `843c123a83cf83` |
| BTC/USD | `2026-12-20T21:00` | $46,366.00 | 88.8% | `3563a3957680e8` | `d92a5a7b5409e7` |
| ETH/USD | `2026-12-20T21:00` | $1,536.33 | 93.3% | `c1f09f6f8e5ba3` | `83d19b8ee784f9` |
| BTC/USD | `2026-12-21T01:00` | $46,058.57 | 91.0% | `b5187bde6d924c` | `8341e6742d977a` |
| ETH/USD | `2026-12-21T01:00` | $1,518.29 | 93.2% | `316a427a6f6e0d` | `5720095707175d` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
