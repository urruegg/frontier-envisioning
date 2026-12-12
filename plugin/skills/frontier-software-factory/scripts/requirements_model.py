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
    "initiatives",
    "subsystems",
    "work_packages",
    "split_links",
    "readiness",
    "material_inventory",
)
_READINESS_REQUIRED = ("id", "applicability", "role", "gap", "evidence")
_READINESS_ORDER = (*_READINESS_REQUIRED, "mockup")
_READINESS_IDS = (
    "integration-truth",
    "dev-per-tech-stack",
    "service-doubles",
    "synthetic-data",
    "ci-duration",
    "preview-affordability",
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
    "readiness_sha256",
)


def _installed_schema():
    raw = read(Path(__file__).resolve().parent.parent,
               "references/requirements-package.schema.json", MIB)
    return decode(raw)


def _ordered(value, fields):
    return {field: value[field] for field in fields if field in value}


def _readiness_item(value):
    result = _ordered(value, _READINESS_ORDER)
    if "mockup" in result:
        mapping = result["mockup"]
        result["mockup"] = {
            "path": mapping["path"],
            "element_id": mapping["element_id"],
            "acceptance": _ordered(mapping["acceptance"], _QUALIFIED_ORDER),
        }
    return result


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


def _qualified_reference_key(value):
    return (
        value.get("rp_id", "").encode("utf-8"),
        value.get("rp_revision", 0),
        value["source"].encode("utf-8"),
        value["source_version"].encode("utf-8"),
        value["id"].encode("utf-8"),
    )


def _coverage_key(edge):
    return (
        *_qualified_reference_key(edge["acceptance"]),
        edge["role"].encode("utf-8"),
    )


def _typed_reference_key(value):
    return (
        value["kind"].encode("utf-8"),
        *_qualified_reference_key(value["reference"]),
    )


def _split_link_key(link):
    return (
        _typed_reference_key(link["source"]),
        _typed_reference_key(link["target"]),
        link["direction"].encode("utf-8"),
        link["reason"].encode("utf-8"),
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
            **(
                {"initiative": _reference(item["initiative"])}
                if "initiative" in item
                else {}
            ),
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
            **(
                {"applicability": item["applicability"]}
                if "applicability" in item
                else {}
            ),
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
                for edge in sorted(item["coverage"], key=_coverage_key)
            ],
            **(
                {
                    "dependencies": [
                        _reference(reference)
                        for reference in sorted(
                            item["dependencies"], key=_qualified_reference_key
                        )
                    ]
                }
                if "dependencies" in item
                else {}
            ),
            **(
                {
                    "supersedes": (
                        None
                        if item["supersedes"] is None
                        else _reference(item["supersedes"])
                    )
                }
                if "supersedes" in item
                else {}
            ),
        }
        for item in sorted(
            package["work_packages"],
            key=lambda item: _reference_key("work-package", item),
        )
    ]
    if "split_links" in package:
        result["split_links"] = [
            {
                "source": {
                    "kind": item["source"]["kind"],
                    "reference": _reference(item["source"]["reference"], qualified=True),
                },
                "target": {
                    "kind": item["target"]["kind"],
                    "reference": _reference(item["target"]["reference"], qualified=True),
                },
                "direction": item["direction"],
                "reason": item["reason"],
            }
            for item in sorted(package["split_links"], key=_split_link_key)
        ]
    if "readiness" in package:
        by_id = {item["id"]: item for item in package["readiness"]}
        result["readiness"] = [
            _readiness_item(by_id[item_id])
            for item_id in _READINESS_IDS
            if item_id in by_id
        ]
    result["material_inventory"] = sorted(
        (_ordered(item, _INVENTORY_ORDER) for item in package["material_inventory"]),
        key=lambda item: item["path"].encode("utf-8"),
    )
    if "initiatives" in package:
        result["initiatives"] = [
            _reference(item)
            for item in sorted(
                package["initiatives"],
                key=lambda item: _reference_key("initiative", item),
            )
        ]
    if "subsystems" in package:
        result["subsystems"] = [
            _reference(item)
            for item in sorted(
                package["subsystems"],
                key=lambda item: _reference_key("subsystem", item),
            )
        ]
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
                isinstance(reference["rp_id"], str)
                and bool(reference["rp_id"].strip())
                and re.fullmatch(r"RP-\d{4}-\d{3}", reference["rp_id"]) is not None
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


_WBS_COLLECTIONS = {
    "feature": "features",
    "acceptance": "acceptance",
    "work-package": "work_packages",
    "subsystem": "subsystems",
    "initiative": "initiatives",
}


def _wbs_reference_key(value):
    need(
        isinstance(value, dict)
        and set(value) in (
            {"id", "source", "source_version"},
            {"id", "source", "source_version", "rp_id", "rp_revision"},
        ),
        "SF2_REFERENCE_INVALID",
    )
    for field in ("id", "source", "source_version"):
        _single_line(value[field], "SF2_REFERENCE_INVALID")
    qualified = "rp_id" in value
    if qualified:
        need(
            isinstance(value["rp_id"], str)
            and bool(value["rp_id"].strip())
            and re.fullmatch(r"RP-\d{4}-\d{3}", value["rp_id"]) is not None
            and type(value["rp_revision"]) is int
            and value["rp_revision"] > 0,
            "SF2_REFERENCE_INVALID",
        )
    return (
        value["source"],
        value["source_version"],
        value["id"],
    )


def _wbs_package_identity(package):
    need(
        isinstance(package, dict)
        and isinstance(package.get("rp_id"), str)
        and bool(package["rp_id"].strip())
        and re.fullmatch(r"RP-\d{4}-\d{3}", package.get("rp_id", "")) is not None
        and type(package.get("revision")) is int
        and package["revision"] > 0
        and isinstance(package.get("domain"), dict)
        and set(package["domain"]) == {"id", "source", "source_version"}
        and all(
            isinstance(package["domain"].get(field), str)
            and bool(package["domain"][field].strip())
            for field in ("id", "source", "source_version")
        )
        and isinstance(package.get("handover_scope"), str)
        and bool(package["handover_scope"].strip()),
        "SF2_PACKAGE_INVALID",
    )
    return package["rp_id"], package["revision"]


def _wbs_entity_key(value):
    need(isinstance(value, dict), "SF2_PACKAGE_INVALID")
    reference = {
        field: value.get(field) for field in ("id", "source", "source_version")
    }
    return _wbs_reference_key(reference)


def _wbs_cycle(edges, code="SF2_PACKAGE_INVALID"):
    nodes = sorted(set(edges) | {target for targets in edges.values() for target in targets})
    indegree = {node: 0 for node in nodes}
    for targets in edges.values():
        for target in targets:
            indegree[target] += 1
    ready = [node for node in nodes if indegree[node] == 0]
    visited = 0
    while ready:
        node = ready.pop(0)
        visited += 1
        for target in sorted(edges.get(node, ())):
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
        ready.sort()
    need(visited == len(nodes), code)


def _wbs_resolve(reference, kind, local, packages, indexes):
    key = _wbs_reference_key(reference)
    qualified = "rp_id" in reference
    if qualified:
        package_key = (reference["rp_id"], reference["rp_revision"])
        need(package_key in packages, "SF2_REFERENCE_INVALID")
        match = indexes[package_key][kind].get(key)
        need(match is not None, "SF2_REFERENCE_INVALID")
        return match
    else:
        candidates = [
            index[kind][key]
            for index in indexes.values()
            if key in index[kind]
        ]
        need(len(candidates) == 1, "SF2_REFERENCE_INVALID")
        return candidates[0]


def _validate_wbs_semantics(package, package_set):
    need(isinstance(package, dict), "SF2_PACKAGE_INVALID")
    need(isinstance(package_set, (list, tuple)), "SF2_PACKAGE_INVALID")
    all_packages = [*package_set, package]
    packages = {}
    indexes = {}
    for candidate in all_packages:
        identity = _wbs_package_identity(candidate)
        need(identity not in packages, "SF2_PACKAGE_INVALID")
        need(
            all(
                isinstance(candidate.get(collection), list)
                for collection in (
                    "features",
                    "acceptance",
                    "subsystems",
                    "work_packages",
                )
            ),
            "SF2_PACKAGE_INVALID",
        )
        packages[identity] = candidate
        index = {kind: {} for kind in _WBS_COLLECTIONS}
        for kind, collection in _WBS_COLLECTIONS.items():
            rows = candidate.get(collection, [])
            need(isinstance(rows, list), "SF2_PACKAGE_INVALID")
            for row in rows:
                need(isinstance(row, dict), "SF2_PACKAGE_INVALID")
                key = _wbs_entity_key(row)
                need(key not in index[kind], "SF2_PACKAGE_INVALID")
                node = (identity, kind, key)
                index[kind][key] = node
        indexes[identity] = index

    current = _wbs_package_identity(package)
    package_edges = {}
    for identity, candidate in sorted(packages.items()):
        supersedes = candidate.get("supersedes")
        need(supersedes is None or isinstance(supersedes, dict), "SF2_PACKAGE_INVALID")
        if supersedes is not None:
            need(
                set(supersedes) == {"rp_id", "revision"}
                and isinstance(supersedes.get("rp_id"), str)
                and bool(supersedes["rp_id"].strip())
                and re.fullmatch(
                    r"RP-\d{4}-\d{3}", supersedes.get("rp_id", "")
                )
                is not None
                and type(supersedes.get("revision")) is int
                and supersedes["revision"] > 0,
                "SF2_PACKAGE_INVALID",
            )
            target = (supersedes["rp_id"], supersedes["revision"])
            need(target in packages, "SF2_REFERENCE_INVALID")
            if supersedes["rp_id"] == identity[0]:
                need(
                    supersedes["revision"] < identity[1],
                    "SF2_PACKAGE_INVALID",
                )
            package_edges[identity] = {target}
    _wbs_cycle(package_edges)

    for identity, candidate in packages.items():
        same_identity = [
            row
            for (rp_id, _revision), row in packages.items()
            if rp_id == identity[0]
        ]
        need(
            all(
                row["domain"] == candidate["domain"]
                and row["handover_scope"] == candidate["handover_scope"]
                for row in same_identity
            ),
            "SF2_PACKAGE_INVALID",
        )
        declared = candidate.get("subsystems")
        need(
            isinstance(declared, list)
            and (not candidate["work_packages"] or bool(declared)),
            "SF2_PACKAGE_INVALID",
        )
        need(
            len({_wbs_reference_key(item) for item in declared}) == len(declared),
            "SF2_PACKAGE_INVALID",
        )

    dependency_edges = {}
    supersession_edges = {}
    for identity, candidate in packages.items():
        for feature in candidate["features"]:
            need(
                isinstance(feature.get("domain"), dict)
                and feature["domain"] == candidate.get("domain"),
                "SF2_PACKAGE_INVALID",
            )
            if "initiative" in feature:
                _wbs_resolve(
                    feature["initiative"],
                    "initiative",
                    identity,
                    packages,
                    indexes,
                )

        for acceptance in candidate["acceptance"]:
            applicability = acceptance.get("applicability", "selected")
            need(
                applicability in ("selected", "excluded"),
                "SF2_PACKAGE_INVALID",
            )
            _wbs_resolve(
                acceptance.get("feature"), "feature", identity, packages, indexes
            )

        for work_package in candidate["work_packages"]:
            subsystem = work_package.get("subsystem")
            need(isinstance(subsystem, dict), "SF2_PACKAGE_INVALID")
            _wbs_resolve(
                subsystem, "subsystem", identity, packages, indexes
            )
            coverage = work_package.get("coverage")
            need(isinstance(coverage, list), "SF2_PACKAGE_INVALID")
            for edge in coverage:
                need(
                    isinstance(edge, dict)
                    and set(edge) == {"acceptance", "role"}
                    and edge["role"] in ("PRIMARY", "CONTRIBUTOR", "REFERENCE"),
                    "SF2_PACKAGE_INVALID",
                )
                _wbs_resolve(
                    edge["acceptance"],
                    "acceptance",
                    identity,
                    packages,
                    indexes,
                )
            dependencies = work_package.get("dependencies", [])
            need(isinstance(dependencies, list), "SF2_PACKAGE_INVALID")
            source = indexes[identity]["work-package"][
                _wbs_entity_key(work_package)
            ]
            dependency_edges[source] = {
                _wbs_resolve(
                    reference, "work-package", identity, packages, indexes
                )
                for reference in dependencies
            }
            supersedes = work_package.get("supersedes")
            if supersedes is not None:
                supersession_edges[source] = {
                    _wbs_resolve(
                        supersedes, "work-package", identity, packages, indexes
                    )
                }

    _wbs_cycle(dependency_edges)
    _wbs_cycle(supersession_edges)

    for identity, candidate in packages.items():
        split_links = candidate.get("split_links", [])
        need(isinstance(split_links, list), "SF2_PACKAGE_INVALID")
        for link in split_links:
            need(
                isinstance(link, dict)
                and set(link) == {"source", "target", "direction", "reason"}
                and link.get("direction") in (
                    "source-to-target",
                    "target-to-source",
                )
                and isinstance(link.get("reason"), str)
                and bool(link["reason"].strip()),
                "SF2_PACKAGE_INVALID",
            )
            for endpoint in ("source", "target"):
                typed = link[endpoint]
                need(
                    isinstance(typed, dict)
                    and set(typed) == {"kind", "reference"}
                    and typed.get("kind") in _WBS_COLLECTIONS,
                    "SF2_PACKAGE_INVALID",
                )
                reference = typed["reference"]
                need(
                    isinstance(reference, dict)
                    and "rp_id" in reference
                    and "rp_revision" in reference,
                    "SF2_REFERENCE_INVALID",
                )
                _wbs_resolve(
                    reference, typed["kind"], identity, packages, indexes
                )

    primary = {}
    for identity, candidate in packages.items():
        for work_package in candidate["work_packages"]:
            for edge in work_package["coverage"]:
                if edge["role"] != "PRIMARY":
                    continue
                target = _wbs_resolve(
                    edge["acceptance"], "acceptance", identity, packages, indexes
                )
                primary.setdefault(target, 0)
                primary[target] += 1
    for identity, candidate in packages.items():
        for acceptance in candidate["acceptance"]:
            if acceptance.get("applicability", "selected") != "selected":
                continue
            target = indexes[identity]["acceptance"][_wbs_entity_key(acceptance)]
            need(primary.get(target) == 1, "SF2_PRIMARY_COVERAGE")

    return copy.deepcopy(package)


def validate_wbs(package, package_set=()):
    """Validate exact PRIMARY accountability and retained WBS references."""
    return _validate_wbs_semantics(package, package_set)


def _semantic_failure(package, package_set):
    _single_line(package["rp_id"])
    _single_line(package["domain"]["id"])
    _single_line(package["handover_scope"])
    _single_line(package["naming_profile"]["profile_id"])
    need(
        isinstance(package["rp_id"], str)
        and bool(package["rp_id"].strip())
        and re.fullmatch(r"RP-\d{4}-\d{3}", package["rp_id"]) is not None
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
        if "readiness_sha256" in signoff:
            need(
                signoff["readiness_sha256"]
                == digest(canonical_readiness(package.get("readiness", ()))),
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
        isinstance(item["rp_id"], str)
        and bool(item["rp_id"].strip())
        and re.fullmatch(r"RP-\d{4}-\d{3}", item["rp_id"]) is not None,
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


def canonical_readiness(readiness):
    """Return canonical readiness-array JSON bytes."""
    by_id = {item["id"]: item for item in copy.deepcopy(readiness)}
    ordered = [
        _readiness_item(by_id[item_id])
        for item_id in _READINESS_IDS
        if item_id in by_id
    ]
    return _bytes(ordered)


def _readiness_failure(package):
    readiness = package.get("readiness", [])
    need(isinstance(readiness, list), "SF2_PACKAGE_INVALID")
    seen = set()
    for item in readiness:
        need(
            isinstance(item, dict)
            and (
                set(item) == set(_READINESS_REQUIRED)
                or set(item) == set(_READINESS_ORDER)
            )
            and item.get("id") in _READINESS_IDS
            and item["id"] not in seen,
            "SF2_PACKAGE_INVALID",
        )
        seen.add(item["id"])
        need(
            item.get("applicability")
            in ("applicable", "not-applicable", "to-confirm"),
            "SF2_PACKAGE_INVALID",
        )
        for field in ("role", "evidence"):
            _single_line(item.get(field))
        gap = item.get("gap")
        if gap is not None:
            _single_line(gap)
        need(
            (
                item["applicability"] == "to-confirm"
                and gap is not None
            )
            or (
                item["applicability"] != "to-confirm"
                and (
                    item["applicability"] == "applicable"
                    or gap is None
                )
            ),
            "SF2_PACKAGE_INVALID",
        )
        if "mockup" in item:
            mapping = item["mockup"]
            need(
                isinstance(mapping, dict)
                and set(mapping) == {"path", "element_id", "acceptance"},
                "SF2_PACKAGE_INVALID",
            )
            validate_export_path(mapping["path"])
            _single_line(mapping["element_id"])
            acceptance = mapping["acceptance"]
            need(
                isinstance(acceptance, dict)
                and set(acceptance) == set(_QUALIFIED_ORDER),
                "SF2_PACKAGE_INVALID",
            )
            for field in _REFERENCE_ORDER:
                _single_line(acceptance[field])
            need(type(acceptance["rp_revision"]) is int
                 and acceptance["rp_revision"] > 0, "SF2_PACKAGE_INVALID")


def readiness_gaps(package):
    """Return detached blocking and unresolved readiness findings."""
    _readiness_failure(package)
    supplied = {
        item["id"]: copy.deepcopy(item)
        for item in package.get("readiness", [])
    }
    gaps = []
    for item_id in _READINESS_IDS:
        if item_id not in supplied:
            gaps.append(
                {
                    "id": item_id,
                    "applicability": "to-confirm",
                    "role": None,
                    "gap": "Readiness item is absent.",
                    "evidence": None,
                }
            )
            continue
        item = supplied[item_id]
        if item["applicability"] == "to-confirm" or item["gap"] is not None:
            gaps.append(_readiness_item(item))
    return gaps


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
    validate_wbs(package, package_set=package_set)
    gaps = readiness_gaps(package)
    signoff = package.get("business_signoff")
    need(
        signoff is None
        or signoff["disposition"] != "approved"
        or not gaps,
        "SF2_READINESS_BLOCKED",
    )
    checked = _canonical_shape(copy.deepcopy(package))
    need(len(encoded(checked)) <= MIB, "SF2_PACKAGE_INVALID")
    return checked
