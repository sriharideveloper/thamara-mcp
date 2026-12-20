# Orion Finance × skfolio — Sandbox Pilot Integration Kit

Drop-in, zero-dependency Python integration tailored for **Orion Finance's onchain smart-contract vault infrastructure** (privacy, permissions, and verifiable digital-twin track records) and **`skfolio` / `scikit-learn` workflows**.

- **Zero private code / zero model weights:** Calls the live public API (`https://thamara.onrender.com/v1/risk/portfolio`).
- **Privacy-preserving attestations:** Emits deterministic SHA-256 commitments (`input_commitment_sha256`, `weights_sha256`, `thamara_forecast_hash`, `attestation_sha256`) so vaults can prove risk-check integrity onchain **without exposing raw strategy prices or proprietary allocations**.
- **Low cost for multi-asset vaults:** One `/v1/risk/portfolio` call covers 2–64 assets (`$0.005`/call after the free evaluation tier).

---

## How It Fits Orion Finance Vaults

```text
Vault Price Matrix [T × N] (private in RAM)
   │
   ├─► SHA-256 input_commitment (local, zero leakage)
   │
   ├─► POST /v1/risk/portfolio (Thamara ONNX Risk Oracle)
   │       └─► returns Mean-CVaR weights, cash_weight, cvar_95_daily,
   │           p_dd_h16, and deterministic SHA-256 forecast_hash
   │
   ├─► apply_vault_circuit_breaker(...)
   │       └─► enforces max_weight, per-asset crash veto, turnover band,
   │           and portfolio stress cash floor
   │
   └─► build_rebalance_attestation(...)
           └─► vault digital-twin / smart-contract audit receipt
               (no raw prices; set include_weights_in_public_receipt=False
                to publish only weights_sha256)
```

---

## Quickstart (Zero Installs — Python 3.9+ Stdlib)

```bash
git clone https://github.com/sriharideveloper/thamara-mcp.git
cd thamara-mcp

# 1. Run sandbox vault adapter & print a SHA-256 verified attestation receipt
python integrations/orion-skfolio/orion_risk_oracle.py

# 2. Run causal walk-forward benchmark vs equal-weight / inv-vol (and skfolio MeanRisk CVaR if installed)
pip install skfolio pandas   # optional: enables direct skfolio_min_cvar comparison
python integrations/orion-skfolio/benchmark_vs_skfolio.py --max-steps 8
```

---

## Python Usage (`fit`-Style Drop-In)

```python
from orion_risk_oracle import ThamaraVaultRiskAdapter

adapter = ThamaraVaultRiskAdapter(
    api_key=None,              # auto-mints 25 free trial calls, or pass high-limit eval key
    kind="eq1d",
    dd_throttle=0.22,
    max_weight=0.35,
    band=0.02,
    max_single_dd_prob=0.65,   # veto single asset on acute crash risk
    stress_cash_floor=0.50,    # shift >=50% to cash during systemic stress
)
adapter.fit(price_df_or_dict, vault_id="orion-digital-twin-01", include_weights_in_public_receipt=False)

target_weights = adapter.weights_
cash_reserve = adapter.cash_weight_
audit_receipt = adapter.last_attestation_
```

---

## Suggested Zero-Risk Sandbox Pilot Structure

1. **Sandbox Evaluation (Free, No Capital at Risk):** Run `ThamaraVaultRiskAdapter` inside Orion's digital-twin testnet alongside `skfolio` baselines; we provide a higher-limit evaluation API key on request.
2. **Optional Commercial Rev-Share:** If Orion vaults adopt Thamara in production, settle cleanly via native EVM USDC (`Base` / `Arbitrum` / `Ethereum` / `Polygon` / `Optimism`) with an automated revenue share per `N` paid requests — zero upfront retainer required.
3. **Co-Marketing:** Joint benchmark write-up comparing calibrated forward CVaR/drawdown throttling vs classical `skfolio` estimators, verified via public OpenTimestamps proofs in [`oracle/`](../../oracle/README.md).

---

*Scope note: Thamara provides probabilistic tail-risk geometry and sizing estimates only — not directional buy/sell alpha or financial advice. Licensed MIT.*
