"""Tests for PR 3: narrative consistency, UTF-8 cleanliness, uv run, and email privacy."""

import pathlib
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class NarrativeAndHygieneTests(unittest.TestCase):
    """Guard against P1 documentation drift, corrupted UTF-8, and raw email leaks."""

    def test_eod_ritual_has_no_utf8_replacement_chars(self):
        text = (REPO_ROOT / "docs" / "EOD-RITUAL.md").read_text(encoding="utf-8")
        self.assertNotIn("\ufffd", text)

    def test_start_ai_agents_prompt_uses_uv_run_not_bare_python(self):
        text = (REPO_ROOT / "docs" / "START-AI-AGENTS-PROMPT.md").read_text(encoding="utf-8")
        self.assertNotIn("`python tools/", text)
        self.assertIn("`uv run python tools/apply_okf_frontmatter.py`", text)

    def test_agent_plugins_spec_has_no_raw_personal_email(self):
        text = (
            REPO_ROOT / "docs" / "governance" / "DSOM-AGENT-PLUGINS-SPECIFICATION.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("linuxmalaysia@gmail.com", text)

    def test_cognitive_twin_protocol_has_no_unfilled_placeholder(self):
        text = (
            REPO_ROOT / "docs" / "governance" / "AI-COGNITIVE-TWIN-PROTOCOL.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("[FILL IN:", text)

    def test_gitops_strategy_has_no_duplicate_4_3_heading(self):
        text = (
            REPO_ROOT / "docs" / "governance" / "GITOPS-AIOPS-ANSIBLE-STRATEGY.md"
        ).read_text(encoding="utf-8")
        self.assertEqual(text.count("### 4.3 "), 1)

    def test_start_here_has_no_stale_27_law_count_or_duplicate_entry_points(self):
        text = (REPO_ROOT / "START-HERE.md").read_text(encoding="utf-8")
        self.assertNotIn("27 Core Constitutional", text)
        self.assertNotIn("27 Constitutional", text)
        self.assertNotIn("### Entry Point 3:", text)
        self.assertNotIn("### Entry Point 4:", text)


if __name__ == "__main__":
    unittest.main()
