#!/usr/bin/env python3
"""Active-State DSOM Native Credential Guardian for FastMCP Tool Payloads (Stdlib Only)."""

from __future__ import annotations

import re
from typing import Any

CREDENTIAL_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub classic PAT"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "GitHub fine-grained PAT"),
    (re.compile(r"glpat-[A-Za-z0-9_-]{15,}"), "GitLab PAT"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API bearer key"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key ID"),
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "PEM private key"),
)


def guard_mcp_payload(payload: dict[str, Any] | None) -> str | None:
    """Block raw secrets/keys in Active-State FastMCP payloads before dispatch.

    Returns a descriptive block message on the first matched credential, or None when clean.
    """
    if not payload:
        return None
    for key, val in payload.items():
        if not isinstance(val, str):
            continue
        for pattern, label in CREDENTIAL_PATTERNS:
            if pattern.search(val):
                return f"Blocked potential {label} in field '{key}' (DSOM Credential Guardian)."
    return None
