"""Tests for PR 1: Antigravity 24 KB rule cap and zero Windows file:///d:/ links."""

import pathlib
import re
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

import check_docs_links  # noqa: E402

FENCED_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)
WIN_FILE_URI_RE = re.compile(r"file:///[a-zA-Z]:/")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


class RuleFileSizeTests(unittest.TestCase):
    """Enforce Antigravity's 24,000-byte per-file rule limit."""

    def test_root_agents_under_4kb_and_24kb_cap(self):
        size = (REPO_ROOT / "AGENTS.md").stat().st_size
        self.assertLessEqual(size, 4000, f"AGENTS.md is {size} bytes (> 4000)")
        self.assertLessEqual(size, 24000)

    def test_core_rulebook_under_16kb_and_24kb_cap(self):
        size = (REPO_ROOT / ".agents" / "AGENTS.md").stat().st_size
        self.assertLessEqual(size, 16000, f".agents/AGENTS.md is {size} bytes (> 16000)")
        self.assertLessEqual(size, 24000)

    def test_core_rulebook_preserves_persona_and_dts(self):
        text = (REPO_ROOT / ".agents" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("<RULE[PERSONA.md]>", text)
        self.assertIn("<!-- dts:start -->", text)
        self.assertIn("<!-- dts:end -->", text)


class DocsWindowsLinkGuardTests(unittest.TestCase):
    """Ensure zero hardcoded Windows file:///d:/ links across all docs/."""

    FIXED_DOCS = [
        REPO_ROOT / "docs" / "governance" / "AI-GUARDRAILS-MASTER-GUIDE.md",
        REPO_ROOT / "docs" / "governance" / "DOWNSTREAM-DSOM-COMPLIANCE-MANDATE.md",
        REPO_ROOT / "docs" / "governance" / "DSOM-AGENT-PLUGINS-SPECIFICATION.md",
    ]

    def test_zero_windows_file_uris_across_all_docs(self):
        docs_dir = REPO_ROOT / "docs"
        hits = []
        for md in sorted(docs_dir.rglob("*.md")):
            if md.is_symlink() or any(part.startswith(".") for part in md.relative_to(docs_dir).parts):
                continue
            stripped = FENCED_BLOCK_RE.sub("", md.read_text(encoding="utf-8"))
            for match in WIN_FILE_URI_RE.finditer(stripped):
                hits.append(f"{md.relative_to(REPO_ROOT)}: {match.group(0)}")
        self.assertEqual(hits, [], f"Found Windows file URIs: {hits}")

    def test_fixed_governance_relative_links_resolve(self):
        missing = []
        for md in self.FIXED_DOCS:
            stripped = FENCED_BLOCK_RE.sub("", md.read_text(encoding="utf-8"))
            for target in MD_LINK_RE.findall(stripped):
                if target.startswith(("http://", "https://", "mailto:", "#", "file:///")):
                    continue
                clean = target.split("#", 1)[0].strip()
                if not clean:
                    continue
                resolved = (md.parent / clean).resolve()
                if not resolved.exists():
                    missing.append(f"{md.relative_to(REPO_ROOT)} -> {target}")
        self.assertEqual(missing, [], f"Broken relative links: {missing}")

    def test_check_docs_links_rejects_windows_file_uri(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            gov = root / "docs" / "governance"
            gov.mkdir(parents=True)
            (gov / "bad.md").write_text(
                "See [Broken](file:///d:/Users/Example/doc.md).\n",
                encoding="utf-8",
            )
            errors = check_docs_links.validate_links(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("hardcoded Windows file URI", errors[0])


if __name__ == "__main__":
    unittest.main()
