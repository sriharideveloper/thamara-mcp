# Thamara Live Read-Only Alpaca Broker Receipts (`Play #5`)

Automated daily ledger via [`.github/workflows/alpaca-receipts.yml`](../.github/workflows/alpaca-receipts.yml) (`scripts/alpaca_receipts.py`).

- **Access Scope:** Strict HTTP `GET`-only (`/v2/account`, `/v2/positions`, `/v2/orders?status=closed`, `/v2/account/portfolio/history`). All account numbers, UUIDs, and personal identifiers are stripped before publishing.
- **Verification:** Daily equity snapshots are SHA-256 hash-chained into `equity_ledger.jsonl`, deduplicated closed fills are recorded in `fills.jsonl`, and daily snapshots are anchored onto Bitcoin via OpenTimestamps (`broker/stamps/`).

Status: waiting for `ALPACA_READ_KEY` + `ALPACA_READ_SECRET` (or `ALPACA_KEY` + `ALPACA_SECRET`) repository secrets in `sriharideveloper/thamara-mcp` and the first scheduled or manually dispatched run (`gh workflow run alpaca-receipts.yml -R sriharideveloper/thamara-mcp`).
