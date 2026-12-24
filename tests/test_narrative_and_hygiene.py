"""Tests for PR 3: narrative consistency, UTF-8 cleanliness, uv run, QMD exception, and email privacy."""

import pathlib
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class NarrativeAndHygieneTests(unittest.TestCase):
    """Guard against P1 documentation drift, corrupted UTF-8, and raw email leaks."""

    def test_eod_ritual_has_no_utf8_replacement_chars_or_broken_heading(self):
        text = (REPO_ROOT / "docs" / "EOD-RITUAL.md").read_text(encoding="utf-8")
        self.assertNotIn("\ufffd", text)
        self.assertNotIn("###  Step 1b", text)

    def test_start_ai_agents_prompt_uses_uv_run_and_leads_with_antigravity(self):
        text = (REPO_ROOT / "docs" / "START-AI-AGENTS-PROMPT.md").read_text(encoding="utf-8")
        self.assertNotIn("`python tools/", text)
        self.assertIn("`uv run python tools/apply_okf_frontmatter.py`", text)
        self.assertIn("Google Antigravity, Hermes", text)

    def test_agent_plugins_spec_has_no_raw_personal_email(self):
        text = (
            REPO_ROOT / "docs" / "governance" / "DSOM-AGENT-PLUGINS-SPECIFICATION.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("linuxmalaysia@gmail.com", text)

    def test_cognitive_twin_protocol_has_no_unfilled_placeholder_and_has_template(self):
        text = (
            REPO_ROOT / "docs" / "governance" / "AI-COGNITIVE-TWIN-PROTOCOL.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("[FILL IN:", text)
        self.assertTrue(
            (REPO_ROOT / "templates" / "AI-COGNITIVE-TWIN-PROTOCOL.template.md").is_file()
        )

    def test_gitops_strategy_has_unique_section_4_headings(self):
        text = (
            REPO_ROOT / "docs" / "governance" / "GITOPS-AIOPS-ANSIBLE-STRATEGY.md"
        ).read_text(encoding="utf-8")
        self.assertEqual(text.count("### 4.3 "), 1)
        self.assertEqual(text.count("### 4.4 "), 1)
        self.assertEqual(text.count("### 4.5 "), 1)
        self.assertEqual(text.count("### 4.6 "), 1)

    def test_reconciled_counts_across_navigation_docs(self):
        start_here = (REPO_ROOT / "START-HERE.md").read_text(encoding="utf-8")
        self.assertNotIn("27 Core Constitutional", start_here)
        self.assertNotIn("27 Constitutional", start_here)
        self.assertNotIn("### Entry Point 3:", start_here)
        self.assertNotIn("### Entry Point 4:", start_here)

        llms_txt = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertNotIn("22+ rules", llms_txt)

        init_seq = (
            REPO_ROOT / "docs" / "governance" / "AI-INITIALIZATION-SEQUENCE.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("11 Entry Points", init_seq)

        masterclass = (
            REPO_ROOT / "docs" / "tutorials" / "TEAM-DSOM-MASTERCLASS.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("29 Constitutional AI Laws", masterclass)

        guardrails = (
            REPO_ROOT / "docs" / "governance" / "AI-GUARDRAILS-MASTER-GUIDE.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("all 29 binding sovereign operational rules", guardrails)

    def test_qmd_guide_notes_rule_27_optional_node_exception(self):
        text = (
            REPO_ROOT / "docs" / "how-to" / "install-and-use-qmd-search.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Rule 27 Optional Node.js Exception", text)


if __name__ == "__main__":
    unittest.main()
