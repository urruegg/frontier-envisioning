#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Load and consume the one canonical Frontier naming profile."""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

TOP_FIELDS = (
    "schema",
    "profile_id",
    "revision",
    "profile_language",
    "display_name_terms",
    "phases",
    "roles",
    "environments",
    "terminology",
)
DISPLAY_TERMS = (
    "domain",
    "subsystem",
    "tech_stack",
    "feature",
    "work_package",
    "requirements_package",
    "capability_baseline",
    "coding_agent",
    "checker",
)
DISPLAY_VALUES = (
    "Domain",
    "Subsystem",
    "Tech Stack",
    "Feature",
    "Work Package",
    "Requirements Package",
    "Capability Baseline",
    "Coding Agent",
    "Checker",
)
PHASES = (
    ("triage", "Triage"),
    ("specification", "Specification"),
    ("gate-spec", "Gate Spec"),
    ("planning", "Planning"),
    ("test-design", "Test Design"),
    ("implementation", "Implementation"),
    ("review", "Review"),
    ("integration", "Integration"),
    ("sit", "SIT"),
    ("acceptance", "Acceptance"),
    ("gate-go-live", "Gate Go-Live"),
    ("release", "Release"),
    ("operate-learn", "Operate & Learn"),
)
ROLE_KINDS = {"coding-agent", "checker", "persona", "human-decision"}
ROLES = (
    {"id": "coding-agent", "label": "Coding Agent", "kind": "coding-agent"},
    {"id": "checker", "label": "Checker", "kind": "checker"},
    {"id": "persona", "label": "Persona", "kind": "persona"},
    {"id": "human-decision", "label": "Human decision", "kind": "human-decision"},
)
ENVIRONMENTS = (
    {"name": "DEV", "postfix": "DEV", "production": False},
    {"name": "TEST", "postfix": "TEST", "production": False},
    {"name": "PROD", "postfix": "PROD", "production": True},
)
TERMINOLOGY = (
    {
        "preferred": "Software Factory",
        "avoid": ["Agent Factory", "factory floor", "production line", "assembly line"],
        "applies_to": "generated-text",
    },
)
APPLIES_TO = {"generated-text", "engineering-metadata", "display"}
TOKEN = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
GENERATED_TEXT_KEYS = frozenset({
    "description",
    "label",
    "message",
    "notes",
    "objective",
    "quote",
    "rationale",
    "summary",
    "text",
    "title",
})
EXEMPT_KEY_CLASSES = frozenset({
    "history",
    "licence",
    "licences",
    "license",
    "licenses",
    "provenance",
})
EXEMPT_LEAF_KEYS = frozenset({
    "element_id",
    "export_id",
    "id",
    "legacy_id",
    "path",
    "profile_id",
    "rp_id",
    "schema",
    "source",
    "source_id",
    "source_version",
    "uri",
    "url",
})


def _invalid(message: str) -> ValueError:
    return ValueError(f"naming profile invalid: {message}")


def _nonempty(value, label):
    if not isinstance(value, str) or not value.strip():
        raise _invalid(f"{label} must be a non-empty string")


def validate_profile(profile: dict) -> dict:
    if not isinstance(profile, dict):
        raise _invalid("root must be an object")
    if tuple(profile) != TOP_FIELDS:
        raise _invalid("top-level fields or order differ from the C0 contract")
    if profile["schema"] != "frontier-naming-profile/1.0":
        raise _invalid("schema")
    if not isinstance(profile["profile_id"], str) or not TOKEN.fullmatch(profile["profile_id"]):
        raise _invalid("profile_id")
    if type(profile["revision"]) is not int or profile["revision"] < 1:
        raise _invalid("revision")
    if profile["profile_language"] != "en":
        raise _invalid("profile_language")

    terms = profile["display_name_terms"]
    if not isinstance(terms, dict) or tuple(terms) != DISPLAY_TERMS:
        raise _invalid("display_name_terms fields or order")
    for key, value in terms.items():
        _nonempty(value, f"display_name_terms.{key}")
    if tuple(terms.values()) != DISPLAY_VALUES:
        raise _invalid("display_name_terms values")

    phases = profile["phases"]
    if not isinstance(phases, list) or len(phases) != len(PHASES):
        raise _invalid("phases must contain the thirteen C0 phases")
    for phase, (expected_id, expected_label) in zip(phases, PHASES):
        if not isinstance(phase, dict) or tuple(phase) != ("id", "label"):
            raise _invalid("phase field order")
        if phase != {"id": expected_id, "label": expected_label}:
            raise _invalid(f"phase {expected_id} value or order")

    roles = profile["roles"]
    if not isinstance(roles, list) or not roles:
        raise _invalid("roles")
    seen_roles = set()
    for role in roles:
        if not isinstance(role, dict) or tuple(role) != ("id", "label", "kind"):
            raise _invalid("role field order")
        if not isinstance(role["id"], str) or not TOKEN.fullmatch(role["id"]) or role["id"] in seen_roles:
            raise _invalid("role id")
        _nonempty(role["label"], f"role {role['id']} label")
        if role["kind"] not in ROLE_KINDS:
            raise _invalid(f"role {role['id']} kind")
        seen_roles.add(role["id"])
    if tuple(roles) != ROLES:
        raise _invalid("roles values or order")

    environments = profile["environments"]
    if not isinstance(environments, list) or not environments:
        raise _invalid("environments")
    seen_envs, production = set(), 0
    for environment in environments:
        if not isinstance(environment, dict) or tuple(environment) != ("name", "postfix", "production"):
            raise _invalid("environment field order")
        _nonempty(environment["name"], "environment name")
        _nonempty(environment["postfix"], "environment postfix")
        if environment["name"] in seen_envs or type(environment["production"]) is not bool:
            raise _invalid("environment uniqueness or production")
        seen_envs.add(environment["name"])
        production += environment["production"]
    if production != 1 or tuple(environments) != ENVIRONMENTS:
        raise _invalid("environments must be DEV, TEST and final production PROD")

    terminology = profile["terminology"]
    if not isinstance(terminology, list) or not terminology:
        raise _invalid("terminology")
    for entry in terminology:
        if not isinstance(entry, dict) or tuple(entry) != ("preferred", "avoid", "applies_to"):
            raise _invalid("terminology field order")
        _nonempty(entry["preferred"], "terminology preferred")
        if (not isinstance(entry["avoid"], list) or not entry["avoid"]
                or any(not isinstance(value, str) or not value.strip() for value in entry["avoid"])):
            raise _invalid("terminology avoid")
        if entry["applies_to"] not in APPLIES_TO:
            raise _invalid("terminology applies_to")
    if tuple(terminology) != TERMINOLOGY:
        raise _invalid("terminology values or order")
    return profile


def load_profile(path: Path | str) -> dict:
    target = Path(path)
    try:
        profile = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise _invalid(f"cannot read {target}: {exc}") from exc
    return validate_profile(profile)


def binding(profile: dict) -> dict:
    checked = validate_profile(profile)
    return {"profile_id": checked["profile_id"], "revision": checked["revision"]}


def identity_settings(profile: dict) -> dict:
    checked = validate_profile(profile)
    environments = []
    for environment in checked["environments"]:
        row = {
            "name": environment["name"],
            "postfix": "" if environment["production"] else environment["postfix"],
        }
        if environment["production"]:
            row["production"] = True
        environments.append(row)
    return {
        "naming_profile": binding(checked),
        "naming": {"displayNameTerms": copy.deepcopy(checked["display_name_terms"])},
        "environments": environments,
    }


def validate_identity_config(config: dict, profile: dict) -> dict:
    if not isinstance(config, dict):
        raise _invalid("identity config must be an object")
    checked = validate_profile(profile)
    expected = identity_settings(checked)
    if config.get("naming_profile") != expected["naming_profile"]:
        raise ValueError("naming profile binding conflict")
    if (config.get("naming") or {}).get("displayNameTerms") != expected["naming"]["displayNameTerms"]:
        raise ValueError("naming profile display terms conflict")
    actual_envs = [
        {"name": row.get("name"), "postfix": row.get("postfix", ""),
         **({"production": True} if row.get("production") else {})}
        for row in config.get("environments") or []
    ]
    if actual_envs != expected["environments"]:
        raise ValueError("naming profile environment conflict")
    return config


def _schema_path(path, key):
    if isinstance(key, str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
        return f"{path}.{key}"
    return f"{path}[{json.dumps(key, ensure_ascii=False)}]"


def _attributed(parent, key):
    return (
        key in {"quote", "text"}
        and isinstance(parent.get("attribution"), str)
        and bool(parent["attribution"].strip())
    )


def _contains_term(text, term):
    pattern = rf"(?<!\w){re.escape(term.casefold())}(?!\w)"
    return re.search(pattern, text.casefold()) is not None


def check_generated_text(
    document,
    profile: dict,
    mode="internal",
    customer=None,
) -> list[dict]:
    """Return safe paths for profile terms found in generated schema text.

    Machine identifiers, structural history/provenance/licence records and
    attributed quotations are not generated-text fields. Customer mode refuses
    findings with one static error; internal mode never echoes payload values.
    """
    if customer is not None:
        if type(customer) is not bool:
            raise ValueError("terminology check customer flag invalid")
        mode = "customer" if customer else "internal"
    if type(mode) is bool:
        mode = "customer" if mode else "internal"
    if mode not in {"internal", "customer"}:
        raise ValueError("terminology check mode invalid")
    checked = validate_profile(profile)
    entries = [
        entry for entry in checked["terminology"]
        if entry["applies_to"] == "generated-text"
    ]
    findings = []

    def walk(value, path="$", parent=None, exempt=False):
        if isinstance(value, dict):
            for key, child in value.items():
                child_path = _schema_path(path, key)
                walk(
                    child,
                    child_path,
                    value,
                    exempt or key in EXEMPT_KEY_CLASSES,
                )
        elif isinstance(value, list):
            for index, child in enumerate(value):
                walk(child, f"{path}[{index}]", parent, exempt)
        elif isinstance(value, str):
            key = path.rsplit(".", 1)[-1].split("[", 1)[0]
            if (
                exempt
                or key in EXEMPT_LEAF_KEYS
                or key.endswith("_id")
                or key not in GENERATED_TEXT_KEYS
                or _attributed(parent or {}, key)
            ):
                return
            for entry in entries:
                if any(_contains_term(value, term) for term in entry["avoid"]):
                    findings.append({
                        "path": path,
                        "preferred": entry["preferred"],
                        "applies_to": entry["applies_to"],
                    })

    walk(document)
    if findings and mode == "customer":
        raise ValueError("SF2_NAMING_INVALID")
    return findings


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True)
    args = parser.parse_args(argv)
    try:
        profile = load_profile(args.profile)
    except ValueError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 1
    print(json.dumps({
        "schema": profile["schema"],
        "profile_id": profile["profile_id"],
        "revision": profile["revision"],
        "phases": len(profile["phases"]),
        "environments": len(profile["environments"]),
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
