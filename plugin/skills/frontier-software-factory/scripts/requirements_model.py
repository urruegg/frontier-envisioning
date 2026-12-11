# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Strict, passive Software Factory 2.0 Requirements Package contracts."""
from __future__ import annotations

import copy
import json
from pathlib import Path
import re
import unicodedata

from factory_common import (
    MIB,
    FactoryError,
    conforms,
    decode,
    digest,
    encoded,
    need,
    read,
)


SCHEMA = "frontier-requirements-package/1.0"
PROFILE_SCHEMA = "frontier-naming-profile/1.0"
_TOP_ORDER = (
    "schema",
    "rp_id",
    "revision",
    "supersedes",
    "domain",
    "handover_scope",
    "naming_profile",
    "features",
    "acceptance",
    "work_packages",
    "material_inventory",
)
_REFERENCE_ORDER = ("id", "source", "source_version")
_QUALIFIED_ORDER = (*_REFERENCE_ORDER, "rp_id", "rp_revision")
_INVENTORY_ORDER = ("path", "role", "classification", "sha256", "bytes", "mode")
_SIGNOFF_ORDER = (
    "role",
    "date",
    "disposition",
    "evidence",
    "rp_id",
    "rp_revision",
    "scope",
    "material_inventory_sha256",
)


def _installed_schema():
    raw = read(Path(__file__).resolve().parent.parent,
               "references/requirements-package.schema.json", MIB)
    return decode(raw)


def _ordered(value, fields):
    return {field: value[field] for field in fields if field in value}


def _reference(value, qualified=False):
    fields = _QUALIFIED_ORDER if qualified or "rp_id" in value or "rp_revision" in value else _REFERENCE_ORDER
    return _ordered(value, fields)


def _reference_key(namespace, value):
    return tuple(
        part.encode("utf-8")
        for part in (
            namespace,
            value["source"],
            value["source_version"],
            value["id"],
        )
    )


def _canonical_shape(package):
    result = _ordered(package, _TOP_ORDER)
    result["supersedes"] = (
        None
        if package["supersedes"] is None
        else _ordered(package["supersedes"], ("rp_id", "revision"))
    )
    result["domain"] = _reference(package["domain"])
    result["naming_profile"] = _ordered(
        package["naming_profile"], ("profile_id", "revision")
    )
    result["features"] = [
        {
            **_reference(item),
            "domain": _reference(item["domain"]),
        }
        for item in sorted(
            package["features"],
            key=lambda item: _reference_key("feature", item),
        )
    ]
    result["acceptance"] = [
        {
            **_reference(item),
            "feature": _reference(item["feature"]),
        }
        for item in sorted(
            package["acceptance"],
            key=lambda item: _reference_key("acceptance", item),
        )
    ]
    result["work_packages"] = [
        {
            **_reference(item),
            "subsystem": _reference(item["subsystem"]),
            "coverage": [
                {
                    "acceptance": _reference(edge["acceptance"]),
                    "role": edge["role"],
                }
                for edge in item["coverage"]
            ],
        }
        for item in sorted(
            package["work_packages"],
            key=lambda item: _reference_key("work-package", item),
        )
    ]
    result["material_inventory"] = sorted(
        (_ordered(item, _INVENTORY_ORDER) for item in package["material_inventory"]),
        key=lambda item: item["path"].encode("utf-8"),
    )
    if "business_signoff" in package:
        result["business_signoff"] = _ordered(
            package["business_signoff"], _SIGNOFF_ORDER
        )
    return result


def _bytes(value):
    try:
        raw = (
            json.dumps(
                value,
                ensure_ascii=False,
                indent=2,
                allow_nan=False,
            )
            + "\n"
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError, OverflowError):
        raise FactoryError("SF2_PACKAGE_INVALID") from None
    need(len(raw) <= MIB, "SF2_PACKAGE_INVALID")
    return raw


def canonical_bytes(package):
    """Return C0-ordered canonical JSON bytes for an already validated package."""
    return _bytes(_canonical_shape(package))


def _partial_reference_failure(package):
    if not isinstance(package, dict):
        return
    references = []
    features = package.get("features", ())
    acceptance = package.get("acceptance", ())
    work_packages = package.get("work_packages", ())
    for item in features if isinstance(features, list) else ():
        if isinstance(item, dict) and isinstance(item.get("domain"), dict):
            references.append(item["domain"])
    if isinstance(package.get("domain"), dict):
        references.append(package["domain"])
    for item in acceptance if isinstance(acceptance, list) else ():
        if isinstance(item, dict) and isinstance(item.get("feature"), dict):
            references.append(item["feature"])
    for item in work_packages if isinstance(work_packages, list) else ():
        if not isinstance(item, dict):
            continue
        if isinstance(item.get("subsystem"), dict):
            references.append(item["subsystem"])
        coverage = item.get("coverage", ())
        for edge in coverage if isinstance(coverage, list) else ():
            if isinstance(edge, dict) and isinstance(edge.get("acceptance"), dict):
                references.append(edge["acceptance"])
    for reference in references:
        present = ("rp_id" in reference, "rp_revision" in reference)
        need(present[0] == present[1], "SF2_REFERENCE_INVALID")


def _shape_failure(package, schema, profile):
    if "business_signoff" in package:
        signoff = package["business_signoff"]
        signoff_schema = copy.deepcopy(schema["properties"]["business_signoff"])
        signoff_schema["$defs"] = schema["$defs"]
        if not conforms(signoff_schema, signoff):
            raise FactoryError("SF2_SIGNOFF_INVALID") from None
    if not conforms(schema, package):
        raise FactoryError("SF2_PACKAGE_INVALID") from None
    if not (
        isinstance(profile, dict)
        and profile.get("schema") == PROFILE_SCHEMA
        and type(profile.get("revision")) is int
        and profile["revision"] > 0
        and package["naming_profile"]["profile_id"] == profile.get("profile_id")
        and package["naming_profile"]["revision"] == profile["revision"]
    ):
        raise FactoryError("SF2_PROFILE_REQUIRED") from None


def _reference_failure(package):
    references = [
        package["domain"],
        *package["features"],
        *package["acceptance"],
        *package["work_packages"],
        *(item["domain"] for item in package["features"]),
        *(item["feature"] for item in package["acceptance"]),
        *(item["subsystem"] for item in package["work_packages"]),
        *(
            edge["acceptance"]
            for item in package["work_packages"]
            for edge in item["coverage"]
        ),
    ]
    for reference in references:
        for field in ("id", "source", "source_version"):
            _single_line(reference[field])
        present = ("rp_id" in reference, "rp_revision" in reference)
        need(present[0] == present[1], "SF2_REFERENCE_INVALID")
        if present[0]:
            need(
                re.fullmatch(r"RP-\d{4}-\d{3}", reference["rp_id"]) is not None
                and type(reference["rp_revision"]) is int
                and reference["rp_revision"] > 0,
                "SF2_REFERENCE_INVALID",
            )


def c0_portable_path(value):
    """Return whether a string satisfies the C0 portable POSIX path semantics."""
    if not (
        isinstance(value, str)
        and bool(value)
        and not value.startswith(("/", "\\"))
        and "\\" not in value
        and ":" not in value
        and not any(unicodedata.category(char) == "Cc" for char in value)
    ):
        return False
    components = value.split("/")
    try:
        return (
            all(component and component not in (".", "..") for component in components)
            and len(value.encode("utf-8")) <= 4096
            and all(len(component.encode("utf-8")) <= 255 for component in components)
        )
    except UnicodeEncodeError:
        return False


def _single_line(value, code="SF2_PACKAGE_INVALID"):
    need(
        isinstance(value, str)
        and bool(value.strip())
        and not any(unicodedata.category(char) == "Cc" for char in value),
        code,
    )
    return value


def validate_export_path(value):
    """Validate and return one C0 export path; no request-level semantics."""
    need(c0_portable_path(value), "SF2_PACKAGE_INVALID")
    return value


def _inventory_path(spellings, value):
    validate_export_path(value)
    key = value.casefold()
    need(
        not any(
            key == existing
            or key.startswith(existing + "/")
            or existing.startswith(key + "/")
            for existing in spellings
        ),
        "SF2_PACKAGE_INVALID",
    )
    spellings.add(key)


def _unique(rows, namespace):
    seen = set()
    for row in rows:
        key = (namespace, row["source"], row["source_version"], row["id"])
        need(key not in seen, "SF2_PACKAGE_INVALID")
        seen.add(key)


def _semantic_failure(package, package_set):
    _single_line(package["rp_id"])
    _single_line(package["domain"]["id"])
    _single_line(package["handover_scope"])
    _single_line(package["naming_profile"]["profile_id"])
    need(
        re.fullmatch(r"RP-\d{4}-\d{3}", package["rp_id"]) is not None
        and type(package["revision"]) is int
        and package["revision"] > 0,
        "SF2_PACKAGE_INVALID",
    )
    supersedes = package["supersedes"]
    if supersedes is not None:
        need(
            type(supersedes["revision"]) is int and supersedes["revision"] > 0,
            "SF2_PACKAGE_INVALID",
        )
        need(
            supersedes["rp_id"] != package["rp_id"]
            or supersedes["revision"] < package["revision"],
            "SF2_PACKAGE_INVALID",
        )
    need(
        type(package["handover_scope"]) is str
        and bool(package["handover_scope"].strip()),
        "SF2_PACKAGE_INVALID",
    )
    _unique(package["features"], "feature")
    _unique(package["acceptance"], "acceptance")
    _unique(package["work_packages"], "work-package")
    for feature in package["features"]:
        need(feature["domain"] == package["domain"], "SF2_PACKAGE_INVALID")
    _reference_failure(package)
    spellings = set()
    for item in package["material_inventory"]:
        _inventory_path(spellings, item["path"])
        need(type(item["bytes"]) is int and item["bytes"] >= 0, "SF2_PACKAGE_INVALID")

    need(isinstance(package_set, (list, tuple)), "SF2_PACKAGE_INVALID")
    other_packages = list(package_set)
    package_index = {}
    for item in other_packages:
        _package_index_fields(item)
        need(
            item["rp_id"] != package["rp_id"]
            or item["revision"] < package["revision"],
            "SF2_PACKAGE_INVALID",
        )
        key = (item["rp_id"], item["revision"])
        need(key not in package_index, "SF2_PACKAGE_INVALID")
        package_index[key] = item
    current_key = (package["rp_id"], package["revision"])
    need(current_key not in package_index, "SF2_PACKAGE_INVALID")
    prior_same_rp = [
        item for (rp_id, _revision), item in package_index.items()
        if rp_id == package["rp_id"]
    ]
    if prior_same_rp:
        need(
            supersedes is not None
            and supersedes["rp_id"] == package["rp_id"],
            "SF2_PACKAGE_INVALID",
        )
        target = package_index.get((supersedes["rp_id"], supersedes["revision"]))
        need(target is not None, "SF2_REFERENCE_INVALID")
        need(
            target["domain"] == package["domain"]
            and target["handover_scope"] == package["handover_scope"],
            "SF2_PACKAGE_INVALID",
        )
    if other_packages and supersedes is not None:
        need(
            (supersedes["rp_id"], supersedes["revision"]) in package_index,
            "SF2_REFERENCE_INVALID",
        )

    signoff = package.get("business_signoff")
    if signoff is not None:
        for field in ("role", "evidence", "scope"):
            _single_line(signoff[field], "SF2_SIGNOFF_INVALID")
        need(
            signoff["rp_id"] == package["rp_id"]
            and signoff["rp_revision"] == package["revision"]
            and signoff["scope"] == package["handover_scope"],
            "SF2_SIGNOFF_INVALID",
        )
        inventory_digest = digest(canonical_inventory(package["material_inventory"]))
        need(
            signoff["material_inventory_sha256"] == inventory_digest,
            "SF2_SIGNOFF_INVALID",
        )


def _package_index_fields(item):
    """Validate package-set identity fields before any indexing."""
    need(
        isinstance(item, dict)
        and set(item) >= {
            "schema",
            "rp_id",
            "revision",
            "domain",
            "handover_scope",
        }
        and item.get("schema") == SCHEMA
        and isinstance(item.get("rp_id"), str)
        and type(item.get("revision")) is int
        and item["revision"] > 0
        and isinstance(item.get("domain"), dict)
        and set(item["domain"]) >= {"id", "source", "source_version"}
        and isinstance(item.get("handover_scope"), str),
        "SF2_PACKAGE_INVALID",
    )
    need(
        re.fullmatch(r"RP-\d{4}-\d{3}", item["rp_id"]) is not None,
        "SF2_PACKAGE_INVALID",
    )
    _single_line(item["rp_id"])
    _single_line(item["handover_scope"])
    for field in ("id", "source", "source_version"):
        _single_line(item["domain"][field])


def canonical_inventory(inventory):
    """Return C0-ordered inventory JSON bytes."""
    ordered = sorted(
        (_ordered(item, _INVENTORY_ORDER) for item in copy.deepcopy(inventory)),
        key=lambda item: item["path"].encode("utf-8"),
    )
    return _bytes(ordered)


def validate_package(package, *, package_set=(), profile):
    """Validate a bounded RP and return a detached, C0-ordered copy."""
    need(isinstance(package, dict), "SF2_PACKAGE_INVALID")
    try:
        raw = encoded(package)
    except FactoryError:
        raise FactoryError("SF2_PACKAGE_INVALID") from None
    need(len(raw) <= MIB, "SF2_PACKAGE_INVALID")
    _partial_reference_failure(package)
    schema = _installed_schema()
    _shape_failure(package, schema, profile)
    _semantic_failure(package, package_set)
    checked = _canonical_shape(copy.deepcopy(package))
    need(len(encoded(checked)) <= MIB, "SF2_PACKAGE_INVALID")
    return checked
