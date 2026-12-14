# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-14T22:42:10+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `4` · **SHA-256 Chain Integrity:** `VALID` (`verified 4 chained records`)
- **OpenTimestamps Proof:** `2026-12-14T224204Z_batch.json.ots` (`upgraded: 1` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **2**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.001017** | 0.001182 | Thamara (+13.97%) |
| Calibration error MACE (lower is better) | **0.09111** | 0.09111 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 100.0% | 100.0% | — |
| ≥2% Drawdown Brier (base rate 0.0%) | **0.000004** | 0.000001 | EWMA |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **2**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.001332** | 0.001404 | Thamara (+5.11%) |
| Calibration error MACE (lower is better) | **0.09111** | 0.09111 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 100.0% | 100.0% | — |
| ≥2% Drawdown Brier (base rate 0.0%) | **0.001112** | 0.008772 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000001** | 0.000000 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **2**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.001398** | 0.001458 | Thamara (+4.07%) |
| Calibration error MACE (lower is better) | **0.14667** | 0.14667 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 100.0% | 100.0% | — |
| ≥2% Drawdown Brier (base rate 50.0%) | **0.288123** | 0.236700 | EWMA |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000571** | 0.001359 | Thamara |

## 64-Hour Horizon (`h64`)
Waiting for committed forecasts to reach maturity.

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-14T03:00` | $47,324.27 | 90.3% | `36b7192b6f7d09` | `73cb754eef8536` |
| ETH/USD | `2026-12-14T03:00` | $1,470.74 | 86.6% | `3448bc5301ec71` | `f1cb0fa56eecac` |
| BTC/USD | `2026-12-14T21:00` | $46,352.35 | 90.3% | `05141b6e71789d` | `2d63452140608f` |
| ETH/USD | `2026-12-14T21:00` | $1,423.60 | 89.8% | `125beef6ae399e` | `9fcdc17bfd7907` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
