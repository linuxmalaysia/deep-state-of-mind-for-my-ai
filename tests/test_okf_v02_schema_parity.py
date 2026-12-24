"""Tests for PR 2: OKF v0.2 schema parity (canonical boolean verified and topics after description)."""

import pathlib
import re
import sys
import unittest

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
import apply_okf_frontmatter as okf  # noqa: E402


class OkfV02SchemaParityTests(unittest.TestCase):
    """Verify canonical verified: bool and topics-after-description serialisation."""

    CANONICAL_DOCS = [
        REPO_ROOT / "docs" / "START-AI-AGENTS-PROMPT.md",
        REPO_ROOT / "docs" / "OKF-ADOPTION-GUIDE.md",
        REPO_ROOT / "docs" / "explanation" / "attested-computations-okf.md",
        REPO_ROOT / "docs" / "governance" / "MINTLIFY-ONE-WAY-SYNC-PIPELINE.md",
        REPO_ROOT / "docs" / "governance" / "MINTLIFY-USER-MANUAL-SYNC-GUIDE.md",
        REPO_ROOT / "docs" / "governance" / "TECHNICAL-BOOK-DESIGN-AND-PDF-COMPILER-PROMPT-GUIDE.md",
        REPO_ROOT / "docs" / "governance" / "DSOM-AGENT-PLUGINS-SPECIFICATION.md",
    ]

    def test_serialise_places_topics_immediately_after_description(self):
        fm = {
            "okf_version": "0.2",
            "type": "documentation",
            "title": "Sample",
            "timestamp": "2026-12-24T00:00:00Z",
            "topics": ["dsom"],
            "description": "Sample description.",
        }
        rendered = okf.serialise_frontmatter(fm, "docs/sample.md", "sample.md")
        lines = [ln.strip() for ln in rendered.splitlines() if ln.strip() and ln.strip() != "---"]
        desc_idx = next(i for i, ln in enumerate(lines) if ln.startswith("description:"))
        topics_idx = next(i for i, ln in enumerate(lines) if ln.startswith("topics:"))
        self.assertEqual(topics_idx, desc_idx + 1)

    def test_validate_okf_v02_rejects_non_boolean_verified(self):
        base = {
            "okf_version": "0.2",
            "spec_version": "0.2",
            "concept_id": "sample_doc",
            "status": "stable",
            "stale_after": "2027-12-24",
            "sources": [
                {
                    "id": "src-1",
                    "title": "Source",
                    "author": "Author",
                    "url": "https://example.org/spec",
                }
            ],
            "generated": {"by": "Test", "timestamp": "2026-12-24T00:00:00Z"},
        }
        okf.validate_okf_v02_metadata({**base, "verified": True}, "ok.md")
        okf.validate_okf_v02_metadata({**base, "verified": False}, "ok.md")
        for bad in ("verified", [{"by": "human"}], {"by": "human"}):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    okf.validate_okf_v02_metadata({**base, "verified": bad}, "bad.md")

    def test_canonical_docs_use_boolean_verified(self):
        for doc in self.CANONICAL_DOCS:
            with self.subTest(doc=str(doc.relative_to(REPO_ROOT))):
                text = doc.read_text(encoding="utf-8")
                m = re.match(r"^---\n(.*?)\n---", text, re.S)
                self.assertIsNotNone(m, f"Missing frontmatter in {doc}")
                meta = yaml.load(m.group(1), Loader=okf.CustomLoader)
                self.assertIsInstance(meta.get("verified"), bool)


if __name__ == "__main__":
    unittest.main()
