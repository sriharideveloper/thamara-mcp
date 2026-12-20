# Thamara Risk Oracle — MCP Server, Agent Skill & Zero-Dep SDKs

**Calibrated probabilistic market risk, tail CVaR, and drawdown guardrails for autonomous trading bots and coding agents.**

- **Live Endpoint:** `https://thamara.onrender.com`
- **Streamable HTTP MCP:** `https://thamara.onrender.com/mcp`
- **Free Trial:** `25` calls (no signup, no credit card) via `POST /v1/billing/trial` or `mint_trial_key`
- **Pay-As-You-Go:** `$0.005/call` (`200 calls / 1 USDC`) natively on Base, Arbitrum, Polygon, Optimism, and Ethereum (`x402`/HTTP-402 self-topup compatible)

---

## What Thamara Does (And What It Never Does)

- **Outputs honest risk geometry:** 9 monotone return quantiles (`p01`–`p99`) across 4 horizons (`h ∈ {1, 4, 16, 64}` bars), worst-5% conditional tail loss (`cvar_95`), crash probabilities (`2% / 5% / 10%`), realized EWMA vol, latent regime probabilities, and cash-throttled Mean-CVaR portfolio allocations.
- **Does NOT generate buy/sell alpha signals:** Out-of-sample pre-registered tests showed calibrated tail shape & drawdown discrimination (`CRPS 0.0004052`, `MACE 0.0024` vs EWMA `0.0170` on 47.4M unseen crypto bars, `p < 1e-11`; `Brier 0.0214` vs finance LLM `0.0259` on 1,000 frozen crash questions), while directional accuracy hovers near ~52%. Use Thamara strictly as a deterministic **pre-trade sizing, stop-distance, and crash-circuit-breaker layer**.

---

## 1-Command Agent Install

### Claude Code
```bash
claude mcp add --transport http thamara-risk https://thamara.onrender.com/mcp
```

### OpenAI Codex CLI
```bash
codex mcp add thamara-risk --url https://thamara.onrender.com/mcp
```

### Antigravity (`SKILL.md`)
```bash
curl -fsSL --create-dirs -o .gemini/skills/thamara/SKILL.md https://thamara.onrender.com/skills/thamara/SKILL.md
```

### Cursor / Windsurf / Cline (`mcp.json`)
```bash
curl -fsSL --create-dirs -o .cursor/mcp.json https://thamara.onrender.com/skills/thamara/mcp.json
```

Or copy directly from [`mcp.json`](./mcp.json), [`SKILL.md`](./SKILL.md), or [`server.json`](./server.json) in this repository.

---

## Available MCP Tools (9)

1. `mint_trial_key` — Issue an instant API key with `25` free trial calls (no credit card).
2. `forecast_risk` — Return `p01..p99` quantiles, `cvar_95`, `p_drawdown`, regime, crowd mix, and deterministic `forecast_hash`.
3. `optimize_portfolio` — Return drawdown-throttled Mean-CVaR cash and asset weights across 2–64 assets.
4. `get_pricing_and_wallet` — Inspect live call pricing, subscription tiers, and verified 5-chain USDC payout address.
5. `build_usdc_payment_tx` — Construct exact unsigned ERC-20 calldata + EIP-681 URI for autonomous bot settlement.
6. `claim_usdc_payment` — Verify an on-chain USDC `tx_hash` and credit the key immediately.
7. `check_usage` — View remaining credits and recent telemetry summary.
8. `roll_api_key` — Rotate API keys without losing balances or subscriptions.
9. `manage_subscription` — Check, pause, resume, renew, or cancel cancellable `thm_sub_` recurring plans.

---

## Drop-In Python & JavaScript Bot Guardrail Examples

Zero external packages beyond Python 3.9+ or Node 18+ stdlib:

```bash
# Python drop-in trading bot crash gate + Mean-CVaR sizer
python examples/bot_guardrail.py

# Node 18+ drop-in equivalent
node examples/bot_guardrail.mjs
```

See [`sdk/thamara.py`](./sdk/thamara.py) and [`sdk/thamara.mjs`](./sdk/thamara.mjs).

---

## Live External Verification Ledgers (Zero Weights / Zero Private Code)

1. **[Ex-Ante Risk Oracle Ledger (`oracle/`)](./oracle/README.md):** Hourly GitHub Action commits hash-chained forecasts from `https://thamara.onrender.com/v1/risk/forecast` *before* future market bars exist, anchors immutable batches onto the Bitcoin blockchain via OpenTimestamps (`ots`), and scores matured `1h / 4h / 16h / 64h` outcomes vs causal EWMA (`λ=0.94`).
2. **[Weekly Walk-Forward Verification (`benchmarks/`)](./benchmarks/README.md):** Reproducible live-API benchmark suite (`python scripts/verify_live_benchmarks.py`) auditing quantile/threshold monotonicity, SHA-256 `forecast_hash`, HTTP latency, CRPS, MACE, coverage, and Drawdown Brier on unseen public market bars.
3. **[Read-Only Broker Receipts (`broker/`)](./broker/README.md):** Daily strictly `GET`-only Alpaca broker NAV, open weights, closed fill receipts, and OpenTimestamps snapshots (all account numbers/UUIDs stripped).
4. **[Institutional Vault & `skfolio` Sandbox Kit (`integrations/orion-skfolio/`)](./integrations/orion-skfolio/README.md):** `fit`-compatible vault adapter emitting privacy-preserving SHA-256 attestations (`input_commitment_sha256`, `weights_sha256`, `thamara_forecast_hash`), crash circuit-breakers, and a causal walk-forward benchmark script vs `skfolio` `MeanRisk` CVaR.

---

## Scope, Security & Legal Notice

- **Security & disclosures:** See [`SECURITY.md`](./SECURITY.md) (private GitHub Security Advisories; non-custodial zero-PII architecture; CI blocks any private weight artifacts).
- **Contributing & support:** See [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md), and [`SUPPORT.md`](./SUPPORT.md).
- **Legal notice:** Thamara provides statistical tail-risk estimates and portfolio risk weights for informational and software integration purposes only. It is **not** investment, trading, brokerage, tax, or legal advice, and holds **zero custody** over user funds. Licensed MIT for the SDKs, skill definitions, and registry manifests in this repository.
