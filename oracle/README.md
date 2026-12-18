# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-18T22:00:08+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `24` · **SHA-256 Chain Integrity:** `VALID` (`verified 24 chained records`)
- **OpenTimestamps Proof:** `2026-12-18T220000Z_batch.json.ots` (`upgraded: 11` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **22**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.005601** | 0.005857 | Thamara (+4.37%) |
| Calibration error MACE (lower is better) | **0.11010** | 0.10000 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 63.6% | 68.2% | — |
| ≥2% Drawdown Brier (base rate 13.6%) | **0.135056** | 0.135247 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **20**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004061** | 0.004016 | EWMA (-1.11%) |
| Calibration error MACE (lower is better) | **0.10000** | 0.10778 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 75.0% | 65.0% | — |
| ≥2% Drawdown Brier (base rate 20.0%) | **0.192112** | 0.185257 | EWMA |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000112** | 0.000005 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **18**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002937** | 0.002990 | Thamara (+1.77%) |
| Calibration error MACE (lower is better) | **0.07407** | 0.07012 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 83.3% | 83.3% | — |
| ≥2% Drawdown Brier (base rate 50.0%) | **0.276632** | 0.283544 | Thamara |
| ≥5% Drawdown Brier (base rate 11.1%) | **0.112152** | 0.113357 | Thamara |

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
| BTC/USD | `2026-12-18T11:00` | $44,475.42 | 95.5% | `c51b916afc781e` | `aecccc16f73355` |
| ETH/USD | `2026-12-18T11:00` | $1,438.65 | 96.5% | `f51b8d694ca528` | `b9520596965a3b` |
| BTC/USD | `2026-12-18T17:00` | $45,618.69 | 94.3% | `4ed754f19f267d` | `87fd24919d29c4` |
| ETH/USD | `2026-12-18T17:00` | $1,494.39 | 98.7% | `baedf4cb8ff7cc` | `7982eff34f050c` |
| BTC/USD | `2026-12-18T20:00` | $45,637.16 | 95.1% | `41e7bbfb288a2c` | `73f1d9753783f9` |
| ETH/USD | `2026-12-18T20:00` | $1,497.29 | 98.4% | `407d9ef6fba037` | `ece101b278cca4` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
