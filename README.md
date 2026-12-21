# Thamara Risk Oracle — MCP Server, Agent Skill & Zero-Dep SDKs

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-sriharideveloper-thamara-mcp-efff2096/badge.svg)](https://www.tensorblock.co/mcp/servers/github-sriharideveloper-thamara-mcp-efff2096)

[![Glama Score](https://glama.ai/mcp/connectors/io.github.sriharideveloper/thamara-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.sriharideveloper/thamara-mcp)
[![MCPTry](https://mcptry.com/badge/io.github.sriharideveloper/thamara-mcp)](https://mcptry.com/servers/io.github.sriharideveloper/thamara-mcp)
[![CI](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/ci.yml)
[![Play 1 — Hourly Oracle](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/oracle-ledger.yml/badge.svg)](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/oracle-ledger.yml)
[![Play 3 — Weekly Benchmarks](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/verify-benchmarks.yml/badge.svg)](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/verify-benchmarks.yml)
[![Play 5 — Broker Receipts](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/alpaca-receipts.yml/badge.svg)](https://github.com/sriharideveloper/thamara-mcp/actions/workflows/alpaca-receipts.yml)

**Calibrated probabilistic market risk, tail CVaR, drawdown crash probabilities, and cash-gated Mean-CVaR portfolio sizing for autonomous trading bots, onchain vaults, and coding agents.**

- **Live API & Interactive Leaderboard:** [`https://thamara.onrender.com`](https://thamara.onrender.com) · [13-Model World Observatory](https://thamara.onrender.com/#world-bench) · [Live CI Proof Ledger](https://thamara.onrender.com/#live-proof)
- **Streamable HTTP MCP:** `https://thamara.onrender.com/mcp` (`9` annotated tools · Grade `A` TDQS on Glama · `95/100` on MCPTry)
- **Live Model:** `thamara-v18-s30m` (`v18b R1`, 32.8M ONNX float32, monotonic `RiskRefiner` thresholds `2% ≥ 5% ≥ 10%`)
- **Zero-Friction Trial:** `25` free calls (no signup, no credit card) via `mint_trial_key` or `POST /v1/billing/trial`
- **Autonomous Billing:** `$0.005/call` (`200 calls / 1 USDC`) natively on Base, Arbitrum, Polygon, Optimism, and Ethereum (`HTTP 402` / `x-payment-info` self-topup + cancellable recurring subscriptions)

---

## 13-Model Frozen World Benchmark (`N = 1,000`, Base Rate `2.30%`)

All models evaluated on the identical out-of-sample crash question (*"will this coin drop ≥2% within 64 minutes?"*, SHA-256 `1623b2fa…08f3`, 10 Binance pairs, Oct 2026):

| Model | Family | Brier ↓ | Skill% ↑ | Log Loss ↓ | AUC ↑ | ECE ↓ | Mean% |
|---|---|---:|---:|---:|---:|---:|---:|
| **`Thamara v18b R1`** *(LIVE API)* | Financial World Model | **`0.02128`** | **`+5.30%`** | **`0.0959`** | `0.7573` | `0.0069` | **`2.50%`** |
| `Thamara v14` *(prior live)* | Financial World Model | `0.02126` | `+5.40%` | `0.0969` | `0.7622` | `0.0051` | `2.21%` |
| `XGBoost` *(in-domain Sep '26)* | GBDT | `0.02181` | `+2.96%` | `0.1028` | **`0.7703`** | `0.0128` | `1.15%` |
| `GARCH(1,1) Student-t MC` | Econometrics | `0.02203` | `+1.96%` | `0.1114` | `0.7308` | `0.0110` | `1.29%` |
| `LightGBM` *(in-domain Sep '26)* | GBDT | `0.02226` | `+0.95%` | `0.1165` | `0.7554` | `0.0162` | `0.73%` |
| `Amazon Chronos-2` (`q05/q95` bound) | Open TSFM | `0.02231` | `+0.70%` | `0.1574` | `0.6973` | `0.0179` | `1.74%` |
| `RiskMetrics EWMA` (`λ=0.94`) | Classical Vol | `0.02266` | `-0.84%` | `0.1494` | `0.7461` | `0.0170` | `1.16%` |
| `Chronos-Bolt-Base` (`q10/q90` bound) | Open TSFM | `0.02290` | `-1.93%` | `0.1764` | `0.6860` | `0.0198` | `0.70%` |
| `Drex Max v2` (`2026-12-11`) | Finance LLM | `0.02350` | `-4.57%` | `0.1181` | `0.7616` | `0.0426` | `6.42%` |
| `Drex Max Finance` (`v1`) | Finance LLM | `0.02593` | `-15.38%` | `0.1345` | `0.7669` | `0.0621` | `8.51%` |

- Also beats `GARCH(1,1)` on **6 of 7** asset classes in multi-asset CRPS validation (`cmd1d`, `fx1d`, `perp1m`, `rate1d`, `spot1m`, `vol1d`; only daily `eq1d` trails).
- **Honest scope:** Thamara predicts calibrated distribution shape and crash odds — **not** directional buy/sell alpha (and does not read PDFs/text like multimodal LLMs). Use it strictly as a deterministic **pre-trade sizing, stop-distance, and crash circuit-breaker layer**.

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

### Direct Autonomous Agent Discovery
- `GET https://thamara.onrender.com/llms.txt` · `/llms-full.txt`
- `GET https://thamara.onrender.com/openapi.json` (OpenAPI 3.1)
- `GET https://thamara.onrender.com/.well-known/ai-catalog.json` (ARD v1.0)
- `GET https://thamara.onrender.com/v1/public/proof` (live CI & OpenTimestamps JSON mirror)

Or copy directly from [`mcp.json`](./mcp.json), [`SKILL.md`](./SKILL.md), or [`server.json`](./server.json) in this repository.

---

## Available MCP Tools (9)

> **Header-only auth (zero credentials in tool arguments):** Configure `x-api-key: ${THAMARA_API_KEY}` or `Authorization: Bearer ${THAMARA_API_KEY}` once in your MCP client config (`mcp.json` `headers`). MCP tools never accept `api_key` as a tool argument so secrets stay out of model context and chat logs.

1. `mint_trial_key` — Issue an instant API key with `25` free trial calls (no credit card).
2. `forecast_risk` — Return `p01..p99` quantiles, `cvar_95`, `p_drawdown`, regime, crowd mix, and deterministic `forecast_hash`.
3. `optimize_portfolio` — Return drawdown-throttled Mean-CVaR cash and asset weights across 2–64 assets.
4. `get_pricing_and_wallet` — Inspect live call pricing, subscription tiers, and verified 5-chain USDC payout address.
5. `build_usdc_payment_tx` — Construct exact unsigned ERC-20 calldata + EIP-681 URI for autonomous bot settlement.
6. `claim_usdc_payment` — Verify an on-chain USDC `tx_hash` and credit the header key (or issue a new paid key if unset).
7. `check_usage` — View remaining credits and recent telemetry summary for the configured header key.
8. `roll_api_key` — Rotate the configured header key without losing balances or subscriptions.
9. `manage_subscription` — Check, pause, resume, or cancel `thm_sub_` recurring plans for the configured header key.

---

## Drop-In SDKs, Integrations & Evaluator Adapters

Zero external packages beyond Python 3.9+ or Node 18+ stdlib:

```bash
python examples/bot_guardrail.py   # Python trading bot crash gate + Mean-CVaR sizer
node examples/bot_guardrail.mjs    # Node 18+ equivalent
```

- **SDKs:** [`sdk/thamara.py`](./sdk/thamara.py) · [`sdk/thamara.mjs`](./sdk/thamara.mjs)
- **Institutional Vault & `skfolio` Sandbox Kit:** [`integrations/orion-skfolio/`](./integrations/orion-skfolio/README.md) — `fit`/`predict`/`transform` adapter, salted HMAC-SHA256 privacy-preserving attestations, fail-closed crash circuit-breakers, and walk-forward `skfolio` / `scipy` Min-CVaR LP benchmark.
- **API-Only Independent Evaluator Adapters (Zero Weights Exposed):** [`submissions/evaluators/`](./submissions/evaluators/README.md) — wrappers for `SalesforceAIResearch/gift-eval` and `autogluon/fev` (`fev-bench`).

---

## Live External Verification Ledgers (Zero Weights / Zero Private Code)

1. **[Ex-Ante Risk Oracle Ledger (`oracle/`)](./oracle/README.md):** Hourly GitHub Action commits hash-chained forecasts *before* future market bars exist, anchors immutable batches onto the Bitcoin blockchain via OpenTimestamps (`ots`), and scores matured `1h / 4h / 16h / 64h` outcomes vs causal EWMA (`λ=0.94`).
2. **[Weekly Walk-Forward Verification (`benchmarks/`)](./benchmarks/README.md):** Reproducible live-API benchmark suite (`python scripts/verify_live_benchmarks.py`) auditing quantile/threshold monotonicity, SHA-256 `forecast_hash`, HTTP latency, CRPS, MACE, coverage, and Drawdown Brier on unseen public bars.
3. **[Read-Only Broker Receipts (`broker/`)](./broker/README.md):** Daily strictly `GET`-only Alpaca paper broker NAV, open weights, closed fill receipts, and OpenTimestamps snapshots (zero PII).

---

## Scope, Security & Legal Notice

- **Security & disclosures:** [`SECURITY.md`](./SECURITY.md) (non-custodial zero-PII architecture; CI blocks any private weight artifacts).
- **Contributing & support:** [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md), and [`SUPPORT.md`](./SUPPORT.md).
- **Legal notice:** Statistical tail-risk estimates and portfolio weights for informational/software integration use only — **not** investment, trading, brokerage, tax, or legal advice; zero custody of funds. MIT licensed for SDKs, skills, and manifests in this repository.
