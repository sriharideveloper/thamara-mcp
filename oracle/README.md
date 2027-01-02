# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2027-01-02T20:00:28+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `128` · **SHA-256 Chain Integrity:** `VALID` (`verified 128 chained records`)
- **OpenTimestamps Proof:** `2027-01-02T200020Z_batch.json.ots` (`upgraded: 23` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **126**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002967** | 0.003016 | Thamara (+1.64%) |
| Calibration error MACE (lower is better) | **0.03235** | 0.03323 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 83.3% | 83.3% | — |
| ≥2% Drawdown Brier (base rate 3.2%) | **0.031604** | 0.031646 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000002** | 0.000000 | EWMA |

## 4-Hour Horizon (`h4`)
Matured forecasts: **126**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002534** | 0.002540 | Thamara (+0.23%) |
| Calibration error MACE (lower is better) | **0.01481** | 0.01834 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 91.3% | 86.5% | — |
| ≥2% Drawdown Brier (base rate 7.1%) | **0.072384** | 0.078667 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000056** | 0.000019 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **122**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002607** | 0.002592 | EWMA (-0.57%) |
| Calibration error MACE (lower is better) | **0.02186** | 0.02310 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 88.5% | 84.4% | — |
| ≥2% Drawdown Brier (base rate 31.1%) | **0.269770** | 0.239918 | EWMA |
| ≥5% Drawdown Brier (base rate 2.5%) | **0.028371** | 0.030112 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **112**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002130** | 0.002071 | EWMA (-2.87%) |
| Calibration error MACE (lower is better) | **0.03988** | 0.02976 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 93.8% | 92.9% | — |
| ≥2% Drawdown Brier (base rate 58.0%) | **0.369262** | 0.282851 | EWMA |
| ≥5% Drawdown Brier (base rate 17.9%) | **0.255222** | 0.166682 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2027-01-02T05:00` | $46,813.01 | 90.2% | `02b71859764ee2` | `d737db6c120a5f` |
| ETH/USD | `2027-01-02T05:00` | $1,524.55 | 93.1% | `ac6cd3042aaa4b` | `4278e14899ebbe` |
| BTC/USD | `2027-01-02T13:00` | $46,844.78 | 85.4% | `01ad3977b82a8a` | `9d4320d54b77fd` |
| ETH/USD | `2027-01-02T13:00` | $1,522.48 | 89.1% | `d04b97f1af5e68` | `8352de33a24d8b` |
| BTC/USD | `2027-01-02T19:00` | $47,095.64 | 85.0% | `1c27c375757687` | `906d2e486facf1` |
| ETH/USD | `2027-01-02T19:00` | $1,500.47 | 92.0% | `dec22a9c71ffdc` | `9017cb73ec54b0` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
