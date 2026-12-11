# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Deterministic Markdown projections of canonical Requirements Packages."""
from __future__ import annotations

from factory_common import need
from requirements_model import canonical_bytes


def markdown(package):
    """Project validated RP JSON as stable Markdown plus its canonical source."""
    payload = canonical_bytes(package).decode("utf-8")
    domain = package["domain"]["id"]
    profile = package["naming_profile"]
    signoff = package.get("business_signoff")
    status = "draft" if signoff is None else signoff["disposition"]
    return (
        f"# Requirements Package {package['rp_id']} revision {package['revision']}\n\n"
        f"- Domain: {domain}\n"
        f"- Handover scope: {package['handover_scope']}\n"
        f"- Naming profile: {profile['profile_id']} revision {profile['revision']}\n"
        f"- Status: {status}\n\n"
        "## Canonical package\n\n"
        "```json\n"
        f"{payload}"
        "```\n"
    )


def verify_projection(package, raw_markdown):
    """Reject bytes that differ from the one deterministic package projection."""
    need(
        isinstance(raw_markdown, bytes)
        and raw_markdown == markdown(package).encode("utf-8"),
        "SF2_PROJECTION_MISMATCH",
    )
