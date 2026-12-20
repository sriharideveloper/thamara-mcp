# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-20T22:25:19+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `42` · **SHA-256 Chain Integrity:** `VALID` (`verified 42 chained records`)
- **OpenTimestamps Proof:** `2026-12-20T222509Z_batch.json.ots` (`upgraded: 20` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **40**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004301** | 0.004465 | Thamara (+3.69%) |
| Calibration error MACE (lower is better) | **0.05333** | 0.04222 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 72.5% | 75.0% | — |
| ≥2% Drawdown Brier (base rate 7.5%) | **0.074343** | 0.074524 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **40**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003056** | 0.003006 | EWMA (-1.66%) |
| Calibration error MACE (lower is better) | **0.04722** | 0.05500 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 87.5% | 82.5% | — |
| ≥2% Drawdown Brier (base rate 10.0%) | **0.104189** | 0.107526 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000079** | 0.000023 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **36**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002874** | 0.002812 | EWMA (-2.21%) |
| Calibration error MACE (lower is better) | **0.05864** | 0.04938 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 86.1% | 86.1% | — |
| ≥2% Drawdown Brier (base rate 27.8%) | **0.307698** | 0.257657 | EWMA |
| ≥5% Drawdown Brier (base rate 5.6%) | **0.061258** | 0.063109 | Thamara |

## 64-Hour Horizon (`h64`)
Matured forecasts: **18**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003504** | 0.003484 | EWMA (-0.58%) |
| Calibration error MACE (lower is better) | **0.13333** | 0.10864 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 72.2% | 72.2% | — |
| ≥2% Drawdown Brier (base rate 72.2%) | **0.260544** | 0.219521 | EWMA |
| ≥5% Drawdown Brier (base rate 38.9%) | **0.325185** | 0.287501 | EWMA |

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-20T12:00` | $46,476.21 | 88.7% | `1e1943c8d40dfc` | `277d8ccd3d9435` |
| ETH/USD | `2026-12-20T12:00` | $1,554.20 | 91.9% | `9cd82e89ec0b0c` | `fd083ed08cc2e8` |
| BTC/USD | `2026-12-20T17:00` | $46,679.90 | 90.3% | `ed9271ae0def18` | `7d8a4cf406979a` |
| ETH/USD | `2026-12-20T17:00` | $1,547.04 | 94.5% | `58da3b559c4167` | `843c123a83cf83` |
| BTC/USD | `2026-12-20T21:00` | $46,366.00 | 88.8% | `3563a3957680e8` | `d92a5a7b5409e7` |
| ETH/USD | `2026-12-20T21:00` | $1,536.33 | 93.3% | `c1f09f6f8e5ba3` | `83d19b8ee784f9` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
