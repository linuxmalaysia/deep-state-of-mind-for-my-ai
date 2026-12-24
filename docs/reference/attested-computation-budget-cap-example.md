---
okf_version: 0.2
type: Attested Computation
title: "Reference Attested Computation: Monthly AI Budget Pacing Gate"
timestamp: "2026-12-24T12:20:00Z"
description: "Runnable DSOM reference implementation of an OKF v0.2 Attested Computation separating policy thresholds, sanctioned SQL execution, and zero-LLM Python receipt attestation."
topics: ["okf-v02", "attested-computation", "budget", "reference", "guardrails"]
resource: "/docs/reference/attested-computation-budget-cap-example.md"
sources:
  - id: okf-attested-computations
    title: "Attested Computations in Open Knowledge Format (OKF v0.2)"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/docs/explanation/attested-computations-okf.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/explanation/attested-computations-okf.md"
    type: architecture_spec
spec_version: "0.2"
concept_id: attested_computation_budget_cap_reference
status: stable
stale_after: "2027-12-24"
generated: {by: "Google Antigravity", timestamp: "2026-12-24T12:20:00Z"}
verified: true
runtime: "postgres"
executor:
  resource: "tools/analytics/budget_executor_reference.py#get_monthly_budget_sql"
  receipt: ["currency", "month_spend", "warning_limit", "hard_ceiling", "remaining", "utilisation_pct", "routing_mode"]
attester:
  resource: "tools/analytics/attest_budget_reference.py"
---
# Reference Attested Computation: Monthly AI Budget Pacing Gate

This reference contract turns [`docs/explanation/attested-computations-okf.md`](../explanation/attested-computations-okf.md) into runnable, copy-pasteable production code. It separates policy thresholds from the sanctioned SQL executor and deterministic no-LLM Python attester.

## Sanctioned PostgreSQL 17 Computation

```sql
SELECT
  COALESCE(SUM(cost_amount), 0) AS spend_amount,
  COALESCE(SUM(tokens_in), 0) AS tokens_in,
  COALESCE(SUM(tokens_out), 0) AS tokens_out,
  COALESCE(SUM(cached_tokens), 0) AS cached_tokens,
  COUNT(*) AS request_count
FROM ledger_entries
WHERE date_trunc('month', ts) = date_trunc('month', now())
```

## Deterministic Routing Thresholds

| Condition | Attested `routing_mode` | Operational Gate |
| :--- | :--- | :--- |
| `month_spend < warning_limit` | `normal` | Standard hybrid routing policy. |
| `warning_limit <= month_spend < hard_ceiling` | `warn_prefer_local` | Route non-critical tasks to local inference. |
| `month_spend >= hard_ceiling` | `fail_closed_local_only` | Fail-closed local-only lock; block external paid API calls. |

## Mechanical Verification (Zero-LLM Attestation Gate)

```bash
uv run python tools/analytics/attest_budget_reference.py
```

## SOURCES

- [`tools/analytics/budget_executor_reference.py`](../../tools/analytics/budget_executor_reference.py) — Reference executor holding the sanctioned SQL block and receipt builder.
- [`tools/analytics/attest_budget_reference.py`](../../tools/analytics/attest_budget_reference.py) — Deterministic stdlib attester verifying SQL parity and receipt maths.
- [`docs/explanation/attested-computations-okf.md`](../explanation/attested-computations-okf.md) — Architectural theory of OKF v0.2 Attested Computations.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-24*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
