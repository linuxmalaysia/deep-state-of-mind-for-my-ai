---
okf_version: 0.2
type: rule
title: "PR Verification, Heading Integrity & Omni-Doc Sync Gate"
timestamp: "2026-12-24T12:25:00Z"
description: "Mandatory full-suite test, OKF v0.2 --check, heading uniqueness, and Rule 14 omni-doc sync checks before pushing or merging any PR branch."
topics: ["dsom", "pr", "verification", "okf-v02", "guardrail"]
resource: "/.agents/rules/pr-verification-and-omni-sync-gate.md"
sources:
  - id: dsom-upstream-advisory-20261224
    title: "DSOM Upstream Technical Audit, Corrections & Field Promotion Advisory (2026-12-24)"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/references/DSOM-Upstream-Audit-and-Remediation-Advisory-20261224.pdf"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/references/DSOM-Upstream-Audit-and-Remediation-Advisory-20261224.pdf"
    type: audit_advisory
spec_version: "0.2"
concept_id: pr_verification_and_omni_sync_gate
status: stable
stale_after: "2027-12-24"
generated: {by: "Google Antigravity", timestamp: "2026-12-24T12:25:00Z"}
verified: true
---
# PR Verification, Heading Integrity & Omni-Doc Sync Gate

Run every gate below before claiming a PR branch or `main` merge is complete:

1. **Checklist parity:** Re-check every target file, flag, and runnable deliverable against the source issue or advisory line by line. Never substitute prose bullets for requested runnable code.
2. **Heading collision check:** After renumbering any Markdown section heading (for example `### 4.3` -> `### 4.4`), inspect all sibling headings in that section and renumber subsequent headings so zero duplicates are introduced.
3. **Mirrored doc parity:** When editing `docs/OKF-ADOPTION-GUIDE.md`, apply the exact same body edit to `references/OKF-ADOPTION-GUIDE.md`.
4. **Rule 14 omni-doc sync:** Register every new Diátaxis or governance doc in `SUMMARY.md`, `docs/SUMMARY.md`, `mkdocs.yml`, `START-HERE.md`, its quadrant `index.md`, and `llms.txt`.
5. **Rule 13 footer date:** Refresh the `YYYY-MM-DD` signature date on every edited Markdown file.
6. **Mandatory verification commands (zero regressions vs `main` baseline):**
   - `uv run python tools/check_docs_links.py`
   - `for d in docs/tutorials docs/how-to docs/reference docs/explanation; do uv run --with pyyaml python tools/apply_okf_frontmatter.py --check --require-okf-v02 "$d"; done`
   - `sh tools/validate-okf.sh`
   - `uv run --with pytest --with pyyaml --with tiktoken --with fastmcp --with pydantic python -m pytest -q --tb=no -p no:cacheprovider tests/`

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-24*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
