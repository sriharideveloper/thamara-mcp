# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-17T00:57:27+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `12` · **SHA-256 Chain Integrity:** `VALID` (`verified 12 chained records`)
- **OpenTimestamps Proof:** `2026-12-17T005721Z_batch.json.ots` (`upgraded: 5` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **10**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.007135** | 0.007729 | Thamara (+7.69%) |
| Calibration error MACE (lower is better) | **0.14444** | 0.14444 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 50.0% | 50.0% | — |
| ≥2% Drawdown Brier (base rate 20.0%) | **0.198441** | 0.199993 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **10**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003188** | 0.003482 | Thamara (+8.44%) |
| Calibration error MACE (lower is better) | **0.06889** | 0.08000 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 90.0% | 70.0% | — |
| ≥2% Drawdown Brier (base rate 20.0%) | **0.195647** | 0.202594 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000142** | 0.000003 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **8**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.001637** | 0.001645 | Thamara (+0.48%) |
| Calibration error MACE (lower is better) | **0.11889** | 0.11889 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 100.0% | 100.0% | — |
| ≥2% Drawdown Brier (base rate 62.5%) | **0.278673** | 0.312707 | Thamara |
| ≥5% Drawdown Brier (base rate 25.0%) | **0.230974** | 0.238126 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **2**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004755** | 0.004303 | EWMA (-10.50%) |
| Calibration error MACE (lower is better) | **0.39111** | 0.39111 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 0.0% | 0.0% | — |
| ≥2% Drawdown Brier (base rate 100.0%) | **0.013619** | 0.107399 | Thamara |
| ≥5% Drawdown Brier (base rate 100.0%) | **0.451484** | 0.502648 | Thamara |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-16T07:00` | $44,514.83 | 96.6% | `89106fefc6ca42` | `47e0f34dfb6fdd` |
| ETH/USD | `2026-12-16T07:00` | $1,393.65 | 93.2% | `886b3e3b86cf6a` | `7b28b83dcb42f6` |
| BTC/USD | `2026-12-16T17:00` | $42,644.92 | 97.5% | `3e153734431c5f` | `46912334331108` |
| ETH/USD | `2026-12-16T17:00` | $1,313.94 | 96.8% | `4a4ebf98c0f248` | `6943b195ae0894` |
| BTC/USD | `2026-12-16T23:00` | $43,982.45 | 95.9% | `c15e6e89d58660` | `50c5e1413c071d` |
| ETH/USD | `2026-12-16T23:00` | $1,358.87 | 95.4% | `e38649c88f662c` | `1ccfd9e15ebed6` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
