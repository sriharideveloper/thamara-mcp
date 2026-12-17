# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-17T15:06:43+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `16` · **SHA-256 Chain Integrity:** `VALID` (`verified 16 chained records`)
- **OpenTimestamps Proof:** `2026-12-17T150636Z_batch.json.ots` (`upgraded: 7` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **14**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.005631** | 0.006124 | Thamara (+8.05%) |
| Calibration error MACE (lower is better) | **0.06984** | 0.06984 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 64.3% | 64.3% | — |
| ≥2% Drawdown Brier (base rate 14.3%) | **0.141753** | 0.142904 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **14**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003287** | 0.003485 | Thamara (+5.68%) |
| Calibration error MACE (lower is better) | **0.08000** | 0.09587 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 85.7% | 71.4% | — |
| ≥2% Drawdown Brier (base rate 14.3%) | **0.142699** | 0.156390 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000104** | 0.000004 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **10**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002442** | 0.002642 | Thamara (+7.55%) |
| Calibration error MACE (lower is better) | **0.06889** | 0.08000 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 90.0% | 80.0% | — |
| ≥2% Drawdown Brier (base rate 50.0%) | **0.316968** | 0.306185 | EWMA |
| ≥5% Drawdown Brier (base rate 20.0%) | **0.194583** | 0.193617 | EWMA |

## 64-Hour Horizon (`h64`)
Matured forecasts: **4**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003006** | 0.002735 | EWMA (-9.90%) |
| Calibration error MACE (lower is better) | **0.19667** | 0.19667 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 50.0% | 50.0% | — |
| ≥2% Drawdown Brier (base rate 100.0%) | **0.011777** | 0.123428 | Thamara |
| ≥5% Drawdown Brier (base rate 100.0%) | **0.414918** | 0.549339 | Thamara |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-16T23:00` | $43,982.45 | 95.9% | `c15e6e89d58660` | `50c5e1413c071d` |
| ETH/USD | `2026-12-16T23:00` | $1,358.87 | 95.4% | `e38649c88f662c` | `1ccfd9e15ebed6` |
| BTC/USD | `2026-12-17T06:00` | $45,051.56 | 93.8% | `7041dd329c3088` | `fabdb080557a27` |
| ETH/USD | `2026-12-17T06:00` | $1,404.14 | 94.9% | `044a058a63fa06` | `192ce5ad97ea82` |
| BTC/USD | `2026-12-17T14:00` | $45,948.89 | 94.2% | `7770c7a1fd69df` | `509b994fa91cc4` |
| ETH/USD | `2026-12-17T14:00` | $1,477.76 | 98.5% | `50acbb94e9a473` | `44d6fa0068d3c9` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
