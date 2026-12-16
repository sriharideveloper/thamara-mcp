# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-16T18:57:42+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `10` · **SHA-256 Chain Integrity:** `VALID` (`verified 10 chained records`)
- **OpenTimestamps Proof:** `2026-12-16T185734Z_batch.json.ots` (`upgraded: 4` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **8**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.007008** | 0.007388 | Thamara (+5.14%) |
| Calibration error MACE (lower is better) | **0.20833** | 0.20833 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 62.5% | 62.5% | — |
| ≥2% Drawdown Brier (base rate 25.0%) | **0.247862** | 0.249917 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **8**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002779** | 0.002863 | Thamara (+2.92%) |
| Calibration error MACE (lower is better) | **0.08556** | 0.09944 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 87.5% | 75.0% | — |
| ≥2% Drawdown Brier (base rate 25.0%) | **0.226608** | 0.241683 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000017** | 0.000001 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **6**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.001501** | 0.001542 | Thamara (+2.65%) |
| Calibration error MACE (lower is better) | **0.10963** | 0.10963 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 100.0% | 100.0% | — |
| ≥2% Drawdown Brier (base rate 50.0%) | **0.305560** | 0.323066 | Thamara |
| ≥5% Drawdown Brier (base rate 16.7%) | **0.156205** | 0.169959 | Thamara |

## 64-Hour Horizon (`h64`)
Waiting for committed forecasts to reach maturity.

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-15T15:00` | $45,013.51 | 95.7% | `2ccbd4bfa52272` | `6e53626349058f` |
| ETH/USD | `2026-12-15T15:00` | $1,383.78 | 92.0% | `825be715f664c5` | `3d386c5dd34688` |
| BTC/USD | `2026-12-16T07:00` | $44,514.83 | 96.6% | `89106fefc6ca42` | `47e0f34dfb6fdd` |
| ETH/USD | `2026-12-16T07:00` | $1,393.65 | 93.2% | `886b3e3b86cf6a` | `7b28b83dcb42f6` |
| BTC/USD | `2026-12-16T17:00` | $42,644.92 | 97.5% | `3e153734431c5f` | `46912334331108` |
| ETH/USD | `2026-12-16T17:00` | $1,313.94 | 96.8% | `4a4ebf98c0f248` | `6943b195ae0894` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
