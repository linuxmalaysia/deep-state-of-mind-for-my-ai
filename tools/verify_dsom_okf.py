#!/usr/bin/env python3
"""DSOM OKF v0.2, Credential Guardian, Relative Link & Skill Token-Budget Validator (Stdlib Only)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

MAX_RULE_BYTES = 24000
MAX_SKILL_TOKENS = 4000
EXCLUDED_PREFIXES = (
    "council/",
    ".agents/skills/council/agents/",
    ".agents/skills/council/references/",
    ".venv/",
    ".pytest_cache/",
    ".git/",
    "node_modules/",
    "site/",
)
REQUIRED_OKF_KEYS = ("okf_version", "type", "title", "timestamp", "description", "topics")

SECRET_PATTERNS = [
    (
        re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{20,}['\"]"),
        "Potential hardcoded secret",
    ),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key block"),
    (
        re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|glpat-[A-Za-z0-9_-]{15,})"),
        "API/Git bearer token",
    ),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key ID"),
]

_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_WIN_FILE_URI_RE = re.compile(r"^file:///[a-zA-Z]:/")


def is_excluded(rel: str) -> bool:
    return any(rel.startswith(prefix) for prefix in EXCLUDED_PREFIXES)


def _extract_top_level_keys(fm_text: str) -> list[str]:
    keys: list[str] = []
    for line in fm_text.splitlines():
        if not line or line[0].isspace() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^([A-Za-z0-9_-]+)\s*:", line)
        if match:
            keys.append(match.group(1))
    return keys


def _strip_fenced_code(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def check_okf_markdown(root: Path, strict_v02: bool = False) -> list[str]:
    """Validate BOM-free, CRLF-safe OKF v0.2 frontmatter and key ordering."""
    errors: list[str] = []
    for md in sorted(root.rglob("*.md")):
        rel = md.relative_to(root).as_posix()
        if is_excluded(rel):
            continue
        raw = md.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{rel}: UTF-8 BOM detected")
            continue
        text = raw.decode("utf-8").replace("\r\n", "\n")
        if not text.startswith("---\n"):
            errors.append(f"{rel}: missing OKF YAML frontmatter on line 1 col 1")
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append(f"{rel}: unterminated YAML frontmatter")
            continue
        fm = text[4:end]
        keys = _extract_top_level_keys(fm)
        for key in REQUIRED_OKF_KEYS:
            if key not in keys:
                errors.append(f"{rel}: missing required OKF key '{key}:'")
        if "description" in keys and "topics" in keys:
            if keys.index("topics") != keys.index("description") + 1:
                errors.append(f"{rel}: 'topics:' must immediately follow 'description:' (DSOM OKF v0.2 rule)")
        if strict_v02:
            for trust_key in ("status", "verified"):
                if trust_key not in keys:
                    errors.append(f"{rel}: missing OKF v0.2 trust signal '{trust_key}:'")
    return errors


def check_markdown_links(root: Path) -> list[str]:
    """Verify every local relative Markdown link resolves on disk."""
    errors: list[str] = []
    for md in sorted(root.rglob("*.md")):
        rel = md.relative_to(root).as_posix()
        if is_excluded(rel):
            continue
        body = _strip_fenced_code(md.read_text(encoding="utf-8"))
        for match in _LINK_RE.finditer(body):
            target = match.group(1).strip().split()[0]
            if _WIN_FILE_URI_RE.match(target):
                errors.append(f"{rel}: hardcoded Windows file URI '{target}'")
                continue
            if not target or target.startswith(("#", "http://", "https://", "mailto:", "file://", "conversation://")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"{rel}: broken relative link '{target}'")
    return errors


def check_skill_token_budget(root: Path, max_tokens: int = MAX_SKILL_TOKENS) -> list[str]:
    """Enforce DSOM Rule 19: keep workspace SKILL.md files below 4,000 estimated tokens."""
    errors: list[str] = []
    skills_dir = root / ".agents" / "skills"
    if not skills_dir.exists():
        return errors
    for skill_md in sorted(skills_dir.rglob("SKILL.md")):
        rel = skill_md.relative_to(root).as_posix()
        text = skill_md.read_text(encoding="utf-8")
        est_tokens = int(len(text) / 3.5)
        if est_tokens > max_tokens:
            errors.append(f"{rel}: [BLOCKED] estimated {est_tokens} tokens exceeds {max_tokens}-token gate")
    return errors


def check_rule_byte_caps(root: Path, max_bytes: int = MAX_RULE_BYTES) -> list[str]:
    """Ensure rule files stay strictly below the 24,000-byte per-file truncation cap."""
    errors: list[str] = []
    for rel in ("AGENTS.md", ".agents/AGENTS.md"):
        target = root / rel
        if target.exists():
            size = target.stat().st_size
            if size > max_bytes:
                errors.append(f"{rel}: {size:,} bytes exceeds {max_bytes:,}-byte Antigravity rule cap")
    return errors


def check_secrets(root: Path) -> list[str]:
    """Scan workspace text files for common hardcoded secrets and private keys."""
    errors: list[str] = []
    skip_dirs = {".git", ".venv", "__pycache__", ".pytest_cache", "node_modules", "site"}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in skip_dirs for part in path.parts):
            continue
        rel = path.relative_to(root).as_posix()
        if rel in {".env.example", "tools/verify_dsom_okf.py"} or rel.startswith("tests/"):
            continue
        if path.suffix in {".png", ".jpg", ".jpeg", ".pdf", ".ico", ".lock"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern, label in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"{rel}: {label}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate DSOM OKF v0.2, links, skill token budget, rule caps, and zero secrets."
    )
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root to scan.")
    parser.add_argument("--strict-v02", action="store_true", help="Require OKF v0.2 trust signals (status, verified).")
    args = parser.parse_args()

    errors = (
        check_okf_markdown(args.root, strict_v02=args.strict_v02)
        + check_markdown_links(args.root)
        + check_skill_token_budget(args.root)
        + check_rule_byte_caps(args.root)
        + check_secrets(args.root)
    )
    if errors:
        print("DSOM guardrail check FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("OK: All DSOM downstream checks pass (OKF v0.2, relative links, skill tokens, 24KB rule cap, zero secrets).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
