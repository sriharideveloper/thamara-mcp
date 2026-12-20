# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-20T18:23:49+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `40` · **SHA-256 Chain Integrity:** `VALID` (`verified 40 chained records`)
- **OpenTimestamps Proof:** `2026-12-20T182343Z_batch.json.ots` (`upgraded: 19` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Matured forecasts: **38**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.004457** | 0.004616 | Thamara (+3.46%) |
| Calibration error MACE (lower is better) | **0.05216** | 0.04339 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 71.0% | 73.7% | — |
| ≥2% Drawdown Brier (base rate 7.9%) | **0.078254** | 0.078445 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000000** | 0.000000 | Thamara |

## 4-Hour Horizon (`h4`)
Matured forecasts: **38**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.003144** | 0.003079 | EWMA (-2.10%) |
| Calibration error MACE (lower is better) | **0.05439** | 0.06538 | Thamara |
| 90% interval coverage (ideal `90.0%`) | 86.8% | 81.6% | — |
| ≥2% Drawdown Brier (base rate 10.5%) | **0.109452** | 0.111954 | Thamara |
| ≥5% Drawdown Brier (base rate 0.0%) | **0.000083** | 0.000024 | EWMA |

## 16-Hour Horizon (`h16`)
Matured forecasts: **34**

| Metric | Thamara Live API | Causal EWMA (`λ=0.94`) | Better |
|---|---:|---:|---|
| CRPS / pinball loss (lower is better) | **0.002976** | 0.002918 | EWMA (-1.99%) |
| Calibration error MACE (lower is better) | **0.06209** | 0.05229 | EWMA |
| 90% interval coverage (ideal `90.0%`) | 85.3% | 85.3% | — |
| ≥2% Drawdown Brier (base rate 29.4%) | **0.313404** | 0.266568 | EWMA |
| ≥5% Drawdown Brier (base rate 5.9%) | **0.064699** | 0.066795 | Thamara |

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
| BTC/USD | `2026-12-20T05:00` | $46,437.86 | 89.3% | `a90e22f6f53062` | `b81a2b451141e7` |
| ETH/USD | `2026-12-20T05:00` | $1,544.49 | 93.7% | `dd43335f4fab9b` | `126b8fa615d244` |
| BTC/USD | `2026-12-20T12:00` | $46,476.21 | 88.7% | `1e1943c8d40dfc` | `277d8ccd3d9435` |
| ETH/USD | `2026-12-20T12:00` | $1,554.20 | 91.9% | `9cd82e89ec0b0c` | `fd083ed08cc2e8` |
| BTC/USD | `2026-12-20T17:00` | $46,679.90 | 90.3% | `ed9271ae0def18` | `7d8a4cf406979a` |
| ETH/USD | `2026-12-20T17:00` | $1,547.04 | 94.5% | `58da3b559c4167` | `843c123a83cf83` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
