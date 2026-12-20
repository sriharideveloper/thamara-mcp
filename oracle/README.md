# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-20T13:21:00+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `38` · **SHA-256 Chain Integrity:** `VALID` (`verified 38 chained records`)
- **OpenTimestamps Proof:** `2026-12-20T132052Z_batch.json.ots` (`upgraded: 18` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **36**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004456** | 0.004595 | Thamara (+3.02%) |
| Calibration error MACE (lower is better) | **0.05395** | 0.04383 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 72.2% | 75.0% | — |
| ≥2% Drawdown Brier (base rate 8.3%) | **0.082602** | 0.082803 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **36**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003243** | 0.003184 | EWMA (-1.82%) |
| Calibration error MACE (lower is better) | **0.05926** | 0.06765 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 86.1% | 80.6% | — |
| ≥2% Drawdown Brier (base rate 11.1%) | **0.115394** | 0.118137 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000087** | 0.000025 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **30**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003183** | 0.003125 | EWMA (-1.84%) |
| Calibration error MACE (lower is better) | **0.07778** | 0.06667 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 83.3% | 83.3% | — |
| ≥2% Drawdown Brier (base rate 30.0%) | **0.322646** | 0.278199 | EWMA |
| ≥5% Drawdown Brier (base rate 6.7%) | **0.072638** | 0.075435 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **16**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003764** | 0.003713 | EWMA (-1.37%) |
| Calibration error MACE (lower is better) | **0.14028** | 0.11944 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 68.8% | 68.8% | — |
| ≥2% Drawdown Brier (base rate 68.8%) | **0.292887** | 0.238193 | EWMA |
| ≥5% Drawdown Brier (base rate 43.8%) | **0.329948** | 0.303049 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-19T23:00` | $47,043.59 | 92.2% | `5077b07ffb58cc` | `07067d13a25f34` |
| ETH/USD | `2026-12-19T23:00` | $1,563.15 | 96.9% | `b06da93311ede3` | `7c070278bc4a7b` |
| BTC/USD | `2026-12-20T05:00` | $46,437.86 | 89.3% | `a90e22f6f53062` | `b81a2b451141e7` |
| ETH/USD | `2026-12-20T05:00` | $1,544.49 | 93.7% | `dd43335f4fab9b` | `126b8fa615d244` |
| BTC/USD | `2026-12-20T12:00` | $46,476.21 | 88.7% | `1e1943c8d40dfc` | `277d8ccd3d9435` |
| ETH/USD | `2026-12-20T12:00` | $1,554.20 | 91.9% | `9cd82e89ec0b0c` | `fd083ed08cc2e8` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
