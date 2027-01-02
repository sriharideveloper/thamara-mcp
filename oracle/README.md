# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2027-01-02T14:29:32+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `126` · **SHA-256 Chain Integrity:** `VALID` (`verified 126 chained records`)
- **OpenTimestamps Proof:** `2027-01-02T142922Z_batch.json.ots` (`upgraded: 23` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **124**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002956** | 0.003004 | Thamara (+1.61%) |
| Calibration error MACE (lower is better) | **0.02896** | 0.03254 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 83.9% | 83.9% | — |
| ≥2% Drawdown Brier (base rate 3.2%) | **0.032113** | 0.032157 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000002** | 0.000000 | EWMA |

## 4-Hour Horizon (`h4`)
Matured forecasts: **124**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002549** | 0.002556 | Thamara (+0.28%) |
| Calibration error MACE (lower is better) | **0.01452** | 0.01989 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 91.1% | 86.3% | — |
| ≥2% Drawdown Brier (base rate 6.5%) | **0.066563** | 0.073006 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000057** | 0.000019 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **120**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002604** | 0.002592 | EWMA (-0.45%) |
| Calibration error MACE (lower is better) | **0.02315** | 0.02463 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 88.3% | 84.2% | — |
| ≥2% Drawdown Brier (base rate 30.8%) | **0.270697** | 0.239798 | EWMA |
| ≥5% Drawdown Brier (base rate 2.5%) | **0.028808** | 0.030531 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **110**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002101** | 0.002043 | EWMA (-2.80%) |
| Calibration error MACE (lower is better) | **0.04545** | 0.03434 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 93.6% | 92.7% | — |
| ≥2% Drawdown Brier (base rate 57.3%) | **0.375956** | 0.286840 | EWMA |
| ≥5% Drawdown Brier (base rate 16.4%) | **0.256585** | 0.163638 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2027-01-01T22:00` | $47,519.25 | 87.6% | `c20b84045b39b2` | `9576274c56b204` |
| ETH/USD | `2027-01-01T22:00` | $1,560.99 | 92.4% | `a5b4e2948f88e3` | `80e616a8e58bde` |
| BTC/USD | `2027-01-02T05:00` | $46,813.01 | 90.2% | `02b71859764ee2` | `d737db6c120a5f` |
| ETH/USD | `2027-01-02T05:00` | $1,524.55 | 93.1% | `ac6cd3042aaa4b` | `4278e14899ebbe` |
| BTC/USD | `2027-01-02T13:00` | $46,844.78 | 85.4% | `01ad3977b82a8a` | `9d4320d54b77fd` |
| ETH/USD | `2027-01-02T13:00` | $1,522.48 | 89.1% | `d04b97f1af5e68` | `8352de33a24d8b` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
