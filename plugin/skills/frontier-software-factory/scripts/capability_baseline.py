# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Strict, passive Software Factory 2.0 Capability Baseline contracts."""
from __future__ import annotations

import copy
import json
import math
import re

from factory_common import MIB, FactoryError, encoded, timestamp, timestamp_key


SCHEMA = "frontier-capability-baseline/1.0"
TOP_ORDER = ("schema", "baseline_id", "supersedes", "records")
RECORD_ORDER = (
    "id",
    "rp_id",
    "rp_revision",
    "subsystem_id",
    "subsystem_source",
    "subsystem_source_version",
    "wp_id",
    "wp_source",
    "wp_source_version",
    "environment",
    "phase",
    "status",
    "evidence",
    "source",
    "source_version",
    "as_of",
)
EVIDENCE_ORDER = ("id", "type", "value", "source", "observed_at")
PHASES = (
    "triage",
    "specification",
    "gate-spec",
    "planning",
    "test-design",
    "implementation",
    "review",
    "integration",
    "sit",
    "acceptance",
    "gate-go-live",
    "release",
    "operate-learn",
)
STATUSES = (
    "not-started",
    "in-progress",
    "blocked",
    "completed",
    "not-applicable",
)
EVIDENCE_TYPES = (
    "source-file",
    "check-result",
    "release-record",
    "environment-observation",
    "human-decision",
)
ENVIRONMENTS = ("DEV", "SIT", "TEST", "PROD")
BUILD_PHASES = ("implementation", "integration", "sit")
TOKEN = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")


def _shape(condition):
    if not condition:
        raise FactoryError("SF2_BASELINE_SHAPE")


def _invalid(condition):
    if not condition:
        raise FactoryError("SF2_BASELINE_INVALID")


def _ordered(value, fields):
    _shape(isinstance(value, dict) and tuple(value) == fields)
    return {field: copy.deepcopy(value[field]) for field in fields}


def _token(value):
    return isinstance(value, str) and TOKEN.fullmatch(value) is not None


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _date(value):
    _shape(isinstance(value, str))
    try:
        timestamp(value)
    except FactoryError:
        raise FactoryError("SF2_BASELINE_SHAPE") from None


def _evidence(item):
    result = _ordered(item, EVIDENCE_ORDER)
    _shape(_token(result["id"]))
    _invalid(result["type"] in EVIDENCE_TYPES)
    value = result["value"]
    _shape(
        value is None
        or type(value) in (str, bool, int)
        or (type(value) is float and math.isfinite(value))
    )
    _shape(_text(result["source"]))
    _date(result["observed_at"])
    return result


def _record(item):
    result = _ordered(item, RECORD_ORDER)
    for field in ("id", "rp_id", "subsystem_id"):
        _shape(_token(result[field]))
    _shape(result["wp_id"] is None or _token(result["wp_id"]))
    _shape(_text(result["subsystem_source"]))
    _shape(_text(result["subsystem_source_version"]))
    if result["wp_id"] is None:
        _shape(result["wp_source"] is None and result["wp_source_version"] is None)
    else:
        _shape(_text(result["wp_source"]) and _text(result["wp_source_version"]))
    _shape(type(result["rp_revision"]) is int and result["rp_revision"] > 0)
    _invalid(result["environment"] in ENVIRONMENTS)
    _invalid(result["phase"] in PHASES)
    _invalid(result["status"] in STATUSES)
    _shape(isinstance(result["evidence"], list))
    result["evidence"] = [_evidence(value) for value in result["evidence"]]
    _shape(_text(result["source"]) and _text(result["source_version"]))
    _date(result["as_of"])
    as_of = timestamp_key(result["as_of"])
    for evidence in result["evidence"]:
        _invalid(timestamp_key(evidence["observed_at"]) <= as_of)
    if result["status"] == "completed":
        _invalid(bool(result["evidence"]))
    types = {item["type"] for item in result["evidence"]}
    if result["status"] == "completed" and result["phase"] in BUILD_PHASES:
        _invalid("check-result" in types)
    if result["status"] == "completed" and result["phase"] == "release":
        _invalid("release-record" in types and "human-decision" in types)
    if result["status"] == "completed" and result["environment"] == "PROD":
        _invalid("environment-observation" in types and "human-decision" in types)
    return result


def _package_index(package, package_set):
    if not isinstance(package, dict):
        raise FactoryError("SF2_PACKAGE_INVALID")
    _invalid(isinstance(package_set, (list, tuple)))
    result = {}
    for candidate in (*package_set, package):
        if not isinstance(candidate, dict):
            raise FactoryError("SF2_PACKAGE_INVALID")
        if "rp_revision" in candidate:
            raise FactoryError("SF2_PACKAGE_INVALID")
        key = (
            candidate.get("rp_id"),
            candidate.get("revision"),
        )
        _invalid(isinstance(key[0], str) and bool(key[0].strip()))
        _invalid(type(key[1]) is int and key[1] > 0)
        _invalid(isinstance(candidate.get("subsystems"), list))
        _invalid(isinstance(candidate.get("work_packages"), list))
        subsystem_keys = [
            (
                item.get("id"),
                item.get("source"),
                item.get("source_version"),
            )
            for item in candidate["subsystems"]
            if isinstance(item, dict)
        ]
        work_package_keys = [
            (
                item.get("id"),
                item.get("source"),
                item.get("source_version"),
            )
            for item in candidate["work_packages"]
            if isinstance(item, dict)
        ]
        _invalid(len(subsystem_keys) == len(candidate["subsystems"]))
        _invalid(len(work_package_keys) == len(candidate["work_packages"]))
        _invalid(
            all(
                isinstance(value, str) and bool(value.strip())
                for key in (*subsystem_keys, *work_package_keys)
                for value in key
            )
        )
        _invalid(
            len({
                (item_id.casefold(), source, source_version)
                for item_id, source, source_version in subsystem_keys
            })
            == len(subsystem_keys)
        )
        _invalid(
            len({
                (item_id.casefold(), source, source_version)
                for item_id, source, source_version in work_package_keys
            })
            == len(work_package_keys)
        )
        key = (key[0].casefold(), key[1])
        _invalid(key not in result)
        result[key] = candidate
    return result


def _bind_record(record, packages):
    package = packages.get((record["rp_id"].casefold(), record["rp_revision"]))
    _invalid(package is not None)
    subsystem = next(
        (
            item
            for item in package.get("subsystems", ())
            if (
                isinstance(item, dict)
                and isinstance(item.get("id"), str)
                and item["id"].casefold() == record["subsystem_id"].casefold()
                and item.get("source") == record["subsystem_source"]
                and item.get("source_version")
                == record["subsystem_source_version"]
            )
        ),
        None,
    )
    _invalid(subsystem is not None)
    if record["wp_id"] is None:
        return
    work_package = next(
        (
            item
            for item in package.get("work_packages", ())
            if (
                isinstance(item, dict)
                and isinstance(item.get("id"), str)
                and item["id"].casefold() == record["wp_id"].casefold()
                and item.get("source") == record["wp_source"]
                and item.get("source_version") == record["wp_source_version"]
            )
        ),
        None,
    )
    _invalid(work_package is not None)
    _invalid(
        isinstance(work_package.get("subsystem"), dict)
        and isinstance(work_package["subsystem"].get("id"), str)
        and work_package["subsystem"]["id"].casefold()
        == record["subsystem_id"].casefold()
        and work_package["subsystem"].get("source")
        == record["subsystem_source"]
        and work_package["subsystem"].get("source_version")
        == record["subsystem_source_version"]
    )


def _conflict_key(record):
    return (
        record["rp_id"],
        record["rp_revision"],
        record["subsystem_id"],
        record["subsystem_source"],
        record["subsystem_source_version"],
        record["wp_id"],
        record["wp_source"],
        record["wp_source_version"],
        record["environment"],
        record["phase"],
    )


def _validate_document(data):
    try:
        raw = encoded(data)
    except FactoryError:
        raise FactoryError("SF2_BASELINE_SHAPE") from None
    if len(raw) > MIB:
        raise FactoryError("SF2_BASELINE_INVALID")
    result = _ordered(data, TOP_ORDER)
    _shape(result["schema"] == SCHEMA)
    _shape(_token(result["baseline_id"]))
    _shape(result["supersedes"] is None or _token(result["supersedes"]))
    _invalid(
        result["supersedes"] is None
        or result["supersedes"] != result["baseline_id"]
    )
    _shape(isinstance(result["records"], list) and bool(result["records"]))
    records = [_record(item) for item in result["records"]]
    seen_ids = set()
    conflict_keys = set()
    for record in records:
        _invalid(record["id"] not in seen_ids)
        key = _conflict_key(record)
        if key in conflict_keys:
            raise FactoryError("SF2_BASELINE_CONFLICT")
        seen_ids.add(record["id"])
        conflict_keys.add(key)
    result["records"] = records
    return result


def validate_baseline(data, *, package, package_set=()):
    """Validate and return a detached canonical Capability Baseline."""
    result = _validate_document(data)
    packages = _package_index(package, package_set)
    for record in result["records"]:
        _bind_record(record, packages)
    return result


def markdown(data):
    """Render a deterministic Markdown projection of canonical baseline data."""
    checked = _validate_document(data)
    canonical = json.dumps(
        checked, ensure_ascii=False, indent=2, allow_nan=False
    )
    return (
        f"# Capability Baseline: {checked['baseline_id']}\n\n"
        f"- Schema: `{checked['schema']}`\n\n"
        "```json\n"
        f"{canonical}\n"
        "```\n"
    )


def verify_markdown(data, raw_markdown):
    """Reject Markdown bytes that do not exactly match the canonical projection."""
    if isinstance(raw_markdown, str):
        try:
            raw_markdown = raw_markdown.encode("utf-8")
        except UnicodeError:
            raise FactoryError("SF2_PROJECTION_MISMATCH") from None
    if not isinstance(raw_markdown, bytes):
        raise FactoryError("SF2_PROJECTION_MISMATCH")
    if raw_markdown != markdown(data).encode("utf-8"):
        raise FactoryError("SF2_PROJECTION_MISMATCH")


def project_board(package, data=None, *, package_set=()):
    """Project one exact-package engineering view and retain valid history."""
    _package_index(package, package_set)
    current_key = (
        package.get("rp_id", "").casefold(),
        package.get("revision"),
    )
    view = {
        "rp_id": current_key[0],
        "rp_revision": current_key[1],
        "engineering": {
            "status": "not-yet-reported",
            "freshness": "not assessed",
            "as_of": None,
            "records": [],
        },
        "historical_reports": [],
    }
    if data is None:
        return view
    checked = validate_baseline(data, package=package, package_set=package_set)
    current = [
        item
        for item in checked["records"]
        if (item["rp_id"].casefold(), item["rp_revision"]) == current_key
    ]
    historical = [
        item
        for item in checked["records"]
        if (item["rp_id"].casefold(), item["rp_revision"]) != current_key
    ]
    if current:
        view["engineering"]["status"] = (
            current[0]["status"] if len(current) == 1 else "reported"
        )
        view["engineering"]["as_of"] = (
            current[0]["as_of"] if len(current) == 1 else None
        )
        view["engineering"]["records"] = copy.deepcopy(current)
    if historical:
        view["historical_reports"].append(
            {
                "schema": checked["schema"],
                "baseline_id": checked["baseline_id"],
                "supersedes": checked["supersedes"],
                "records": copy.deepcopy(historical),
            }
        )
    return view
