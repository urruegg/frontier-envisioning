# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Deterministic Markdown projections of canonical Requirements Packages."""
from __future__ import annotations

from factory_common import need
from requirements_model import canonical_bytes, readiness_gaps


_INLINE_ESCAPES = frozenset(r"\`*_{}[]<>()#+-.!|")


def md_meta(value):
    """Escape one scalar for deterministic CommonMark inline use."""
    text = str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return "".join("\\" + char if char in _INLINE_ESCAPES else char for char in text)


def markdown(package, profile=None):
    """Project validated RP JSON as stable Markdown plus its canonical source."""
    from factory_projection import check_generated_terminology

    check_generated_terminology(package, profile, customer=True)
    signoff = package.get("business_signoff")
    need(
        signoff is None
        or signoff["disposition"] != "approved"
        or not readiness_gaps(package),
        "SF2_READINESS_BLOCKED",
    )
    payload = canonical_bytes(package).decode("utf-8")
    domain = package["domain"]["id"]
    profile_binding = package["naming_profile"]
    status = "draft" if signoff is None else signoff["disposition"]
    return (
        f"# Requirements Package {md_meta(package['rp_id'])} "
        f"revision {md_meta(package['revision'])}\n\n"
        f"- Domain: {md_meta(domain)}\n"
        f"- Handover scope: {md_meta(package['handover_scope'])}\n"
        f"- Naming profile: {md_meta(profile_binding['profile_id'])} "
        f"revision {md_meta(profile_binding['revision'])}\n"
        f"- Status: {md_meta(status)}\n\n"
        "## Canonical package\n\n"
        "```json\n"
        f"{payload}"
        "```\n"
    )


def verify_projection(package, raw_markdown, profile=None):
    """Reject bytes that differ from the one deterministic package projection."""
    need(
        isinstance(raw_markdown, bytes)
        and raw_markdown == markdown(package, profile=profile).encode("utf-8"),
        "SF2_PROJECTION_MISMATCH",
    )
