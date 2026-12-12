#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Migrate one supported legacy intake into new, unsigned draft RP files."""
from __future__ import annotations

import argparse
import copy
import json
import os
from pathlib import Path
import re

import factory_archive as archive
import factory_projection as projection
from factory_common import (
    FactoryError,
    MIB,
    claim_path,
    conforms,
    decode,
    digest,
    need,
    parts,
    plain_path,
    portable,
    read,
)
import requirements_model as model
import requirements_projection


HERE = Path(__file__).resolve().parent.parent
SKILLS = HERE.parent
PACKAGE_OUTPUT = "requirements-package.json"
MARKDOWN_OUTPUT = "requirements-package.md"
READ_BUDGET = 64 * MIB
MAPPING_SCHEMA = "frontier-requirements-migration/1.0"
LEGACY_SCHEMA_VERSION = "1.0"
ROLE_FIELDS = (
    "prd",
    "solution-design",
    "decisions",
    "it-readiness",
    "identity",
    "blueprint",
    "value",
    "finops",
)
READINESS_GAPS = (
    ("integration-truth", "Integration truth is not established by legacy intake."),
    (
        "dev-per-tech-stack",
        "Development availability per Tech Stack is not established by legacy intake.",
    ),
    (
        "service-doubles",
        "Service-double availability is not established by legacy intake.",
    ),
    (
        "synthetic-data",
        "Synthetic data suitability is not established by legacy intake.",
    ),
    (
        "ci-duration",
        "The target CI duration is not established by legacy intake.",
    ),
    (
        "preview-affordability",
        "Preview affordability is not established by legacy intake.",
    ),
)


class _Parser(argparse.ArgumentParser):
    def error(self, _message):
        raise FactoryError("SF2_EXPORT_USAGE")


def _parse(argv):
    parser = _Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--legacy", required=True, type=Path)
    parser.add_argument("--mapping", required=True, type=Path)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--receipt", required=True, type=Path)
    return parser.parse_args(argv)


def _ordered_bytes(value, limit=MIB):
    try:
        raw = (
            json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)
            + "\n"
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError, OverflowError):
        raise FactoryError("SF2_EXPORT_INVALID") from None
    need(len(raw) <= limit, "SF2_EXPORT_INVALID")
    return raw


def _read(root, relative, limit):
    try:
        return read(root, relative, limit, single_link=True)
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None


def _portable(value):
    need(isinstance(value, str) and "\\" not in value, "SF2_EXPORT_INVALID")
    try:
        name = portable(value)
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None
    need(name == value, "SF2_EXPORT_INVALID")
    return name


def _absolute_key(path):
    return (
        os.path.normcase(os.path.abspath(os.fspath(path)))
        .replace("\\", "/")
        .rstrip("/")
        .casefold()
    )


def _overlaps(first, second):
    return (
        first == second
        or first.startswith(second + "/")
        or second.startswith(first + "/")
    )


def _targets(args):
    legacy = plain_path(args.legacy)
    mapping = plain_path(args.mapping)
    source_root = plain_path(args.source_root)
    output = plain_path(args.out_dir, missing=True)
    receipt = plain_path(args.receipt, missing=True)
    need(
        legacy.is_file() and mapping.is_file() and source_root.is_dir(),
        "SF2_EXPORT_INVALID",
    )
    need(
        not output.exists()
        and output.parent.is_dir()
        and not receipt.exists()
        and receipt.parent.is_dir(),
        "SF2_EXPORT_INVALID",
    )
    targets = (_absolute_key(output), _absolute_key(receipt))
    need(not _overlaps(*targets), "SF2_EXPORT_INVALID")
    for target in targets:
        for item in (legacy, mapping, source_root):
            need(
                not _overlaps(target, _absolute_key(item)),
                "SF2_EXPORT_INVALID",
            )
    return legacy, mapping, source_root, output, receipt


def _exact(value, fields):
    need(isinstance(value, dict) and set(value) == set(fields), "SF2_EXPORT_INVALID")
    return value


def _reference(value):
    value = _exact(value, ("id", "source", "source_version"))
    for field in ("id", "source", "source_version"):
        need(
            isinstance(value[field], str) and bool(value[field].strip()),
            "SF2_EXPORT_INVALID",
        )
    return copy.deepcopy(value)


def _legacy_schema():
    return decode(
        read(HERE, "references/intake.schema.json", MIB, single_link=True),
        MIB,
    )


def _validate_legacy(legacy, source_root, remaining):
    schema = _legacy_schema()
    need(
        isinstance(legacy, dict)
        and legacy.get("schema_version") == LEGACY_SCHEMA_VERSION
        and conforms(schema, legacy),
        "SF2_EXPORT_INVALID",
    )
    # The historical contract remains a validator input, not an output producer.
    need(
        schema.get("$id") == "urn:frontier-agent-factory:intake:1.0",
        "SF2_EXPORT_INVALID",
    )
    selected_rows = legacy["selected_solutions"]
    selected = {row["solution_id"] for row in selected_rows}
    need(len(selected) == len(selected_rows), "SF2_EXPORT_INVALID")
    all_ids = [row["solution_id"] for row in selected_rows]
    for field in ("artifacts", "requirements", "gaps", "decisions"):
        all_ids.extend(row["id"] for row in legacy[field])
    need(len(all_ids) == len(set(all_ids)), "SF2_EXPORT_INVALID")
    for field in ("requirements", "gaps", "decisions"):
        for row in legacy[field]:
            need(row["solution_id"] in selected, "SF2_EXPORT_INVALID")
    for row in legacy["requirements"]:
        need(bool(row["acceptance_criteria"]), "SF2_EXPORT_INVALID")

    expected_method = (
        "exported-files"
        if legacy["source"]["kind"] == "exported-package"
        else "exact-file-download"
    )
    need(
        legacy["acquisition"]["method"] == expected_method,
        "SF2_EXPORT_INVALID",
    )
    accepted = legacy["review"]["status"] == "accepted"
    if accepted:
        need(legacy["review"]["approval"] is not None, "SF2_EXPORT_INVALID")
        need(legacy["transfer"]["permission"] == "approved", "SF2_EXPORT_INVALID")
        for requirement in legacy["requirements"]:
            need(requirement["solution_id"] in selected, "SF2_EXPORT_INVALID")
        for field in ("gaps", "decisions"):
            need(
                all(
                    not row["blocking"] or row["status"] == "resolved"
                    for row in legacy[field]
                ),
                "SF2_EXPORT_INVALID",
            )
    if legacy["transfer"]["permission"] == "approved":
        need(legacy["transfer"]["approval"] is not None, "SF2_EXPORT_INVALID")

    roles = set()
    originals = []
    seen_source_paths = {}
    for row in legacy["artifacts"]:
        need(
            all(solution in selected for solution in row["solution_ids"]),
            "SF2_EXPORT_INVALID",
        )
        if row["status"] == "not-applicable":
            roles.add((row["solution_ids"][0], row["role"]))
            need(
                row["source"] is None
                and row["baseline"] is None
                and row["transformation"] is None,
                "SF2_EXPORT_INVALID",
            )
            continue
        need(row["status"] == "provided", "SF2_EXPORT_INVALID")
        roles.add((row["solution_ids"][0], row["role"]))
        name = _portable(row["source"]["path"])
        canonical = claim_path(seen_source_paths, name, repeat=True)
        need(
            re.fullmatch(r"[0-9a-f]{64}", row["source"]["sha256"]) is not None
            and re.fullmatch(r"[0-9a-f]{64}", row["baseline"]["sha256"])
            is not None,
            "SF2_EXPORT_INVALID",
        )
        raw = _read(source_root, canonical, min(16 * MIB, remaining))
        remaining -= len(raw)
        need(remaining >= 0 and raw, "SF2_EXPORT_INVALID")
        need(digest(raw) == row["source"]["sha256"], "SF2_EXPORT_INVALID")
        transformation = row["transformation"]["kind"]
        if transformation == "none":
            need(
                row["source"]["sha256"] == row["baseline"]["sha256"],
                "SF2_EXPORT_INVALID",
            )
        else:
            need(
                row["source"]["sha256"] != row["baseline"]["sha256"]
                and row["transformation"]["approval"] is not None,
                "SF2_EXPORT_INVALID",
            )
        originals.append(
            {
                "id": row["id"],
                "role": row["role"],
                "path": canonical,
                "sha256": row["source"]["sha256"],
                "sha256_verified": True,
                "bytes": len(raw),
                "baseline_path": _portable(row["baseline"]["path"]),
                "baseline_sha256": row["baseline"]["sha256"],
                "baseline_sha256_verified": False,
                "classification": legacy["transfer"]["classification"],
                "source_reference": row["source"]["reference"],
                "source_version": row["source"]["version"],
                "transformation": transformation,
            }
        )
    for solution in selected:
        need(
            all((solution, role) in roles for role in ROLE_FIELDS),
            "SF2_EXPORT_INVALID",
        )
    originals.sort(key=lambda row: (row["id"].encode("utf-8"), row["path"].encode("utf-8")))
    return originals, remaining


def _validate_mapping(mapping, legacy):
    mapping = _exact(
        mapping,
        (
            "schema",
            "legacy",
            "rp_id",
            "revision",
            "domain",
            "handover_scope",
            "solutions",
            "requirements",
        ),
    )
    need(
        mapping["schema"] == MAPPING_SCHEMA
        and type(mapping["revision"]) is int
        and mapping["revision"] > 0
        and isinstance(mapping["handover_scope"], str)
        and bool(mapping["handover_scope"].strip()),
        "SF2_EXPORT_INVALID",
    )
    expected_legacy = _exact(
        mapping["legacy"], ("schema_version", "intake_id")
    )
    need(
        expected_legacy == {
            "schema_version": legacy["schema_version"],
            "intake_id": legacy["intake_id"],
        },
        "SF2_EXPORT_INVALID",
    )
    _reference(mapping["domain"])
    need(isinstance(mapping["solutions"], dict), "SF2_EXPORT_INVALID")
    selected = {
        row["solution_id"] for row in legacy["selected_solutions"]
    }
    need(set(mapping["solutions"]) == selected, "SF2_EXPORT_INVALID")
    for solution in selected:
        target = _exact(mapping["solutions"][solution], ("subsystem",))
        _reference(target["subsystem"])

    need(isinstance(mapping["requirements"], dict), "SF2_EXPORT_INVALID")
    requirements = {row["id"]: row for row in legacy["requirements"]}
    need(set(mapping["requirements"]) == set(requirements), "SF2_EXPORT_INVALID")
    seen_acceptance = set()
    seen_work_packages = set()
    for legacy_id, row in requirements.items():
        target = _exact(
            mapping["requirements"][legacy_id],
            ("feature", "acceptance", "work_package"),
        )
        feature = _reference(target["feature"])
        need(feature["id"] == legacy_id, "SF2_EXPORT_INVALID")
        work_package = _reference(target["work_package"])
        work_package_key = (
            work_package["id"],
            work_package["source"],
            work_package["source_version"],
        )
        need(
            work_package_key not in seen_work_packages,
            "SF2_EXPORT_INVALID",
        )
        seen_work_packages.add(work_package_key)
        criteria = target["acceptance"]
        need(
            isinstance(criteria, list)
            and len(criteria) == len(row["acceptance_criteria"]),
            "SF2_EXPORT_INVALID",
        )
        seen_indexes = set()
        for criterion in criteria:
            criterion = _exact(
                criterion,
                ("legacy_index", "id", "source", "source_version"),
            )
            need(
                type(criterion["legacy_index"]) is int
                and criterion["legacy_index"] >= 0
                and criterion["legacy_index"]
                < len(row["acceptance_criteria"])
                and criterion["legacy_index"] not in seen_indexes,
                "SF2_EXPORT_INVALID",
            )
            seen_indexes.add(criterion["legacy_index"])
            key = (
                criterion["id"],
                criterion["source"],
                criterion["source_version"],
            )
            need(
                isinstance(criterion["id"], str)
                and bool(criterion["id"].strip())
                and isinstance(criterion["source"], str)
                and bool(criterion["source"].strip())
                and isinstance(criterion["source_version"], str)
                and bool(criterion["source_version"].strip())
                and key not in seen_acceptance,
                "SF2_EXPORT_INVALID",
            )
            seen_acceptance.add(key)
        need(
            seen_indexes == set(range(len(row["acceptance_criteria"]))),
            "SF2_EXPORT_INVALID",
        )
    return copy.deepcopy(mapping)


def _installed_profile():
    raw = read(
        SKILLS,
        "frontier-agent-identity/kit/config/naming-profile.json",
        MIB,
        single_link=True,
    )
    try:
        return projection.validate_requirements_profile(decode(raw, MIB))
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None


def _qualified(reference, package):
    return {
        **copy.deepcopy(reference),
        "rp_id": package["rp_id"],
        "rp_revision": package["revision"],
    }


def _draft_package(mapping, legacy, profile):
    package = {
        "schema": model.SCHEMA,
        "rp_id": mapping["rp_id"],
        "revision": mapping["revision"],
        "supersedes": None,
        "domain": copy.deepcopy(mapping["domain"]),
        "handover_scope": mapping["handover_scope"],
        "naming_profile": {
            "profile_id": profile["profile_id"],
            "revision": profile["revision"],
        },
        "features": [],
        "acceptance": [],
        "subsystems": [],
        "work_packages": [],
        "readiness": [
            {
                "id": identity,
                "applicability": "to-confirm",
                "role": "New accountable owner required.",
                "gap": gap,
                "evidence": "Legacy intake does not supply new RP evidence.",
            }
            for identity, gap in READINESS_GAPS
        ],
        "material_inventory": [],
    }
    subsystem_by_solution = {
        solution: target["subsystem"]
        for solution, target in mapping["solutions"].items()
    }
    subsystem_by_key = {
        (
            reference["id"],
            reference["source"],
            reference["source_version"],
        ): copy.deepcopy(reference)
        for reference in subsystem_by_solution.values()
    }
    package["subsystems"] = [
        subsystem_by_key[key]
        for key in sorted(
            subsystem_by_key,
            key=lambda value: tuple(
                field.encode("utf-8") for field in value
            ),
        )
    ]
    for requirement in legacy["requirements"]:
        target = mapping["requirements"][requirement["id"]]
        feature = target["feature"]
        package["features"].append(
            {
                **copy.deepcopy(feature),
                "domain": copy.deepcopy(mapping["domain"]),
            }
        )
        acceptance = sorted(
            target["acceptance"], key=lambda row: row["legacy_index"]
        )
        references = []
        for item in acceptance:
            reference = {
                "id": item["id"],
                "source": item["source"],
                "source_version": item["source_version"],
            }
            qualified = _qualified(reference, package)
            references.append(qualified)
            package["acceptance"].append(
                {
                    **reference,
                    "feature": _qualified(feature, package),
                }
            )
        package["work_packages"].append(
            {
                **copy.deepcopy(target["work_package"]),
                "subsystem": _qualified(
                    subsystem_by_solution[requirement["solution_id"]], package
                ),
                "coverage": [
                    {"acceptance": reference, "role": "PRIMARY"}
                    for reference in references
                ],
            }
        )
    return model.validate_package(package, profile=profile)


def _receipt(legacy_raw, mapping_raw, legacy, package, originals, entries):
    output_rows = [
        {
            "path": name,
            "sha256": digest(raw),
            "bytes": len(raw),
            "mode": "0644",
        }
        for name, (raw, _mode) in sorted(entries.items())
    ]
    manifest = _ordered_bytes(output_rows)
    return {
        "schema": "frontier-requirements-migration-receipt/1.0",
        "package_revision": {
            "rp_id": package["rp_id"],
            "revision": package["revision"],
        },
        "mapping_sha256": digest(mapping_raw),
        "legacy": {
            "schema_version": legacy["schema_version"],
            "intake_id": legacy["intake_id"],
            "supersedes": legacy["supersedes"],
            "sha256": digest(legacy_raw),
            "review_status": legacy["review"]["status"],
            "review_status_inherited": False,
            "originals": originals,
        },
        "authority_inherited": False,
        "output_inventory": output_rows,
        "output_manifest_sha256": digest(manifest),
        "status": "migration-draft",
        "export_validation": "passed",
        "business_review": "required",
        "baseline": "not-supplied",
        "receiver_validation": "not-performed",
        "delivery": "not-recorded",
    }


def _migrate(args):
    legacy_path, mapping_path, source_root, output, receipt = _targets(args)
    remaining = READ_BUDGET
    legacy_raw = _read(legacy_path.parent, legacy_path.name, MIB)
    remaining -= len(legacy_raw)
    mapping_raw = _read(mapping_path.parent, mapping_path.name, min(MIB, remaining))
    remaining -= len(mapping_raw)
    need(remaining >= 0, "SF2_EXPORT_INVALID")
    try:
        legacy = decode(legacy_raw, MIB)
        mapping_value = decode(mapping_raw, MIB)
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None
    originals, _remaining = _validate_legacy(
        legacy, source_root, remaining
    )
    need(_remaining >= 0, "SF2_EXPORT_INVALID")
    mapping = _validate_mapping(mapping_value, legacy)
    profile = _installed_profile()
    package = _draft_package(mapping, legacy, profile)
    package_raw = model.canonical_bytes(package)
    markdown_raw = requirements_projection.markdown(
        package, profile=profile
    ).encode("utf-8")
    requirements_projection.verify_projection(
        package, markdown_raw, profile=profile
    )
    entries = {
        PACKAGE_OUTPUT: (package_raw, 0o644),
        MARKDOWN_OUTPUT: (markdown_raw, 0o644),
    }
    archive.capacity(entries)
    receipt_value = _receipt(
        legacy_raw, mapping_raw, legacy, package, originals, entries
    )
    receipt_raw = _ordered_bytes(receipt_value)
    staged = archive.stage_directory(output, entries)
    publication = None
    try:
        publication = archive.publish_directory(staged, output)
        staged = None
        for name, (expected, _mode) in entries.items():
            actual = _read(output, name, len(expected))
            need(actual == expected, "SF2_EXPORT_INVALID")
        archive.publish_new(receipt, receipt_raw)
    except (FactoryError, OSError):
        if publication is not None:
            archive.rollback_directory(output, publication)
        raise
    finally:
        if staged is not None:
            archive.discard_directory(staged)
    return receipt_value


def main(argv=None) -> int:
    try:
        summary = _migrate(_parse(argv))
    except FactoryError as error:
        code = str(error)
        print(
            json.dumps(
                {
                    "error": code,
                    "guidance": (
                        "Use the five required local paths; consult migration.md. "
                        "No legacy authority is assumed."
                    ),
                },
                sort_keys=True,
            )
        )
        return 2 if code == "SF2_EXPORT_USAGE" else 1
    except OSError:
        print(
            json.dumps(
                {
                    "error": "SF2_EXPORT_IO",
                    "guidance": "Review local migration inputs and new output paths.",
                },
                sort_keys=True,
            )
        )
        return 1
    print(_ordered_bytes(summary).decode("utf-8"), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
