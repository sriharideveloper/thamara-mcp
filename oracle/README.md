# Thamara Live Ex-Ante Risk Oracle Ledger (`Play #1`)

- **Updated (UTC):** `2026-12-14T04:24:06+00:00`
- **API Source:** `https://thamara.onrender.com` *(zero local weights or private training code)*
- **Total Hash-Chained Forecasts:** `2` · **SHA-256 Chain Integrity:** `VALID` (`verified 2 chained records`)
- **OpenTimestamps Proof:** `2026-12-14T041150Z_batch.json.ots` (`upgraded: 0` pending proofs)

Every hourly forecast is committed and SHA-256 chained here—and stamped onto the Bitcoin blockchain via OpenTimestamps—**before** the 1h, 4h, 16h, and 64h outcome bars exist.

## 1-Hour Horizon (`h1`)
Waiting for committed forecasts to reach maturity.

## 4-Hour Horizon (`h4`)
Waiting for committed forecasts to reach maturity.

## 16-Hour Horizon (`h16`)
Waiting for committed forecasts to reach maturity.

## 64-Hour Horizon (`h64`)
Waiting for committed forecasts to reach maturity.

## Latest Committed Ex-Ante Records

| Symbol | As-Of Hour (UTC) | Close | `h64 P(DD≥2%)` | Server `forecast_hash` | Ledger `chain_hash` |
|---|---|---:|---:|---|---|
| BTC/USD | `2026-12-14T03:00` | $47,324.27 | 90.3% | `36b7192b6f7d09` | `73cb754eef8536` |
| ETH/USD | `2026-12-14T03:00` | $1,470.74 | 86.6% | `3448bc5301ec71` | `f1cb0fa56eecac` |

## Independent Cryptographic Verification

```bash
# Verify full SHA-256 chain & deterministic server forecast hashes locally:
python scripts/oracle_ledger.py --verify-only

# Verify any immutable snapshot against Bitcoin via OpenTimestamps:
ots verify oracle/stamps/<timestamp>_batch.json.ots
```
