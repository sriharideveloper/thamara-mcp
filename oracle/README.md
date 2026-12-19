# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-19T01:18:56+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `26` · **SHA-256 Chain Integrity:** `VALID` (`verified 26 chained records`)
- **OpenTimestamps Proof:** `2026-12-19T011849Z_batch.json.ots` (`upgraded: 12` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **24**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.005702** | 0.005872 | Thamara (+2.90%) |
| Calibration error MACE (lower is better) | **0.09630** | 0.08241 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 62.5% | 66.7% | — |
| ≥2% Drawdown Brier (base rate 12.5%) | **0.123818** | 0.124040 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **24**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003982** | 0.003917 | EWMA (-1.65%) |
| Calibration error MACE (lower is better) | **0.09630** | 0.10315 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 79.2% | 70.8% | — |
| ≥2% Drawdown Brier (base rate 16.7%) | **0.165259** | 0.165578 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000106** | 0.000022 | EWMA |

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
Matured forecasts: **8**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002541** | 0.002507 | EWMA (-1.36%) |
| Calibration error MACE (lower is better) | **0.06333** | 0.06333 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 75.0% | 75.0% | — |
| ≥2% Drawdown Brier (base rate 100.0%) | **0.007637** | 0.096477 | Thamara |
| ≥5% Drawdown Brier (base rate 87.5%) | **0.362447** | 0.424024 | Thamara |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-18T17:00` | $45,618.69 | 94.3% | `4ed754f19f267d` | `87fd24919d29c4` |
| ETH/USD | `2026-12-18T17:00` | $1,494.39 | 98.7% | `baedf4cb8ff7cc` | `7982eff34f050c` |
| BTC/USD | `2026-12-18T20:00` | $45,637.16 | 95.1% | `41e7bbfb288a2c` | `73f1d9753783f9` |
| ETH/USD | `2026-12-18T20:00` | $1,497.29 | 98.4% | `407d9ef6fba037` | `ece101b278cca4` |
| BTC/USD | `2026-12-19T00:00` | $46,215.93 | 94.2% | `6be9a06d4a24e9` | `bbd21d0f48d304` |
| ETH/USD | `2026-12-19T00:00` | $1,541.82 | 99.0% | `42202233f4cf23` | `ba02752d189eea` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
