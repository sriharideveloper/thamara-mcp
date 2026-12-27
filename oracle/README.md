# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-27T19:49:12+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `92` · **SHA-256 Chain Integrity:** `VALID` (`verified 92 chained records`)
- **OpenTimestamps Proof:** `2026-12-27T194904Z_batch.json.ots` (`upgraded: 23` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **90**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003491** | 0.003567 | Thamara (+2.12%) |
| Calibration error MACE (lower is better) | **0.04346** | 0.03481 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 78.9% | 78.9% | — |
| ≥2% Drawdown Brier (base rate 4.4%) | **0.044237** | 0.044301 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000002** | 0.000000 | EWMA |

## 4-Hour Horizon (`h4`)
Matured forecasts: **90**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002410** | 0.002409 | EWMA (-0.08%) |
| Calibration error MACE (lower is better) | **0.03210** | 0.02938 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 93.3% | 88.9% | — |
| ≥2% Drawdown Brier (base rate 7.8%) | **0.079977** | 0.086691 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000074** | 0.000026 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **86**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002516** | 0.002433 | EWMA (-3.42%) |
| Calibration error MACE (lower is better) | **0.04522** | 0.04005 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 91.9% | 91.9% | — |
| ≥2% Drawdown Brier (base rate 27.9%) | **0.299318** | 0.247645 | EWMA |
| ≥5% Drawdown Brier (base rate 2.3%) | **0.028868** | 0.030942 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **74**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002414** | 0.002452 | Thamara (+1.58%) |
| Calibration error MACE (lower is better) | **0.07658** | 0.06456 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 90.5% | 89.2% | — |
| ≥2% Drawdown Brier (base rate 52.7%) | **0.430014** | 0.309213 | EWMA |
| ≥5% Drawdown Brier (base rate 24.3%) | **0.290147** | 0.229821 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-27T06:00` | $49,297.21 | 86.3% | `4a18fea56f2467` | `3f9a7cca7e53ce` |
| ETH/USD | `2026-12-27T06:00` | $1,581.08 | 92.7% | `b9b962c69a3b87` | `ac616d3b80d187` |
| BTC/USD | `2026-12-27T13:00` | $49,567.73 | 90.7% | `69445f8fa7d8ae` | `03e008dd997579` |
| ETH/USD | `2026-12-27T13:00` | $1,584.88 | 94.0% | `50f40435ac6f3b` | `d7c63c60edc2cb` |
| BTC/USD | `2026-12-27T18:00` | $50,171.31 | 91.8% | `3c434e503b9a99` | `911ab395bc3206` |
| ETH/USD | `2026-12-27T18:00` | $1,606.81 | 95.8% | `b882cb21aac582` | `6d03f54e90fc91` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
