#!/usr/bin/env python3
"""Deterministic (Zero-LLM) OKF v0.2 Attester Reference Implementation.

Verifies two invariants with Python stdlib only:
1. Static SQL Attestation: The sanctioned SQL block in
   docs/reference/attested-computation-budget-cap-example.md matches the exact SQL in
   tools/analytics/budget_executor_reference.py after whitespace normalisation.
2. Receipt Attestation: Mechanically checks remaining, utilisation_pct, and routing_mode
   against warning_limit and hard_ceiling thresholds.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CONTRACT_PATH = REPO_ROOT / "docs" / "reference" / "attested-computation-budget-cap-example.md"
EXECUTOR_PATH = REPO_ROOT / "tools" / "analytics" / "budget_executor_reference.py"


def _normalise_sql(sql: str) -> str:
    return re.sub(r"\s+", " ", sql.strip())


def extract_contract_sql(contract_path: Path = CONTRACT_PATH) -> str:
    text = contract_path.read_text(encoding="utf-8")
    match = re.search(r"```sql\s*\n(.*?)\n```", text, re.DOTALL)
    if not match:
        raise ValueError(f"No ```sql block found in {contract_path}")
    return _normalise_sql(match.group(1))


def extract_executor_sql(executor_path: Path = EXECUTOR_PATH) -> str:
    text = executor_path.read_text(encoding="utf-8")
    fn_idx = text.find("def get_monthly_budget_sql")
    if fn_idx == -1:
        raise ValueError(f"get_monthly_budget_sql not found in {executor_path}")
    snippet = text[fn_idx : fn_idx + 1200]
    match = re.search(r'return\s+"""\s*\n(.*?)\n\s*"""', snippet, re.DOTALL)
    if not match:
        raise ValueError("SQL query block not found inside get_monthly_budget_sql")
    return _normalise_sql(match.group(1))


def attest_sql_parity(
    contract_path: Path = CONTRACT_PATH,
    executor_path: Path = EXECUTOR_PATH,
) -> dict[str, Any]:
    contract_sql = extract_contract_sql(contract_path)
    executor_sql = extract_executor_sql(executor_path)
    digest = hashlib.sha256(contract_sql.encode("utf-8")).hexdigest()[:16]
    passed = contract_sql == executor_sql
    return {
        "attested": passed,
        "sql_sha256_prefix": digest,
        "contract": contract_path.name,
        "executor": executor_path.name,
        "mismatch": None if passed else {"contract": contract_sql, "executor": executor_sql},
    }


def attest_budget_receipt(receipt: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = (
        "currency",
        "month_spend",
        "warning_limit",
        "hard_ceiling",
        "remaining",
        "utilisation_pct",
        "routing_mode",
    )
    for key in required:
        if key not in receipt:
            errors.append(f"Missing receipt field '{key}'")
    if errors:
        return errors

    spend = float(receipt["month_spend"])
    warn = float(receipt["warning_limit"])
    hard = float(receipt["hard_ceiling"])
    expected_remaining = round(max(0.0, hard - spend), 4)
    expected_util = round((spend / hard) * 100.0, 2) if hard > 0 else 0.0
    if spend >= hard:
        expected_mode = "fail_closed_local_only"
    elif spend >= warn:
        expected_mode = "warn_prefer_local"
    else:
        expected_mode = "normal"

    if abs(float(receipt["remaining"]) - expected_remaining) > 0.001:
        errors.append(f"remaining mismatch: got {receipt['remaining']}, expected {expected_remaining}")
    if abs(float(receipt["utilisation_pct"]) - expected_util) > 0.02:
        errors.append(f"utilisation_pct mismatch: got {receipt['utilisation_pct']}, expected {expected_util}")
    if receipt["routing_mode"] != expected_mode:
        errors.append(f"routing_mode mismatch: got {receipt['routing_mode']!r}, expected {expected_mode!r}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="OKF v0.2 deterministic attester reference.")
    parser.add_argument("--contract", type=Path, default=CONTRACT_PATH, help="Path to OKF contract markdown.")
    parser.add_argument("--executor", type=Path, default=EXECUTOR_PATH, help="Path to executor python file.")
    args = parser.parse_args()

    sql_result = attest_sql_parity(args.contract, args.executor)
    if not sql_result["attested"]:
        print(json.dumps(sql_result, indent=2), file=sys.stderr)
        return 1

    print(json.dumps({"sql_attestation": sql_result}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
