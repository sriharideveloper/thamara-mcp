# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-18T12:47:34+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `20` · **SHA-256 Chain Integrity:** `VALID` (`verified 20 chained records`)
- **OpenTimestamps Proof:** `2026-12-18T124727Z_batch.json.ots` (`upgraded: 9` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **18**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.006426** | 0.006713 | Thamara (+4.29%) |
| Calibration error MACE (lower is better) | **0.12716** | 0.12099 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 55.6% | 61.1% | — |
| ≥2% Drawdown Brier (base rate 16.7%) | **0.164997** | 0.165086 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **18**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003657** | 0.003725 | Thamara (+1.84%) |
| Calibration error MACE (lower is better) | **0.08000** | 0.09235 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 77.8% | 66.7% | — |
| ≥2% Drawdown Brier (base rate 22.2%) | **0.212410** | 0.201418 | EWMA |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000123** | 0.000005 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **16**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003092** | 0.003137 | Thamara (+1.45%) |
| Calibration error MACE (lower is better) | **0.07639** | 0.07167 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 81.2% | 81.2% | — |
| ≥2% Drawdown Brier (base rate 43.8%) | **0.290121** | 0.287687 | EWMA |
| ≥5% Drawdown Brier (base rate 12.5%) | **0.125687** | 0.126234 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **6**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002468** | 0.002394 | EWMA (-3.07%) |
| Calibration error MACE (lower is better) | **0.13185** | 0.13185 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 66.7% | 66.7% | — |
| ≥2% Drawdown Brier (base rate 100.0%) | **0.009233** | 0.102022 | Thamara |
| ≥5% Drawdown Brier (base rate 100.0%) | **0.373083** | 0.471188 | Thamara |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-17T14:00` | $45,948.89 | 94.2% | `7770c7a1fd69df` | `509b994fa91cc4` |
| ETH/USD | `2026-12-17T14:00` | $1,477.76 | 98.5% | `50acbb94e9a473` | `44d6fa0068d3c9` |
| BTC/USD | `2026-12-17T22:00` | $45,670.75 | 94.8% | `8ad4c3f57c56bf` | `c750b9caa3996b` |
| ETH/USD | `2026-12-17T22:00` | $1,472.00 | 97.0% | `74ea67c85b555f` | `e0a7bb8d1bee07` |
| BTC/USD | `2026-12-18T11:00` | $44,475.42 | 95.5% | `c51b916afc781e` | `aecccc16f73355` |
| ETH/USD | `2026-12-18T11:00` | $1,438.65 | 96.5% | `f51b8d694ca528` | `b9520596965a3b` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
