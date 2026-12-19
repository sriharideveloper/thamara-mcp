# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-19T14:12:48+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `28` · **SHA-256 Chain Integrity:** `VALID` (`verified 28 chained records`)
- **OpenTimestamps Proof:** `2026-12-19T141240Z_batch.json.ots` (`upgraded: 13` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **26**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.005767** | 0.005908 | Thamara (+2.39%) |
| Calibration error MACE (lower is better) | **0.09692** | 0.08205 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 61.5% | 65.4% | — |
| ≥2% Drawdown Brier (base rate 11.5%) | **0.114340** | 0.114643 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **26**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003860** | 0.003805 | EWMA (-1.45%) |
| Calibration error MACE (lower is better) | **0.09487** | 0.10137 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 80.8% | 73.1% | — |
| ≥2% Drawdown Brier (base rate 15.4%) | **0.156102** | 0.158530 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000113** | 0.000035 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **24**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003563** | 0.003486 | EWMA (-2.19%) |
| Calibration error MACE (lower is better) | **0.09722** | 0.08333 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 79.2% | 79.2% | — |
| ≥2% Drawdown Brier (base rate 37.5%) | **0.306579** | 0.287252 | EWMA |
| ≥5% Drawdown Brier (base rate 8.3%) | **0.086796** | 0.090671 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **10**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003639** | 0.003709 | Thamara (+1.89%) |
| Calibration error MACE (lower is better) | **0.08889** | 0.10000 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 70.0% | 60.0% | — |
| ≥2% Drawdown Brier (base rate 80.0%) | **0.194797** | 0.190286 | EWMA |
| ≥5% Drawdown Brier (base rate 70.0%) | **0.370174** | 0.376714 | Thamara |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-18T20:00` | $45,637.16 | 95.1% | `41e7bbfb288a2c` | `73f1d9753783f9` |
| ETH/USD | `2026-12-18T20:00` | $1,497.29 | 98.4% | `407d9ef6fba037` | `ece101b278cca4` |
| BTC/USD | `2026-12-19T00:00` | $46,215.93 | 94.2% | `6be9a06d4a24e9` | `bbd21d0f48d304` |
| ETH/USD | `2026-12-19T00:00` | $1,541.82 | 99.0% | `42202233f4cf23` | `ba02752d189eea` |
| BTC/USD | `2026-12-19T13:00` | $47,267.60 | 93.5% | `61b46430c54378` | `0f983c87f17605` |
| ETH/USD | `2026-12-19T13:00` | $1,562.00 | 97.9% | `2a845d2b1575c4` | `984e8cb74bc2b1` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
