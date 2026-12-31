---
okf_version: 0.2
type: rule
title: "PR Verification, Heading Integrity & Omni-Doc Sync Gate"
timestamp: "2026-12-31T06:16:00Z"
description: "Mandatory full-suite test, OKF v0.2 --check, rule byte caps, markdownlint, hash alignment, and Rule 14 omni-doc sync checks before pushing or merging any PR branch."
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
stale_after: "2027-12-31"
generated: {by: "Google Antigravity", timestamp: "2026-12-31T06:16:00Z"}
verified: true
---
# PR Verification, Heading Integrity & Omni-Doc Sync Gate

Run every gate below before claiming a PR branch or `main` merge is complete:

1. **Checklist parity:** Re-check every target file, flag, and runnable deliverable against the source issue or advisory line by line. Never substitute prose bullets for requested runnable code.
2. **Heading collision check:** After renumbering any Markdown section heading (for example `### 4.3` -> `### 4.4`), inspect all sibling headings in that section and renumber subsequent headings so zero duplicates are introduced.
3. **Mirrored doc parity:** When editing `docs/OKF-ADOPTION-GUIDE.md`, apply the exact same body edit to `references/OKF-ADOPTION-GUIDE.md`.
4. **Rule 14 omni-doc sync:** Register every new Diátaxis or governance doc in `SUMMARY.md`, `docs/SUMMARY.md`, `mkdocs.yml`, `START-HERE.md`, its quadrant `index.md`, and `llms.txt`.
5. **Rule 13 footer date:** Refresh the `YYYY-MM-DD` signature date on every edited Markdown file.
6. **Rule 23 byte caps & `< 4,000`-token gates:** Check `wc -c AGENTS.md .agents/AGENTS.md` (`AGENTS.md <= 4,000 B`, `.agents/AGENTS.md <= 16,000 B`), keep `.agents/brain/low_tier_llm_onboarding_brief.md` strictly `< 4,000` `cl100k_base` tokens, and keep every `.agents/skills/*/SKILL.md` `< 4,000` tokens (Rule 19).
7. **Directory-only `--check` invariant:** Always pass a directory (never a single file) to `tools/apply_okf_frontmatter.py --check --require-okf-v02` and confirm the reported file count is `> 0`. Passing a single file walks zero entries and prints a false pass (`0 Markdown file(s) conform`).
8. **Nested Palace closet link depth:** Links inside `.agents/brain/wings/wing_dsom_core/<hall>/<room>/closet.md` require `../../../../` for `.agents/brain/` and `../../../../../../` for repo root. Check every relative link resolves on disk.
9. **Post-rebase hash alignment:** Rebase and push code commits before writing short commit hashes into `.agents/brain/` ledgers, or re-align any hash rewritten by `git pull --rebase`.
10. **Mandatory verification commands (zero regressions vs `main` baseline):**
    - `wc -c AGENTS.md .agents/AGENTS.md`
    - `uv run python tools/check_docs_links.py`
    - `for d in docs/tutorials docs/how-to docs/reference docs/explanation .agents/brain/wings tools/mcp; do uv run --with pyyaml python tools/apply_okf_frontmatter.py --check --require-okf-v02 "$d"; done`
    - `sh tools/validate-okf.sh`
    - `npx --no-install markdownlint <new_and_edited_md_files>` (zero errors, zero `MD051` repo-wide)
    - `npm run test:js` (`19/19`)
    - `uv run --with pytest --with pyyaml --with tiktoken --with fastmcp --with pydantic --with requests python -m pytest -q --tb=no -p no:cacheprovider tests/`
    - `for p in .agents/skills/ .agents/brain/low_tier_llm_onboarding_brief.md; do uv run --with tiktoken .agents/skills/dsom-token-calculator/scripts/calculate-tokens.py "$p"; done` (one path per call, since `calculate-tokens.py` reads `sys.argv[1]` only; `0` `[BLOCKED]`)

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
