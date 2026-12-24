"""Unit tests for tools/verify_dsom_okf.py (stdlib downstream validator)."""

import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
import verify_dsom_okf as v  # noqa: E402


class VerifyDsomOkfTests(unittest.TestCase):
    """Verify OKF v0.2, link, rule-cap, and secret checks on isolated fixtures."""

    def test_clean_repo_passes_all_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "AGENTS.md").write_text(
                "---\n"
                "okf_version: 0.2\n"
                "type: documentation\n"
                "title: \"Gateway\"\n"
                "timestamp: \"2026-12-24T00:00:00Z\"\n"
                "description: \"Root gateway.\"\n"
                "topics: [\"dsom\"]\n"
                "status: stable\n"
                "verified: true\n"
                "---\n"
                "# Gateway\nSee [Guide](guide.md).\n",
                encoding="utf-8",
            )
            (root / "guide.md").write_text(
                "---\n"
                "okf_version: 0.2\n"
                "type: how-to\n"
                "title: \"Guide\"\n"
                "timestamp: \"2026-12-24T00:00:00Z\"\n"
                "description: \"Sample guide.\"\n"
                "topics: [\"guide\"]\n"
                "status: stable\n"
                "verified: true\n"
                "---\n"
                "# Guide\n",
                encoding="utf-8",
            )
            self.assertEqual(v.check_okf_markdown(root, strict_v02=True), [])
            self.assertEqual(v.check_markdown_links(root), [])
            self.assertEqual(v.check_rule_byte_caps(root), [])
            self.assertEqual(v.check_secrets(root), [])

    def test_detects_bom_and_wrong_topics_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "bom.md").write_bytes(b"\xef\xbb\xbf---\nokf_version: 0.2\n---\n")
            (root / "order.md").write_text(
                "---\n"
                "okf_version: 0.2\n"
                "type: documentation\n"
                "title: \"Bad Order\"\n"
                "timestamp: \"2026-12-24T00:00:00Z\"\n"
                "topics: [\"dsom\"]\n"
                "description: \"Wrong order.\"\n"
                "---\n",
                encoding="utf-8",
            )
            errs = v.check_okf_markdown(root)
            self.assertTrue(any("UTF-8 BOM" in e for e in errs))
            self.assertTrue(any("immediately follow" in e for e in errs))

    def test_detects_rule_cap_windows_link_and_secret_leak(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "AGENTS.md").write_text("x" * 25000, encoding="utf-8")
            (root / "win.md").write_text("See [Win](file:///d:/Users/Test/doc.md).\n", encoding="utf-8")
            (root / "leak.txt").write_text("token = 'ghp_1234567890123456789012345'\n", encoding="utf-8")
            self.assertEqual(len(v.check_rule_byte_caps(root)), 1)
            self.assertTrue(any("hardcoded Windows file URI" in e for e in v.check_markdown_links(root)))
            self.assertTrue(any("API/Git bearer token" in e for e in v.check_secrets(root)))


if __name__ == "__main__":
    unittest.main()
