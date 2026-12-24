"""Tests for PR 2: OKF v0.2 schema parity (canonical boolean verified, topics after description, and --check mode)."""

import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
import apply_okf_frontmatter as okf  # noqa: E402

SKIP_DIRS = {"node_modules", ".git", "site", ".venv", "__pycache__"}


class OkfV02SchemaParityTests(unittest.TestCase):
    """Verify canonical verified: bool, topics-after-description, and --check CLI gate."""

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

    def test_repo_okf_v02_files_have_boolean_verified_and_topics_after_description(self):
        non_bool = []
        wrong_order = []
        for md in sorted(REPO_ROOT.rglob("*.md")):
            if any(p in SKIP_DIRS for p in md.parts) or md.is_symlink():
                continue
            text = md.read_text(encoding="utf-8-sig")
            m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
            if not m:
                continue
            fm = m.group(1)
            meta = yaml.load(fm, Loader=okf.CustomLoader)
            if not isinstance(meta, dict) or str(meta.get("okf_version")) != "0.2":
                continue
            rel = md.relative_to(REPO_ROOT).as_posix()
            if "verified" in meta and not isinstance(meta["verified"], bool):
                non_bool.append(f"{rel}: {type(meta['verified']).__name__}")
            keys = [
                re.match(r"^([A-Za-z0-9_-]+)\s*:", ln).group(1)
                for ln in fm.splitlines()
                if re.match(r"^([A-Za-z0-9_-]+)\s*:", ln)
            ]
            if "description" in keys and "topics" in keys:
                if keys.index("topics") != keys.index("description") + 1:
                    wrong_order.append(rel)
        self.assertEqual(non_bool, [], f"Non-boolean verified fields: {non_bool}")
        self.assertEqual(wrong_order, [], f"topics not immediately after description: {wrong_order}")

    def test_cli_check_flag_detects_drift_without_mutating(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            doc = root / "sample.md"
            original = "# No frontmatter\n"
            doc.write_text(original, encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(REPO_ROOT / "tools" / "apply_okf_frontmatter.py"), "--check", str(root)],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertEqual(doc.read_text(encoding="utf-8"), original)


if __name__ == "__main__":
    unittest.main()
