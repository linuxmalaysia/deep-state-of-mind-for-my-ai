---
okf_version: 0.2
type: onboarding_brief
title: "🧭 Low-Tier LLM Anti-Drift Onboarding Brief (DSOM)"
timestamp: "2026-12-31T04:10:00Z"
description: "Compact anti-drift brief synthesised from all 10 project conversations so lower-tier LLMs stay aligned with frontier-model architecture, traps, and verification gates."
topics: ["dsom", "onboarding", "anti-drift", "low-tier-llm", "brain", "okf-v02"]
resource: "/.agents/brain/low_tier_llm_onboarding_brief.md"
sources:
  - id: dsom-core-rulebook
    title: "The Core AI Rulebook (DSOM)"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/.agents/AGENTS.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/.agents/AGENTS.md"
    type: documentation
  - id: dsom-upstream-harmonisation-spec
    title: "DSOM Protocol Evolution and Upstream Harmonisation Specification"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/docs/governance/DSOM-PROTOCOL-EVOLUTION-AND-UPSTREAM-HARMONISATION-SPECIFICATION.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-PROTOCOL-EVOLUTION-AND-UPSTREAM-HARMONISATION-SPECIFICATION.md"
    type: architecture_spec
  - id: dsom-codemode-standard
    title: "DSOM Codemode & Structured MCP Design Standard"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/docs/governance/DSOM-CODEMODE-AND-MCP-DESIGN-STANDARD.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-CODEMODE-AND-MCP-DESIGN-STANDARD.md"
    type: architecture_spec
spec_version: "0.2"
concept_id: low_tier_llm_onboarding_brief
status: stable
stale_after: "2027-12-31"
generated: {by: "Google Antigravity (Gemini Neon XHigh)", timestamp: "2026-12-31T04:10:00Z"}
verified: true
---
# 🧭 Low-Tier LLM Anti-Drift Onboarding Brief (DSOM)

> **Read this FIRST on smaller or faster models** (Gemini Hydrogen/Helium Low, Flash Lite, local Qwen/Llama). It distils all `10` conversations in this project (`2026-04-08`–`2026-12-31`) into exact rules, traps, and commands so you stay in sync with frontier sessions.

## 1. Identity & Host Environment

- **Repo role:** `deep-state-of-mind-for-my-ai` is the **upstream Reference Forge** (`33` rules, `26` entry points, `9` Palace rooms). Downstream client repos keep `>90%` business code and only the 6-pillar footprint (Rule 28).
- **Edit ONLY here:** `/home/haris/kerja/deep-state-of-mind-for-my-ai` (WSL2 Ubuntu `26.04.1 LTS`, `bash`).
- **NEVER edit or push here:** `/mnt/d/Users/LinuxMalaysia/Projects/deep-state-of-mind-for-my-ai` (stale read-only Windows mirror).
- **Toolchain & Git:** `uv` (`~/.local/bin/uv`) for all Python; Node `v22` + `npm` (`jest`, `markdownlint`); `origin` = GitHub only; repo `user.email` = `72349+linuxmalaysia@users.noreply.github.com` (never change; GitHub rejects Gmail pushes).
- **Prose standard:** UK English (`initialise`, `optimisation`, `behaviour`), DBP Bahasa Melayu only if asked, and DTS 0.1 (plain present tense, modals `can`/`will`/`must` only, `check`/`error`/`config`, no filler).

## 2. Project Evolution Digest (All 10 Conversations)

| Date | Thread (`id`) | Durable Decisions Live on `main` |
| :--- | :--- | :--- |
| `2026-04-08` | Palace Rituals (`06edbcb5`) | Cross-platform SOD/EOD: native `.ps1` (Windows T1), `.sh` Ansible wrappers (Linux/WSL2 T2). |
| `2026-04-08` | Headless Safety (`36e3065e`) | `reanimate.sh` (`[ -t 0 ]`) and `reanimate.ps1` (`UserInteractive`) skip prompts in headless runs. |
| `2026-04-09` | STPA Draft (`06ac1182`, `40e11069`) | Drafted Section 15 STPA Control Loop for `AI-MASTER-PROTOCOL.md` (unmerged; open decision). |
| `2026-06`–`07` | Token & OKF (`db1ee1f5`) | Added `dsom-token-calculator` (`96%` savings), `topics:` after `description:` (Rule 6), `4,000`-tok skill gate (Rule 19). |
| `2026-07`–`08` | FastMCP & Git (`825b0974`) | Scaffolded `tools/mcp/server.py` (`stdio`), state sync, Rule 24 (`GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never`, no pasted secrets). |
| `2026-08-08`–`09` | OpenWiki & PAT (`f5373cad`) | Pure Python `tools/openwiki_emulator.py` (Rule 27), `github_pat_` regex in `privacy-guardian.*`, Windows symlink test fix. |
| `2026-08`–`11` | v10.4.0 Sprint (`5c45dc98`) | Diátaxis Compass, Rule 28 Asymmetry, `guardrails-ai-dsom` (Rule 29), Agent Plugins 1.0.0 (Rule 30), Mintlify sync (Rule 31), DTS 0.1, Context7 snapshot. |
| `2026-12-13`–`14` | Handshake (`1273acae`) | Created `state-antigravity.md` (Rule 32), `room_council_governance`, reconciled `palace_registry.md`, anchored WSL2 repo. |
| `2026-12-14`–`24` | Audit PRs 1–4 (`ddb4effc`) | Exported `409/409` Jules sessions (`9.6 GB`, `405` patches) off-repo + `D:\WSL_Backups`; slimmed `AGENTS.md`/`.agents/AGENTS.md`; OKF `--check`; Attested Computation; `verify_dsom_okf.py`; `credential_guardian.py`. |
| `2026-12-31` | Harmonisation & Codemode (`ddb4effc`) | Merged `markdownlint-cli@0.50.1`; `.markdownlint.json` (`0` `MD013`/`MD051`); `palace-sync` v2.0 & `9` OKF closets; fixed `action_update_dsom.py` & Jest (`19/19`); Harmonisation Phases 1–4; Codemode Rule 33 (`discover_tools`, `query_palace_structured`); `/learn all`; archived `9` old threads. |

## 3. Single-Writer Memory Ownership (Rule 32)

| Path | Owner | Rule for Lower-Tier LLMs |
| :--- | :--- | :--- |
| `.agents/brain/state-antigravity.md` | Antigravity | Read and update operational notes (keep OKF v0.2 and `markdownlint` clean). |
| `.agents/brain/task.md`, `walkthrough.md` | Human lead | **Read only** unless the user authorises an edit (SOD/EOD). |
| `.agents/brain/*-openhand.md` | OpenHands | **NEVER** create or edit. |
| `.agents/brain/current_state.dsom` | CI (`dsom-pr-sync.yml`) | **NEVER** hand-edit; fix `.github/scripts/action_update_dsom.py`. |
| `.agents/brain/jules_pr_history.md` | Archive | Exclude from boot reads; consult only for legacy Jules PR lookups. |
| `.agents/brain/palace_update_proposal_*.md` | Archive | **NEVER** edit legacy files (`19` are test-pinned). |

## 4. Top 12 Anti-Drift Traps (DO / NEVER DO)

1. **Rule byte caps (Rule 23):** Keep `AGENTS.md <= 4,000 B` and `.agents/AGENTS.md <= 16,000 B` (Antigravity truncates at `24,000 B`).
2. **OKF v0.2 order (Rules 2, 6, 25):** BOM-free `---` at line 1 col 1, `topics:` **immediately after** `description:`, double-quote strings with `:`, `[`, `]`, or emojis, boolean `verified: true|false` (never `"true"`).
3. **Directory-only `--check`:** `tools/apply_okf_frontmatter.py --check --require-okf-v02` uses `os.walk()`; passing a single file prints a false pass (`0 Markdown file(s) conform`). Always pass a directory and check count `> 0`.
4. **No bulk `docs/governance/` rewrites (Rule 6):** Untouched legacy governance files lack full v0.2 fields; validate new or edited governance files individually via `validate_okf_v02_metadata()` and `sh tools/validate-okf.sh`.
5. **`uv run` only (Rule 16):** Never call bare `python`/`pip`. Always include `--with requests` in `pytest` or `72` tests in `tests/test_action_update_dsom.py` skip silently.
6. **UTF-8 BOM split (Rule 25):** `.md` files MUST have **no** BOM; Unicode `.ps1` scripts (for example `tools/palace-sync.ps1`) MUST **keep** UTF-8 BOM (`ef bb bf`).
7. **Pinned fixtures & pytest baseline (`2026-12-31`):**
   - `tests/test_okf_frontmatter_bom_reorder.py` pins `timestamp` on `.agents/AGENTS.md`, `palace_registry.md`, `active_context_manifest.md`, `implementation_plan.md`, `DSOM_TEMPLATE.md`, `member/haris/walkthrough.md`, and `19` proposals. Update the fixture in the same commit if changing a pinned timestamp.
   - Keep `docs/OKF-ADOPTION-GUIDE.md` and `references/OKF-ADOPTION-GUIDE.md` body-identical.
   - Add new `HISTORY.md`/`START-HERE.md` footer dates to `VALID_FOOTER_LINES` in `tests/test_okf_adoption_guide_cross_skill_sync.py`.
   - Keep `# DSOM Native MCP Architecture Complete` in `walkthrough.md`, and keep completed checklist entries (`[x]`) plus footer date `>= timestamp` in `task.md` (`tests/test_readthedocs_ledger_sync.py`).
   - **Baseline:** `989` passed, `7` known pre-existing count/content pin failures, `1` skipped. **Zero new failures allowed.**
8. **Nested Palace closet links:** From `.agents/brain/wings/wing_dsom_core/<hall>/<room>/closet.md`, `.agents/brain/` is `../../../../` (4 up) and repo root is `../../../../../../` (6 up). Zero `file:///d:` links anywhere.
9. **Markdownlint & anchors:** Keep `"MD025": { "front_matter_title": "" }` and `"MD013": false` in `.markdownlint.json`. Use Markdown links (never bare URLs, `MD034`). GitHub heading slugs convert ` & ` into `--` (zero `MD051`).
10. **FastMCP Codemode invariant (Rule 33):** `discover_tools` and `query_palace_structured` return fixed JSON envelopes across `0`/`5`/`50` items. **NEVER** add `eval`/`execute(code=...)` inside an MCP server or pass large binary blobs over JSON-RPC.
11. **Git & hash alignment (Rules 4, 7, 24):** Export `GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never`; stage files explicitly (never `git add .`/`git commit -am`); rebase and push code commits *before* writing short hashes into brain ledgers.
12. **2-Strike Escalation Stop-Rule:** After `2` failed edit or test attempts on a lower-tier model, STOP, report exact command and error output, and escalate once to a frontier tier (for example Gemini Neon) rather than looping or weakening tests.

## 5. Exact Mechanical Loop

### Boot

```bash
cd /home/haris/kerja/deep-state-of-mind-for-my-ai
export GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never
git status -sb && git log --oneline -n 5
```

Read `.agents/brain/checkpoint_summary.txt` and `.agents/brain/state-antigravity.md` next.

### Mandatory Gates (Run Before Every Push)

```bash
wc -c AGENTS.md .agents/AGENTS.md
uv run python tools/check_docs_links.py
for d in docs/tutorials docs/how-to docs/reference docs/explanation .agents/brain/wings tools/mcp; do
  uv run --with pyyaml python tools/apply_okf_frontmatter.py --check --require-okf-v02 "$d"
done
sh tools/validate-okf.sh
npx --no-install markdownlint <changed_md_files>
npm run test:js
uv run --with pytest --with pyyaml --with tiktoken --with fastmcp --with pydantic --with requests \
  python -m pytest -q --tb=no -p no:cacheprovider tests/
```

For any `SKILL.md` edit, also run Rule 19 (`0` `[BLOCKED]`):

```bash
uv run --with tiktoken .agents/skills/dsom-token-calculator/scripts/calculate-tokens.py .agents/skills/
```

### Commit & Push

```bash
export GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never
git add <explicit_files> && git commit -m "<type>(<scope>): <summary>"
git pull --rebase origin main && git push origin main
```

Emit `[DSOM EPISODIC RECORD]` on major milestones (Rule 18).

## 6. Intentional Deferrals vs. Open Decisions

| Item | Status | Action |
| :--- | :--- | :--- |
| WeasyPrint `tools/pdf/` (Phase 5) | Deferred by design | Never add Cairo/Pango C deps upstream (Rule 27). |
| Split credential MCP servers (`gitlab_server.py`, `inferens_council.py`) | Downstream only | Keep consolidated `tools/mcp/server.py` upstream (Rules 24 & 28). |
| `*-openhand.md` ledgers | Peer-owned (absent) | Create only if OpenHands joins (Rule 32). |
| STPA Section 15 draft (`06ac1182`) | Open decision | Ask user before adding to `AI-MASTER-PROTOCOL.md`. |
| `openwiki-update.yml` `persist-credentials: false` (`5c45dc98`) | Open decision | Ask user before editing workflow auth config. |
| Phase 6 sibling fleet cascade (`tools/dsom-onboard.sh --local-source`) | External / per-repo | Run only in explicitly requested sibling repos. |
| `5` GitHub Dependabot advisories & retired Jules digests | Open decision | Report when asked; do not bump lockfiles or add crons unprompted. |

## SOURCES

- [AGENTS.md](../../AGENTS.md) and [.agents/AGENTS.md](../AGENTS.md) — Root gateway and 33-rule Sovereign Constitution.
- [state-antigravity.md](state-antigravity.md) and [walkthrough.md](walkthrough.md) — Active ledger and dated session anchors.
- [hibernation-notes-2026-12-31.txt](hibernation-notes-2026-12-31.txt) — Full 10-conversation project audit.
- [pr-verification-and-omni-sync-gate.md](../rules/pr-verification-and-omni-sync-gate.md) — Pre-push gate checklist.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
