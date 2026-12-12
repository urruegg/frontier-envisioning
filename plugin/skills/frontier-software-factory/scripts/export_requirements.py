#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Export one validated Requirements Package without a receiving template."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import os
import re
import stat
import sys

import factory_archive as archive
import factory_projection as projection
from factory_common import (
    FactoryError,
    MIB,
    claim_path,
    conforms,
    decode,
    digest,
    identity,
    need,
    parts,
    plain_path,
    portable,
    read,
    timestamp,
)
import requirements_model as model
import requirements_projection


HERE = Path(__file__).resolve().parent.parent
PACKAGE_OUTPUT = "requirements-package.json"
MARKDOWN_OUTPUT = "requirements-package.md"
INVENTORY_FIELDS = ("path", "role", "classification", "sha256", "bytes", "mode")
READ_BUDGET = 64 * MIB
MAX_ATTACHMENTS = 4094
REQUEST_FIELDS = (
    "schema",
    "export_id",
    "created_at",
    "customer_scope",
    "evidence_kind",
    "package",
    "source_root",
    "baseline_root",
    "profile",
    "attachments",
    "sharing_review",
)


class _Parser(argparse.ArgumentParser):
    def error(self, _message):
        raise FactoryError("SF2_EXPORT_USAGE")


def _parse(argv):
    parser = _Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--request", required=True, type=Path)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--baseline-root", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--receipt", required=True, type=Path)
    return parser.parse_args(argv)


def _ordered_bytes(value, limit=16 * MIB):
    try:
        raw = (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()
    except (TypeError, ValueError, UnicodeError, OverflowError):
        raise FactoryError("SF2_EXPORT_INVALID") from None
    need(len(raw) <= limit, "SF2_EXPORT_INVALID")
    return raw


def _portable(value):
    try:
        need(isinstance(value, str) and "\\" not in value, "SF2_EXPORT_INVALID")
        need(portable(value) == value, "SF2_EXPORT_INVALID")
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None
    return value


def _read(root, relative, limit):
    try:
        return read(root, relative, limit, single_link=True)
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None


def _validate_approval(value):
    need(isinstance(value, dict) and list(value) == [
        "reviewer_role", "date", "evidence", "decision"
    ], "SF2_EXPORT_INVALID")
    for field in ("reviewer_role", "evidence"):
        need(isinstance(value[field], str) and value[field], "SF2_EXPORT_INVALID")
    timestamp(value["date"])
    need(value["decision"] == "approved", "SF2_EXPORT_INVALID")


def _validate_request(request):
    schema = decode(read(HERE, "references/requirements-export.schema.json", MIB))
    need(
        isinstance(request, dict)
        and list(request) == list(REQUEST_FIELDS)
        and conforms(schema, request),
        "SF2_EXPORT_INVALID",
    )
    identity(request["export_id"])
    timestamp(request["created_at"])
    _portable(request["package"])
    _portable(request["profile"])
    need(isinstance(request["attachments"], list), "SF2_EXPORT_INVALID")
    need(len(request["attachments"]) <= MAX_ATTACHMENTS, "SF2_EXPORT_INVALID")
    for value in request["attachments"]:
        _portable(value)
    need(len(set(request["attachments"])) == len(request["attachments"]), "SF2_EXPORT_INVALID")
    sharing = request["sharing_review"]
    need(list(sharing) == [
        "customer_scope", "metadata_approved", "artifact_approvals"
    ], "SF2_EXPORT_INVALID")
    need(sharing["customer_scope"] == request["customer_scope"], "SF2_EXPORT_INVALID")
    _validate_approval(sharing["metadata_approved"])
    need(isinstance(sharing["artifact_approvals"], dict), "SF2_EXPORT_INVALID")
    approvals = sharing["artifact_approvals"]
    need(
        list(approvals) == sorted(approvals, key=lambda value: value.encode("utf-8")),
        "SF2_EXPORT_INVALID",
    )
    for key, approval in approvals.items():
        need(
            isinstance(key, str)
            and re.fullmatch(r"[^:]+:.+", key) is not None,
            "SF2_EXPORT_INVALID",
        )
        _validate_approval(approval)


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


def _check_input_aliases(request):
    spellings = {}
    try:
        for name in (request["package"], request["profile"], *request["attachments"]):
            claim_path(spellings, name)
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None


def _targets(args, request):
    request_path = plain_path(args.request)
    source_root = plain_path(args.source_root)
    baseline_root = plain_path(args.baseline_root)
    output = plain_path(args.out_dir, missing=True)
    receipt = plain_path(args.receipt, missing=True)
    need(source_root.is_dir() and baseline_root.is_dir(), "SF2_EXPORT_INVALID")
    need(request_path.is_file(), "SF2_EXPORT_INVALID")
    _check_input_aliases(request)
    try:
        requested_source = plain_path(Path(request["source_root"]))
        requested_baseline = plain_path(Path(request["baseline_root"]))
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None
    need(
        source_root == requested_source
        and baseline_root == requested_baseline,
        "SF2_EXPORT_INVALID",
    )
    need(
        not output.exists()
        and output.parent.is_dir()
        and not receipt.exists()
        and receipt.parent.is_dir(),
        "SF2_EXPORT_INVALID",
    )
    targets = (
        _absolute_key(output),
        _absolute_key(receipt),
    )
    inputs = [request_path, source_root, baseline_root]
    for candidate in (request["package"], request["profile"], *request["attachments"]):
        inputs.append(baseline_root.joinpath(*parts(candidate)))
    for candidate in request["attachments"]:
        inputs.append(source_root.joinpath(*parts(candidate)))
    for target in targets:
        for item in inputs:
            key = _absolute_key(item)
            need(not _overlaps(target, key), "SF2_EXPORT_INVALID")
    output_key, receipt_key = targets
    need(not _overlaps(output_key, receipt_key), "SF2_EXPORT_INVALID")
    return request_path, source_root, baseline_root, output, receipt


def _inventory_entry(path, role, classification, raw):
    return {
        "path": path,
        "role": role,
        "classification": classification,
        "sha256": digest(raw),
        "bytes": len(raw),
        "mode": "0644",
    }


def _check_output_collisions(package):
    spellings = {}
    try:
        for name in (PACKAGE_OUTPUT, MARKDOWN_OUTPUT):
            claim_path(spellings, name)
        for row in package["material_inventory"]:
            claim_path(spellings, row["path"])
    except FactoryError:
        raise FactoryError("SF2_EXPORT_INVALID") from None


def _mode_matches(actual, expected):
    actual = stat.S_IMODE(actual)
    expected = int(expected, 8)
    if os.name == "nt" and expected == 0o644:
        return actual == 0o666
    return actual == expected


def _same_published_root(output, reserved_identity):
    info = output.lstat()
    need(
        stat.S_ISDIR(info.st_mode)
        and not stat.S_ISLNK(info.st_mode)
        and not (
            (getattr(info, "st_file_attributes", 0) or 0)
            & 0x400
        )
        and (info.st_dev, info.st_ino) == reserved_identity,
        "SF2_EXPORT_INVALID",
    )


def _published_tree(output, receipt):
    expected_files = {row["path"] for row in receipt["output_inventory"]}
    expected_directories = {
        "/".join(parts)
        for name in expected_files
        for parts in (
            tuple(name.split("/")[:index])
            for index in range(1, len(name.split("/")))
        )
    }
    budget = len(expected_files) + len(expected_directories) + 1
    actual_files, actual_directories = set(), set()
    snapshot = {}
    pending = [(output, "")]
    try:
        while pending:
            directory, prefix = pending.pop()
            with os.scandir(directory) as entries:
                for entry in entries:
                    budget -= 1
                    need(budget >= 0, "SF2_EXPORT_INVALID")
                    name = f"{prefix}/{entry.name}" if prefix else entry.name
                    path = Path(entry.path)
                    info = path.lstat()
                    need(
                        not stat.S_ISLNK(info.st_mode)
                        and not (
                            (getattr(info, "st_file_attributes", 0) or 0)
                            & 0x400
                        ),
                        "SF2_EXPORT_INVALID",
                    )
                    if stat.S_ISDIR(info.st_mode):
                        actual_directories.add(name)
                        snapshot[name] = (
                            "directory",
                            stat.S_IMODE(info.st_mode),
                            info.st_dev,
                            info.st_ino,
                        )
                        pending.append((path, name))
                    else:
                        need(
                            stat.S_ISREG(info.st_mode) and name in expected_files,
                            "SF2_EXPORT_INVALID",
                        )
                        actual_files.add(name)
                        snapshot[name] = (
                            "file",
                            stat.S_IMODE(info.st_mode),
                            info.st_dev,
                            info.st_ino,
                        )
        need(
            actual_files == expected_files
            and actual_directories == expected_directories,
            "SF2_EXPORT_INVALID",
        )
    except OSError:
        raise FactoryError("SF2_EXPORT_INVALID") from None
    return snapshot


def _verify_published_output(output, receipt, reserved_identity):
    _same_published_root(output, reserved_identity)
    first_tree = _published_tree(output, receipt)

    actual_rows = []
    for expected in receipt["output_inventory"]:
        path = output.joinpath(*parts(expected["path"]))
        info = path.lstat()
        need(
            stat.S_ISREG(info.st_mode)
            and _mode_matches(info.st_mode, expected["mode"]),
            "SF2_EXPORT_INVALID",
        )
        raw = _read(output, expected["path"], expected["bytes"])
        actual_rows.append(_inventory_entry(
            expected["path"],
            expected["role"],
            expected["classification"],
            raw,
        ))
    actual_rows.sort(key=lambda row: row["path"].encode("utf-8"))
    need(actual_rows == receipt["output_inventory"], "SF2_EXPORT_INVALID")
    actual_manifest = _ordered_bytes(actual_rows)
    need(
        digest(actual_manifest) == receipt["output_manifest_sha256"],
        "SF2_EXPORT_INVALID",
    )
    second_tree = _published_tree(output, receipt)
    need(second_tree == first_tree, "SF2_EXPORT_INVALID")
    _same_published_root(output, reserved_identity)


def _export(args):
    request_path = plain_path(args.request)
    request = decode(_read(request_path.parent, request_path.name, MIB), MIB)
    _validate_request(request)
    request_path, source_root, baseline_root, output, receipt = _targets(args, request)
    remaining = READ_BUDGET

    def consume(root, name, limit):
        nonlocal remaining
        need(
            remaining >= 0 and type(limit) is int and limit >= 0,
            "SF2_EXPORT_INVALID",
        )
        raw = _read(root, name, min(limit, remaining))
        remaining -= len(raw)
        need(remaining >= 0, "SF2_EXPORT_INVALID")
        return raw

    package_raw = consume(baseline_root, request["package"], MIB)
    package = decode(package_raw, MIB)
    profile = decode(consume(baseline_root, request["profile"], MIB), MIB)
    checked_profile = projection.validate_requirements_profile(profile)
    checked = model.validate_package(
        package, package_set=(), profile=checked_profile
    )
    _check_output_collisions(checked)
    originals, reviewed = {}, {}
    for row in checked["material_inventory"]:
        name = _portable(row["path"])
        file_limit = (
            MIB
            if Path(name).suffix.lower() in {".html", ".json"}
            else 16 * MIB
        )
        original = consume(source_root, name, file_limit)
        approved = consume(baseline_root, name, file_limit)
        originals[name] = original
        reviewed[name] = approved
    projection.check_requirements_sharing(
        request, checked, originals, reviewed, checked_profile
    )
    package_output = model.canonical_bytes(checked)
    markdown_output = requirements_projection.markdown(
        checked, profile=checked_profile
    ).encode("utf-8")
    requirements_projection.verify_projection(
        checked, markdown_output, profile=checked_profile
    )
    entries = {
        PACKAGE_OUTPUT: (package_output, 0o644),
        MARKDOWN_OUTPUT: (markdown_output, 0o644),
    }
    output_rows = [
        _inventory_entry(PACKAGE_OUTPUT, "other", "generated", package_output),
        _inventory_entry(MARKDOWN_OUTPUT, "other", "generated", markdown_output),
    ]
    for row in checked["material_inventory"]:
        name = row["path"]
        raw = reviewed[name]
        entries[name] = (raw, 0o644)
        output_rows.append(_inventory_entry(
            name, row["role"], row["classification"], raw
        ))
    archive.capacity(entries)
    output_rows.sort(key=lambda row: row["path"].encode("utf-8"))
    material_inventory = [
        {field: row[field] for field in INVENTORY_FIELDS}
        for row in checked["material_inventory"]
    ]
    output_manifest = _ordered_bytes(output_rows)
    receipt_value = {
        "schema": "frontier-requirements-export-receipt/1.0",
        "export_id": request["export_id"],
        "created_at": request["created_at"],
        "package_revision": {
            "rp_id": checked["rp_id"],
            "revision": checked["revision"],
        },
        "material_inventory": material_inventory,
        "output_inventory": output_rows,
        "output_manifest_sha256": digest(output_manifest),
        "status": "export-only",
        "export_validation": "passed",
        "receiver_validation": "not-performed",
        "delivery": "not-recorded",
    }
    receipt_raw = _ordered_bytes(receipt_value)
    staged = archive.stage_directory(output, entries)
    publication = None
    try:
        publication = archive.publish_directory(staged, output)
        staged = None
        _verify_published_output(output, receipt_value, publication[0])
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
        summary = _export(_parse(argv))
    except FactoryError as error:
        code = str(error)
        print(json.dumps({
            "error": code,
            "guidance": (
                "Use the five required local paths; no template argument exists."
                if code == "SF2_EXPORT_USAGE"
                else "Review local Requirements Package inputs, profile, sharing, inventory and output paths."
            ),
        }, sort_keys=True))
        return 2 if code == "SF2_EXPORT_USAGE" else 1
    except OSError:
        print(json.dumps({
            "error": "SF2_EXPORT_IO",
            "guidance": "Review local Requirements Package files and output locations.",
        }, sort_keys=True))
        return 1
    print(_ordered_bytes(summary).decode("utf-8"), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
