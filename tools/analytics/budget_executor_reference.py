#!/usr/bin/env python3
"""Reference executor for the DSOM OKF v0.2 Attested Computation budget pacing example."""

from __future__ import annotations

from typing import Any


def get_monthly_budget_sql() -> str:
    """Return the sanctioned PostgreSQL 17 query attested by docs/reference/attested-computation-budget-cap-example.md."""
    return """
    SELECT
      COALESCE(SUM(cost_amount), 0) AS spend_amount,
      COALESCE(SUM(tokens_in), 0) AS tokens_in,
      COALESCE(SUM(tokens_out), 0) AS tokens_out,
      COALESCE(SUM(cached_tokens), 0) AS cached_tokens,
      COUNT(*) AS request_count
    FROM ledger_entries
    WHERE date_trunc('month', ts) = date_trunc('month', now())
    """


def compute_budget_receipt(
    month_spend: float,
    warning_limit: float = 500.0,
    hard_ceiling: float = 700.0,
    currency: str = "MYR",
) -> dict[str, Any]:
    """Build a deterministic budget receipt matching the OKF v0.2 routing thresholds."""
    remaining = round(max(0.0, hard_ceiling - month_spend), 4)
    utilisation_pct = round((month_spend / hard_ceiling) * 100.0, 2) if hard_ceiling > 0 else 0.0
    if month_spend >= hard_ceiling:
        routing_mode = "fail_closed_local_only"
    elif month_spend >= warning_limit:
        routing_mode = "warn_prefer_local"
    else:
        routing_mode = "normal"

    return {
        "currency": currency,
        "month_spend": round(month_spend, 4),
        "warning_limit": warning_limit,
        "hard_ceiling": hard_ceiling,
        "remaining": remaining,
        "utilisation_pct": utilisation_pct,
        "routing_mode": routing_mode,
    }
