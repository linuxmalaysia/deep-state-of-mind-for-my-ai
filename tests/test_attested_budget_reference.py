"""Unit tests for E-01 runnable OKF v0.2 Attested Computation and E-02 Active FastMCP Credential Guardian."""

import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools" / "analytics"))
sys.path.insert(0, str(REPO_ROOT / "tools" / "mcp"))

import attest_budget_reference as attester  # noqa: E402
import budget_executor_reference as executor  # noqa: E402
import credential_guardian as guardian  # noqa: E402


class AttestedBudgetReferenceTests(unittest.TestCase):
    """Verify static SQL parity and deterministic budget receipt attestation."""

    def test_contract_and_executor_sql_parity_passes(self):
        result = attester.attest_sql_parity()
        self.assertTrue(result["attested"], f"SQL parity failed: {result}")
        self.assertEqual(len(result["sql_sha256_prefix"]), 16)
        self.assertIsNone(result["mismatch"])

    def test_tampered_executor_sql_fails_attestation(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad_exec = pathlib.Path(tmp) / "bad_executor.py"
            bad_exec.write_text(
                'def get_monthly_budget_sql():\n    return """\n    SELECT 1\n    """\n',
                encoding="utf-8",
            )
            result = attester.attest_sql_parity(executor_path=bad_exec)
            self.assertFalse(result["attested"])
            self.assertIsNotNone(result["mismatch"])

    def test_receipt_attestation_covers_all_routing_modes_and_tampering(self):
        for spend, mode in (
            (120.5, "normal"),
            (550.0, "warn_prefer_local"),
            (725.0, "fail_closed_local_only"),
        ):
            with self.subTest(spend=spend, mode=mode):
                receipt = executor.compute_budget_receipt(spend)
                self.assertEqual(receipt["routing_mode"], mode)
                self.assertEqual(attester.attest_budget_receipt(receipt), [])

        tampered = executor.compute_budget_receipt(725.0)
        tampered["routing_mode"] = "normal"
        errors = attester.attest_budget_receipt(tampered)
        self.assertTrue(any("routing_mode mismatch" in e for e in errors))


class ActiveFastMcpCredentialGuardianTests(unittest.TestCase):
    """Verify Active-State FastMCP Credential Guardian blocks secrets and passes clean payloads."""

    def test_clean_payload_passes(self):
        self.assertIsNone(guardian.guard_mcp_payload({"topic": "OKF v0.2 governance", "limit": 10}))
        self.assertIsNone(guardian.guard_mcp_payload(None))

    def test_blocks_all_credential_patterns(self):
        samples = [
            "ghp_1234567890123456789012345",
            "github_pat_1234567890_abcdefghij12345",
            "glpat-abcdef1234567890",
            "sk-1234567890abcdefghij12345",
            "AKIA1234567890ABCDEF",
            "-----BEGIN OPENSSH PRIVATE KEY-----",
        ]
        for token in samples:
            with self.subTest(token=token[:12]):
                msg = guardian.guard_mcp_payload({"body": f"leak: {token}"})
                self.assertIsNotNone(msg)
                self.assertIn("DSOM Credential Guardian", msg)


if __name__ == "__main__":
    unittest.main()
