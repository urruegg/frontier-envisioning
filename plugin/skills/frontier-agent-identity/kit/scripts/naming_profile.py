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
SAFE_PATH_KEYS = frozenset({
    "acceptance", "at", "attribution", "business_signoff", "classification",
    "coverage", "customer_scope", "date", "description", "disposition",
    "domain", "evidence", "export_id", "facts", "feature", "features",
    "handover_scope", "history", "id", "id_map", "label", "licence",
    "licences", "license", "licenses", "material_inventory", "message",
    "naming_profile", "notes", "objective", "path", "product", "profile_id",
    "provenance", "quote", "rationale", "revision", "role", "rp_id",
    "rp_revision", "schema", "scope", "source", "source_version", "sources",
    "speaker", "summary", "supersedes", "text", "title", "work_packages",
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


def canonical_profile() -> dict:
    """Load the one installed N1 profile used for customer output."""
    path = Path(__file__).resolve().parents[1] / "config" / "naming-profile.json"
    return load_profile(path)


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


def _safe_schema_path(tokens):
    result = "$"
    for token in tokens:
        if type(token) is int:
            result += f"[{token}]"
        elif token in SAFE_PATH_KEYS:
            result += f".{token}"
        else:
            result += "[object]"
    return result


def _contains_term(text, term):
    pattern = rf"(?<!\w){re.escape(term.casefold())}(?!\w)"
    return re.search(pattern, text.casefold()) is not None


def _exact_exemption(schema, tokens, parent):
    if schema == "frontier-naming-profile/1.0":
        if tokens in {
            ("schema",), ("profile_id",), ("revision",), ("profile_language",),
        }:
            return True
        if (
            len(tokens) == 2
            and tokens[0] == "display_name_terms"
            and tokens[1] in DISPLAY_TERMS
        ):
            return True
        if (
            len(tokens) == 3
            and tokens[0] in {"phases", "roles", "environments"}
            and type(tokens[1]) is int
        ):
            allowed = {
                "phases": {"id", "label"},
                "roles": {"id", "label", "kind"},
                "environments": {"name", "postfix", "production"},
            }
            return tokens[2] in allowed[tokens[0]]
        if (
            len(tokens) == 3
            and tokens[0] == "terminology"
            and type(tokens[1]) is int
            and tokens[2] in {"preferred", "applies_to"}
        ):
            return True
        return (
            len(tokens) == 4
            and tokens[0] == "terminology"
            and type(tokens[1]) is int
            and tokens[2] == "avoid"
            and type(tokens[3]) is int
        )
    if schema == "frontier-context/1.0":
        if (
            len(tokens) == 5
            and tokens[0] == "facts"
            and tokens[2] == "evidence"
            and tokens[4] == "quote"
        ):
            return (
                isinstance(parent.get("source"), str)
                and bool(parent["source"].strip())
                and isinstance(parent.get("speaker"), str)
                and bool(parent["speaker"].strip())
            )
        if len(tokens) == 3 and tokens[0] == "sources" and tokens[2] == "quote":
            return (
                isinstance(parent.get("id"), str)
                and bool(parent["id"].strip())
                and isinstance(parent.get("title"), str)
                and bool(parent["title"].strip())
            )
    if schema != "frontier-requirements-package/1.0":
        return False
    if tokens in {
        ("schema",),
        ("rp_id",),
        ("revision",),
        ("supersedes", "rp_id"),
        ("supersedes", "revision"),
        ("naming_profile", "profile_id"),
        ("naming_profile", "revision"),
    }:
        return True
    reference_fields = {"id", "source", "source_version", "rp_id", "rp_revision"}
    if len(tokens) == 2 and tokens[0] == "domain" and tokens[1] in reference_fields:
        return True
    if (
        len(tokens) == 3
        and tokens[0] in {"features", "acceptance", "work_packages"}
        and type(tokens[1]) is int
        and tokens[2] in reference_fields
    ):
        return True
    if (
        len(tokens) == 4
        and tokens[0] == "features"
        and type(tokens[1]) is int
        and tokens[2] == "domain"
        and tokens[3] in reference_fields
    ):
        return True
    if (
        len(tokens) == 4
        and tokens[0] == "acceptance"
        and type(tokens[1]) is int
        and tokens[2] == "feature"
        and tokens[3] in reference_fields
    ):
        return True
    if (
        len(tokens) == 4
        and tokens[0] == "work_packages"
        and type(tokens[1]) is int
        and tokens[2] == "subsystem"
        and tokens[3] in reference_fields
    ):
        return True
    if (
        len(tokens) == 6
        and tokens[0] == "work_packages"
        and type(tokens[1]) is int
        and tokens[2] == "coverage"
        and type(tokens[3]) is int
        and tokens[4] == "acceptance"
        and tokens[5] in reference_fields
    ):
        return True
    if (
        len(tokens) == 3
        and tokens[0] == "material_inventory"
        and type(tokens[1]) is int
        and tokens[2] in {"path", "role", "classification", "sha256", "bytes", "mode"}
    ):
        return True
    if (
        len(tokens) == 2
        and tokens[0] == "business_signoff"
        and tokens[1] in {
            "role", "date", "disposition", "evidence", "rp_id", "rp_revision",
            "scope", "material_inventory_sha256",
        }
    ):
        return True
    return False


def _generated_path(schema, tokens, key):
    return (
        key in GENERATED_TEXT_KEYS
        or (schema == "frontier-requirements-package/1.0"
            and tokens == ("handover_scope",))
        or (schema == "frontier-agent-factory-handover/1.0"
            and tokens == ("customer_scope",))
    )


def check_generated_text(
    document,
    profile: dict | None = None,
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
    if profile is None:
        if mode != "customer":
            raise ValueError("SF2_PROFILE_REQUIRED")
        try:
            checked = canonical_profile()
        except ValueError:
            raise ValueError("SF2_PROFILE_REQUIRED") from None
    else:
        checked = validate_profile(profile)
    entries = [
        entry for entry in checked["terminology"]
        if entry["applies_to"] == "generated-text"
    ]
    findings = []

    schema = document.get("schema") if isinstance(document, dict) else None

    def walk(value, tokens=(), parent=None):
        if isinstance(value, dict):
            for key, child in value.items():
                walk(child, tokens + (key,), value)
        elif isinstance(value, list):
            for index, child in enumerate(value):
                walk(child, tokens + (index,), parent)
        elif isinstance(value, str):
            key = tokens[-1] if tokens else None
            if _exact_exemption(schema, tokens, parent or {}):
                return
            if not isinstance(key, str) or not _generated_path(schema, tokens, key):
                return
            for entry in entries:
                if any(_contains_term(value, term) for term in entry["avoid"]):
                    findings.append({
                        "path": _safe_schema_path(tokens),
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
