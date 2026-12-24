---
okf_version: 0.2
type: how-to
title: "WSL2 Podman Quadlet, Attested Computations & Field Invariants"
timestamp: "2026-12-24T11:10:00Z"
description: "Field-proven DSOM v11 patterns promoted from production downstream deployments: runnable OKF v0.2 Attested Computations, stdlib validator, WSL2 rootless Podman Quadlet invariants, and Antigravity/Council/WeasyPrint fixes."
topics: ["wsl2", "podman", "quadlet", "okf-v02", "guardrails", "field-invariants"]
resource: "/docs/how-to/WSL2-PODMAN-QUADLET-AND-FIELD-INVARIANTS.md"
sources:
  - id: dsom-upstream-advisory-20261224
    title: "DSOM Upstream Technical Audit, Corrections & Field Promotion Advisory (2026-12-24)"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/references/DSOM-Upstream-Audit-and-Remediation-Advisory-20261224.pdf"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/references/DSOM-Upstream-Audit-and-Remediation-Advisory-20261224.pdf"
    type: audit_advisory
spec_version: "0.2"
concept_id: wsl2_podman_quadlet_field_invariants
status: stable
stale_after: "2027-12-24"
generated: {by: "Google Antigravity", timestamp: "2026-12-24T11:10:00Z"}
verified: true
---
# WSL2 Podman Quadlet, Attested Computations & Field Invariants

This guide promotes four battle-tested engineering patterns from production DSOM downstream deployments into the upstream baseline.

## 1. Runnable OKF v0.2 Attested Computations (E-01)

Pair every deterministic SQL or telemetry query with an OKF v0.2 Markdown contract and a zero-LLM Python attester run inside `pytest`. See the runnable reference implementation in [`docs/reference/attested-computation-budget-cap-example.md`](../reference/attested-computation-budget-cap-example.md):

1. Store the canonical SQL query in `docs/reference/attested-computation-budget-cap-example.md`.
2. Hash the SQL block in [`tools/analytics/attest_budget_reference.py`](../../tools/analytics/attest_budget_reference.py) and assert exact parity against [`tools/analytics/budget_executor_reference.py`](../../tools/analytics/budget_executor_reference.py).
3. Validate JSON receipt fields mechanically inside `pytest` (`tests/test_attested_budget_reference.py`) without LLM involvement.

## 2. Stdlib Downstream Validator & Active FastMCP Guardian (E-02)

Use [`tools/verify_dsom_okf.py`](../../tools/verify_dsom_okf.py) in downstream `.git/hooks/pre-commit` hooks with zero third-party packages:

```bash
uv run python tools/verify_dsom_okf.py --strict-v02
```

It enforces BOM-free OKF v0.2 frontmatter (`topics:` after `description:`), relative Markdown link resolution (rejecting Windows `file:///[a-zA-Z]:/` URIs), the Rule 19 `4,000`-token skill budget, the `24,000`-byte Antigravity rule cap, and Credential Guardian secret scanning. Pair it with [`tools/mcp/credential_guardian.py`](../../tools/mcp/credential_guardian.py) wired into [`tools/mcp/server.py`](../../tools/mcp/server.py) for Active-State FastMCP payload protection.

## 3. WSL2 + Rootless Podman Quadlet Invariants (E-03)

- **Quote-free `HealthCmd=`:** Invoke `python -m app.healthcheck` instead of inline `python -c "..."` to avoid Podman Quadlet quote-stripping errors.
- **Read-only `nginx:alpine`:** Override `/docker-entrypoint.sh` with `Entrypoint=/usr/sbin/nginx`, `Exec=-c /etc/nginx/nginx.conf`, `daemon off;`, `Tmpfs=/tmp` + `/var/cache/nginx`, and `Secret=<htpasswd>,type=mount,uid=101,mode=0400`.
- **Eliminate 90-second WSL2 cold starts:** On WSL2 (`grep -qi microsoft /proc/version`), run `systemctl --user mask podman-user-wait-network-online.service` to cut pod restart times from 90+ s to ~3 s.
- **Dual-secret DB & pre-baked `uv` OCI images:** Separate owner (`*_pg_password`) from least-privilege runtime roles (`*_app_password`, `NOSUPERUSER`, no DDL), and bake `/opt/venv` via `uv sync --locked --no-dev` in `Containerfile`.
- **Systemd user backup timers:** Place backup `.service` / `.timer` units (`Persistent=true`, `flock`, atomic `.tmp -> mv`, `gzip -t`, `chmod 600`, `sha256sum`) in `~/.config/systemd/user/`, separate from Quadlets in `~/.config/containers/systemd/`.

## 4. Antigravity, Council, Publishing & Tailscale Field Fixes (E-04)

- **Antigravity MCP config path:** Edit `~/.gemini/config/mcp_config.json` (`chmod 600`, pre-edit backup) with absolute `uv` paths and `ToolAnnotations(readOnlyHint=True)`.
- **Council persona glob contract:** Name custom personas `council/agents/council-<name>.md` and check with `install.sh --gemini-only --dry-run`.
- **WeasyPrint SVG fonts:** Declare explicit root `width`/`height` alongside `viewBox` and explicit `<text font-family="..." font-size="..." font-weight="...">` attributes instead of CSS `font:` shorthand.
- **GitHub `GH007` & secret hygiene:** Set repo-local `user.email` to `72349+linuxmalaysia@users.noreply.github.com` before pushing; store generated operator passwords in `chmod 600` files outside Git.
- **WSL2 Windows `.exe` interop:** Invoke `tailscale.exe`, `curl.exe`, and `clip.exe` directly with `timeout` and `</dev/null`; check Windows-hosted Tailscale Serve URLs via `/mnt/c/Windows/System32/curl.exe`.

## SOURCES

- [DSOM-Upstream-Audit-and-Remediation-Advisory-20261224.pdf](../../references/DSOM-Upstream-Audit-and-Remediation-Advisory-20261224.pdf) — empirical audit and field promotion advisory.
- [verify_dsom_okf.py](../../tools/verify_dsom_okf.py) — zero-dependency stdlib downstream validator.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-24*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
