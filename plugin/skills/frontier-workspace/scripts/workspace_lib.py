# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Offline Workspace validation and detached internal proposals; no host operations."""
import argparse
import contextlib
import copy
import datetime as dt
import hashlib
import json
import math
import os
import re
import stat
import tempfile
import unicodedata
import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, TypeAlias, TypedDict, Union, cast

JsonValue: TypeAlias = Union[
    None, bool, int, float, str, list["JsonValue"], dict[str, "JsonValue"]
]


class Identity(TypedDict):
    customer: str
    slug: str
    engagement_id: str
    root: str


class Areas(TypedDict):
    golden_source: str
    outcomes: str
    internal_outcome: str


class EngineRoomReference(TypedDict):
    kind: Literal["engine-room-reference"]
    identity: Identity
    locator: str
    record_reference: str
    status: Literal["unverified"]


class Pagination(TypedDict):
    state: Literal["complete", "partial"]
    pages_received: int
    pages_expected: int | None
    next_token: str | None


class ListingItem(TypedDict):
    path: str
    kind: Literal["file", "folder"]
    permission_state: Literal["known", "unavailable"]
    classification: str | None
    source_refs: list[str]


class ListingSnapshot(TypedDict):
    schema: Literal["frontier-workspace/1.0"]
    kind: Literal["listing"]
    identity: Identity
    observed_on: str
    recursive: bool
    pagination: Pagination
    permission_state: Literal["known", "unavailable"]
    areas: Areas
    items: list[ListingItem]


class InputHashes(TypedDict):
    listing: str | None
    record: str | None


class Operation(TypedDict):
    path: str
    state: Literal["present", "propose-empty"]
    owner: str | None
    owner_review: Literal["required"]
    rationale: str


class WorkspacePlan(TypedDict):
    schema: Literal["frontier-workspace/1.0"]
    kind: Literal["plan"]
    status: Literal["plan-only"]
    audience: Literal["internal"]
    identity: Identity
    as_of: str
    observed_on: str
    input_sha256: InputHashes
    areas: Areas
    operations: list[Operation]
    listing_items: int


class Finding(TypedDict):
    code: str
    severity: Literal["info", "unknown", "error"]
    field: str
    message: str


class Counts(TypedDict):
    items: int | None
    proposals: int | None


class WorkspaceReport(TypedDict):
    schema: Literal["frontier-workspace/1.0"]
    kind: Literal["report"]
    mode: Literal["plan", "check"]
    status: Literal["ok", "unknown", "error", "plan-only", "publication-incomplete"]
    audience: Literal["internal"]
    as_of: str | None
    input_sha256: InputHashes
    counts: Counts
    findings: list[Finding]
    outputs: list[str]
    remote_status: Literal["not-performed"]
    engine_room_status: Literal["unverified"]


class OutcomeIndex(TypedDict):
    schema: Literal["frontier-workspace/1.0"]
    kind: Literal["outcome-index"]
    audience: Literal["internal"]
    identity: Identity
    as_of: str
    root: str
    items: list[ListingItem]


@dataclass(frozen=True)
class Request:
    identity: Identity
    as_of: dt.date
    max_age_days: int
    expected_listing_sha256: str
    expected_record_sha256: str
    workspace_url: str | None
    engine_room: EngineRoomReference


@dataclass(frozen=True)
class Paths:
    listing: Path
    record: Path
    out: Path | None
    private_out: Path | None


class WorkspaceError(ValueError):
    def __init__(self, code: str, field: str) -> None:
        self.code = code
        self.field = field
        super().__init__(code)


SCHEMA = "frontier-workspace/1.0"
AREA_KEYS = ("golden_source", "outcomes", "internal_outcome")
REVIEW_NAMES = (
    "plan.json", "outcome-index.json", "kit/README.md",
    "kit/owner-review.md", "instructions.md", "report.json",
)
PRIVATE_NAMES = ("engagement.proposed.json",)
MESSAGES = {
    "INVALID_JSON": "Supply a valid UTF-8 JSON object without duplicate keys or nonfinite values.",
    "INVALID_FIELD": "Correct the explicitly supplied field and its type.",
    "UNSAFE_PATH": "Supply an exact safe path without traversal, links or reserved names.",
    "PATH_ALIAS": "Use unique exact path spellings, without portable case aliases.",
    "IDENTITY_CONFLICT": "Resolve the engagement identity conflict before planning.",
    "ENGINE_ROOM_LOCATION": "Keep the private engine reference separate from the project.",
    "AREA_CONFLICT": "Review the actual area mapping; no folder migration is performed.",
    "AREA_PARENT": "Supply existing parents or the explicitly proposed outcomes root.",
    "STALE_INPUT": "Obtain and review the current input bytes and their expected hashes.",
    "STALE_LISTING": "Supply a listing within the explicitly chosen freshness bound.",
    "INCOMPLETE_LISTING": "Complete the recursive paginated project listing; absence is unknown.",
    "PERMISSIONS_UNKNOWN": "Resolve unavailable listing permissions; absence is unknown.",
    "OWNER_REVIEW_REQUIRED": "A person must review proposals and actual host capabilities.",
    "OUTPUT_EXISTS": "Choose new destinations; existing and partial outputs are not overwritten.",
    "INPUT_OUTPUT_OVERLAP": "Keep inputs, review outputs and private outputs separate.",
    "IO_UNAVAILABLE": "The local regular-file operation is unavailable; no host action occurred.",
    "PUBLICATION_INCOMPLETE": "Inspect the reserved partial destinations; no completion receipt exists.",
}


def require(ok: bool, code: str, field: str) -> None:
    if not ok:
        raise WorkspaceError(code, field)


def text(value: object, field: str) -> str:
    require(isinstance(value, str), "INVALID_FIELD", field)
    value = cast(str, value)
    require(bool(value) and value == value.strip() and len(value) <= 4096
            and all(ord(c) >= 32 and ord(c) != 127 for c in value),
            "INVALID_FIELD", field)
    return value


def obj(value: object, field: str) -> dict:
    require(isinstance(value, dict), "INVALID_FIELD", field)
    return cast(dict, value)


def json_value(value: object) -> None:
    """Reject Python-only containers/keys rather than silently coercing them."""
    if value is None or type(value) in (bool, int, float, str):
        return
    if isinstance(value, list):
        for item in value:
            json_value(item)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise TypeError("JSON object keys must be strings")
            json_value(item)
        return
    raise TypeError("Value is not JSON data")


def json_bytes(value: object) -> bytes:
    json_value(value)
    return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                       indent=2, allow_nan=False) + "\n").encode("utf-8")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def relative_path(value: object, field: str) -> str:
    value = text(value, field)
    parts = value.split("/")
    reserved = {"CON", "PRN", "AUX", "NUL",
                *(f"COM{i}" for i in range(1, 10)),
                *(f"LPT{i}" for i in range(1, 10))}
    require(unicodedata.normalize("NFC", value) == value
            and not any(c in value for c in '\\:<>"|?*')
            and all(p and p not in {".", ".."} and not p.endswith((".", " "))
                    and p.split(".")[0].upper() not in reserved for p in parts),
            "UNSAFE_PATH", field)
    return value


def safe_local(path: Path) -> Path:
    require(".." not in path.parts, "UNSAFE_PATH", "paths")
    require(not path.drive or path.is_absolute(), "UNSAFE_PATH", "paths")
    path = path.absolute()
    for entry in (*reversed(path.parents), path):
        if entry.name:
            relative_path(entry.name, "paths")
            if entry.parent.is_dir():
                names = {p.name for p in entry.parent.iterdir()}
                require(entry.name in names or not any(
                    name.casefold() == entry.name.casefold() for name in names),
                    "PATH_ALIAS", "paths")
        try:
            info = entry.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode)
                and not getattr(info, "st_file_attributes", 0) & 0x400,
                "UNSAFE_PATH", "paths")
        if entry != path:
            require(stat.S_ISDIR(info.st_mode), "UNSAFE_PATH", "paths")
    return path


def read_regular(path: Path) -> bytes:
    path = safe_local(path)
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_size <= 1048576,
            "UNSAFE_PATH", "inputs")
    with path.open("rb") as stream:
        data = stream.read(1048577)
    require(len(data) <= 1048576, "INVALID_FIELD", "inputs")
    return data


def verify_staged(path: Path, intended: bytes) -> None:
    path = safe_local(path)
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            "UNSAFE_PATH", "staging")
    require(info.st_size == len(intended), "IO_UNAVAILABLE", "staging")
    with path.open("rb") as stream:
        require(stream.read(len(intended) + 1) == intended,
                "IO_UNAVAILABLE", "staging")


def read_object(data: bytes, field: str) -> dict[str, JsonValue]:
    def pairs(rows):
        result = {}
        for key, value in rows:
            require(key not in result, "INVALID_JSON", field)
            result[key] = value
        return result

    def nonfinite(_value):
        raise WorkspaceError("INVALID_JSON", field)

    def finite_float(value):
        number = float(value)
        require(math.isfinite(number), "INVALID_JSON", field)
        return number

    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=pairs,
                           parse_constant=nonfinite, parse_float=finite_float)
        require(isinstance(value, dict), "INVALID_JSON", field)
        # Validate Unicode throughout unknown nested fields, not just owned keys.
        json_bytes(value)
        # Reject input nesting that cannot safely survive the detached proposal merge.
        value = copy.deepcopy(value)
    except (UnicodeError, ValueError, RecursionError) as error:
        raise WorkspaceError("INVALID_JSON", field) from error
    return cast(dict[str, JsonValue], value)


def iso_date(value: object, field: str) -> dt.date:
    value = text(value, field)
    try:
        day = dt.date.fromisoformat(value)
    except ValueError as error:
        raise WorkspaceError("INVALID_FIELD", field) from error
    require(day.isoformat() == value, "INVALID_FIELD", field)
    return day


def digest(value: object, field: str) -> str:
    value = text(value, field)
    require(re.fullmatch(r"[0-9a-f]{64}", value) is not None, "INVALID_FIELD", field)
    return value


def identity_value(value: object) -> Identity:
    value = obj(value, "identity")
    require(set(value) == {"customer", "slug", "engagement_id", "root"},
            "INVALID_FIELD", "identity")
    for key in ("customer", "slug", "engagement_id"):
        text(value[key], "identity." + key)
    for key in ("slug", "engagement_id"):
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value[key]) is not None,
                "INVALID_FIELD", "identity." + key)
    relative_path(value["root"], "identity.root")
    return cast(Identity, copy.deepcopy(value))


def areas_value(value: object) -> Areas:
    value = obj(value, "listing.areas")
    require(set(value) == set(AREA_KEYS), "INVALID_FIELD", "listing.areas")
    for key in AREA_KEYS:
        relative_path(value[key], "listing.areas." + key)
    require(len({value[k].casefold() for k in AREA_KEYS}) == 3,
            "PATH_ALIAS", "listing.areas")
    source, outcome, internal = (value[k] for k in AREA_KEYS)
    require(internal.startswith(outcome + "/"), "AREA_CONFLICT", "listing.areas")
    source, outcome = source.casefold(), outcome.casefold()
    require(not (source == outcome or source.startswith(outcome + "/")
                 or outcome.startswith(source + "/")), "AREA_CONFLICT", "listing.areas")
    return cast(Areas, copy.deepcopy(value))


def normalise_listing(raw: dict[str, JsonValue]) -> ListingSnapshot:
    raw = obj(raw, "listing")
    require(set(raw) == {"schema", "kind", "identity", "observed_on", "recursive",
                         "pagination", "permission_state", "areas", "items"},
            "INVALID_FIELD", "listing")
    require(raw["schema"] == SCHEMA and raw["kind"] == "listing",
            "INVALID_FIELD", "listing")
    identity_value(raw["identity"])
    iso_date(raw["observed_on"], "listing.observed_on")
    areas_value(raw["areas"])
    require(type(raw["recursive"]) is bool, "INVALID_FIELD", "listing.recursive")
    require(isinstance(raw["permission_state"], str)
            and raw["permission_state"] in {"known", "unavailable"},
            "INVALID_FIELD", "listing.permission_state")
    pages = obj(raw["pagination"], "listing.pagination")
    require(set(pages) == {"state", "pages_received", "pages_expected", "next_token"},
            "INVALID_FIELD", "listing.pagination")
    require(isinstance(pages["state"], str) and pages["state"] in {"complete", "partial"}
            and type(pages["pages_received"]) is int and pages["pages_received"] >= 1,
            "INVALID_FIELD", "listing.pagination")
    expected = pages["pages_expected"]
    require(expected is None or type(expected) is int and expected >= pages["pages_received"],
            "INVALID_FIELD", "listing.pagination")
    if pages["next_token"] is not None:
        text(pages["next_token"], "listing.pagination.next_token")
    if pages["state"] == "complete":
        require(expected == pages["pages_received"] and pages["next_token"] is None,
                "INVALID_FIELD", "listing.pagination")
    require(isinstance(raw["items"], list) and len(raw["items"]) <= 10000,
            "INVALID_FIELD", "listing.items")
    paths = {}
    folded = set()
    spellings = {}
    for item in raw["items"]:
        item = obj(item, "listing.items")
        require(set(item) == {"path", "kind", "permission_state", "classification", "source_refs"},
                "INVALID_FIELD", "listing.items")
        path = relative_path(item["path"], "listing.items.path")
        require(path.casefold() not in folded, "PATH_ALIAS", "listing.items.path")
        folded.add(path.casefold())
        parts = path.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            require(spellings.get(prefix.casefold(), prefix) == prefix,
                    "PATH_ALIAS", "listing.items.path")
            spellings[prefix.casefold()] = prefix
        require(isinstance(item["kind"], str) and item["kind"] in {"file", "folder"}
                and isinstance(item["permission_state"], str)
                and item["permission_state"] in {"known", "unavailable"},
                "INVALID_FIELD", "listing.items")
        if item["classification"] is not None:
            text(item["classification"], "listing.items.classification")
        require(isinstance(item["source_refs"], list), "INVALID_FIELD", "listing.items.source_refs")
        for ref in item["source_refs"]:
            text(ref, "listing.items.source_refs")
        paths[path] = item["kind"]
    for path in paths:
        parts = path.split("/")
        for i in range(1, len(parts)):
            parent = "/".join(parts[:i])
            require(parent not in paths or paths[parent] == "folder",
                    "UNSAFE_PATH", "listing.items.path")
            require(parent.casefold() not in folded or parent in paths,
                    "PATH_ALIAS", "listing.items.path")
    return cast(ListingSnapshot, copy.deepcopy(raw))


def read_engine_reference(record: dict[str, JsonValue], identity: Identity) -> EngineRoomReference:
    engine = obj(record.get("engine_room"), "record.engine_room")
    require(engine.get("kind") == "engine-room-reference"
            and engine.get("status") == "unverified", "INVALID_FIELD", "record.engine_room")
    require(identity_value(engine.get("identity")) == identity,
            "IDENTITY_CONFLICT", "record.engine_room.identity")
    locator = text(engine.get("locator"), "record.engine_room.locator")
    text(engine.get("record_reference"), "record.engine_room.record_reference")
    project_key = identity["root"].casefold()
    locator_key = locator.replace("\\", "/").casefold()
    require(not (locator_key == project_key or locator_key.startswith(project_key + "/")
                 or project_key.startswith(locator_key + "/")),
            "ENGINE_ROOM_LOCATION", "record.engine_room.locator")
    return cast(EngineRoomReference, copy.deepcopy(engine))


def validate_url(value: str | None) -> None:
    if value is None:
        return
    value = text(value, "workspace_url")
    try:
        url = urllib.parse.urlsplit(value)
        port = url.port
    except ValueError as error:
        raise WorkspaceError("INVALID_FIELD", "workspace_url") from error
    require(url.scheme == "https" and bool(url.hostname)
            and url.username is None and url.password is None and not any(c.isspace() for c in value)
            and (port is None or 1 <= port <= 65535), "INVALID_FIELD", "workspace_url")


def finding(code: str, field: str, severity: str = "error") -> Finding:
    return cast(Finding, {"code": code, "field": field, "severity": severity,
                          "message": MESSAGES[code]})


def report(mode: str, status: str, request: Request | None,
           findings: list[Finding], counts: Counts | None = None) -> WorkspaceReport:
    return cast(WorkspaceReport, {
        "schema": SCHEMA, "kind": "report", "mode": mode, "status": status,
        "audience": "internal", "as_of": request.as_of.isoformat() if request else None,
        "input_sha256": {"listing": request.expected_listing_sha256 if request else None,
                         "record": request.expected_record_sha256 if request else None},
        "counts": counts if counts is not None else {"items": None, "proposals": None},
        "findings": findings, "outputs": [], "remote_status": "not-performed",
        "engine_room_status": "unverified",
    })


def guard_fields(existing: dict, expected: dict, code: str, field: str) -> None:
    for key, value in expected.items():
        if key in existing:
            require(existing[key] == value, code, field + "." + key)


def nested(record: dict, key: str) -> dict:
    return obj(record[key], "record." + key) if key in record else {}


def validate_record(record: dict[str, JsonValue], request: Request, areas: Areas) -> None:
    record = obj(record, "record")
    identity = identity_value(request.identity)
    require(record.get("customer") == identity["customer"]
            and record.get("slug") == identity["slug"], "IDENTITY_CONFLICT", "record")
    require(read_engine_reference(record, identity) == request.engine_room,
            "IDENTITY_CONFLICT", "record.engine_room")
    guard_fields(nested(record, "engagement"),
                 {"id": identity["engagement_id"], "customer": identity["customer"],
                  "slug": identity["slug"], "root": identity["root"]},
                 "IDENTITY_CONFLICT", "record.engagement")
    guard_fields(nested(record, "folders"), dict(areas), "AREA_CONFLICT", "record.folders")
    workspace = nested(record, "workspace")
    guard_fields(workspace, {"schema": SCHEMA, "engagement_id": identity["engagement_id"],
                             "root": identity["root"]},
                 "IDENTITY_CONFLICT", "record.workspace")
    if "link" in workspace:
        require(workspace["link"] is None or isinstance(workspace["link"], str),
                "INVALID_FIELD", "record.workspace.link")
    if "proposal" in workspace:
        proposal = obj(workspace["proposal"], "record.workspace.proposal")
        guard_fields(proposal, {"schema": SCHEMA}, "IDENTITY_CONFLICT", "record.workspace.proposal")
        if "input_sha256" in proposal:
            obj(proposal["input_sha256"], "record.workspace.proposal.input_sha256")
    validate_url(request.workspace_url)


def area_operations(listing: ListingSnapshot, *, complete: bool = True) -> list[Operation]:
    paths = {item["path"]: item["kind"] for item in listing["items"]}
    prefixes = {}
    for listed in paths:
        parts = listed.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            prefixes[prefix.casefold()] = prefix
    for key in AREA_KEYS:
        parts = listing["areas"][key].split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            require(prefixes.get(prefix.casefold(), prefix) == prefix,
                    "PATH_ALIAS", "listing.areas." + key)
    planned = set(listing["areas"].values())
    result = []
    for key in AREA_KEYS:
        path = listing["areas"][key]
        parts = path.split("/")
        require(path not in paths or paths[path] == "folder",
                "AREA_CONFLICT", "listing.areas." + key)
        for i in range(1, len(parts)):
            parent = "/".join(parts[:i])
            require(parent not in paths or paths[parent] == "folder",
                    "AREA_CONFLICT", "listing.areas." + key)
            if complete:
                require(paths.get(parent) == "folder" or parent in planned,
                        "AREA_PARENT", "listing.areas." + key)
        if complete:
            result.append(cast(Operation, {
                "path": path, "state": "present" if path in paths else "propose-empty",
                "owner": None, "owner_review": "required",
                "rationale": "Preserve existing area; propose only an empty missing skeleton for review.",
            }))
    return result


def check_snapshot(listing: ListingSnapshot, record: dict[str, JsonValue],
                   request: Request) -> WorkspaceReport:
    try:
        listing = normalise_listing(cast(dict[str, JsonValue], listing))
        require(identity_value(listing["identity"]) == identity_value(request.identity),
                "IDENTITY_CONFLICT", "listing.identity")
        require(type(request.max_age_days) is int and request.max_age_days >= 0,
                "INVALID_FIELD", "max_age_days")
        digest(request.expected_listing_sha256, "expected_listing_sha256")
        digest(request.expected_record_sha256, "expected_record_sha256")
        observed = iso_date(listing["observed_on"], "listing.observed_on")
        require(0 <= (request.as_of - observed).days <= request.max_age_days,
                "STALE_LISTING", "listing.observed_on")
        validate_record(record, request, listing["areas"])
        unknown = []
        if not listing["recursive"] or listing["pagination"]["state"] != "complete":
            unknown.append(finding("INCOMPLETE_LISTING", "listing.pagination", "unknown"))
        if listing["permission_state"] != "known" or any(
                item["permission_state"] != "known" for item in listing["items"]):
            unknown.append(finding("PERMISSIONS_UNKNOWN", "listing.permission_state", "unknown"))
        operations = area_operations(listing, complete=not unknown)
        if unknown:
            return report("check", "unknown", request, unknown)
        return report("check", "ok", request,
                      [finding("OWNER_REVIEW_REQUIRED", "operations", "info")],
                      {"items": len(listing["items"]),
                       "proposals": sum(op["state"] == "propose-empty" for op in operations)})
    except WorkspaceError as error:
        return report("check", "error", request, [finding(error.code, error.field)])


def merge_record(record: dict[str, JsonValue], plan: WorkspacePlan,
                 workspace_url: str | None) -> dict[str, JsonValue]:
    identity = plan["identity"]
    request = Request(identity, iso_date(plan["as_of"], "plan.as_of"), 0,
                      digest(plan["input_sha256"]["listing"], "plan.input_sha256"),
                      digest(plan["input_sha256"]["record"], "plan.input_sha256"),
                      workspace_url, read_engine_reference(record, identity))
    validate_record(record, request, plan["areas"])
    merged = copy.deepcopy(record)
    engagement = copy.deepcopy(nested(record, "engagement"))
    engagement.update(id=identity["engagement_id"], customer=identity["customer"],
                      slug=identity["slug"], root=identity["root"])
    folders = copy.deepcopy(nested(record, "folders"))
    folders.update(copy.deepcopy(plan["areas"]))
    workspace = copy.deepcopy(nested(record, "workspace"))
    workspace.update(schema=SCHEMA, engagement_id=identity["engagement_id"], root=identity["root"])
    if workspace_url is not None:
        workspace["link"] = workspace_url
    proposal = copy.deepcopy(obj(workspace["proposal"], "record.workspace.proposal")
                             if "proposal" in workspace else {})
    input_hashes = copy.deepcopy(obj(proposal["input_sha256"],
                                    "record.workspace.proposal.input_sha256")
                                if "input_sha256" in proposal else {})
    input_hashes.update(listing=plan["input_sha256"]["listing"],
                        record=plan["input_sha256"]["record"])
    proposal.update(schema=SCHEMA, status="plan-only", as_of=plan["as_of"],
                    input_sha256=input_hashes,
                    operations=copy.deepcopy(plan["operations"]))
    workspace["proposal"] = proposal
    merged.update(engagement=engagement, folders=folders, workspace=workspace)
    return merged


def propose(listing: ListingSnapshot, record: dict[str, JsonValue],
            request: Request) -> tuple[WorkspacePlan, dict[str, JsonValue], OutcomeIndex]:
    checked = check_snapshot(listing, record, request)
    if checked["status"] != "ok":
        problem = checked["findings"][0]
        raise WorkspaceError(problem["code"], problem["field"])
    plan = cast(WorkspacePlan, {
        "schema": SCHEMA, "kind": "plan", "status": "plan-only", "audience": "internal",
        "identity": copy.deepcopy(request.identity), "as_of": request.as_of.isoformat(),
        "observed_on": listing["observed_on"], "input_sha256": copy.deepcopy(checked["input_sha256"]),
        "areas": copy.deepcopy(listing["areas"]), "operations": area_operations(listing),
        "listing_items": len(listing["items"]),
    })
    index = cast(OutcomeIndex, {
        "schema": SCHEMA, "kind": "outcome-index", "audience": "internal",
        "identity": copy.deepcopy(request.identity), "as_of": plan["as_of"],
        "root": listing["areas"]["outcomes"],
        "items": [copy.deepcopy(item) for item in listing["items"]
                  if item["path"].startswith(listing["areas"]["outcomes"] + "/")],
    })
    return plan, merge_record(record, plan, request.workspace_url), index


def render_files(plan: WorkspacePlan, merged: dict[str, JsonValue],
                 index: OutcomeIndex) -> tuple[dict[str, bytes], dict[str, bytes]]:
    completion = cast(WorkspaceReport, {
        "schema": SCHEMA, "kind": "report", "mode": "plan", "status": "plan-only",
        "audience": "internal", "as_of": plan["as_of"],
        "input_sha256": copy.deepcopy(plan["input_sha256"]),
        "counts": {"items": plan["listing_items"],
                   "proposals": sum(op["state"] == "propose-empty" for op in plan["operations"])},
        "findings": [finding("OWNER_REVIEW_REQUIRED", "operations", "info")],
        "outputs": list(REVIEW_NAMES), "remote_status": "not-performed",
        "engine_room_status": "unverified",
    })
    review = {
        "plan.json": json_bytes(plan),
        "outcome-index.json": json_bytes(index),
        "kit/README.md": (
            "# Workspace review kit\n\nInternal planning artefacts only. No remote workspace "
            "or Cowork project was created. Internal outcome twins are not the private engine room.\n"
        ).encode("utf-8"),
        "kit/owner-review.md": (
            "# Owner review\n\nReview the explicit project paths and proposed empty skeletons. "
            "Preserve source names, classifications, permissions, outcomes and README files. "
            "All owners remain unresolved until a person supplies actual evidence.\n"
        ).encode("utf-8"),
        "instructions.md": (
            "# Conditional host hand-off\n\nInspect plan.json and the outcome index. "
            "Use only actually available authorised host UI/manual capabilities after review. "
            "Project folders, collaboration workspace, personal Cowork project and private engine "
            "record are four separate places. No creation SDK or tenant availability is assumed. "
            "Sharing can affect referenced-file access; individual chats remain private. "
            "Do not share the private record proposal. Customer-facing derivatives still require "
            "the existing fresh-destination audience projection and actual content/IP review.\n"
        ).encode("utf-8"),
        "report.json": json_bytes(completion),
    }
    return review, {"engagement.proposed.json": json_bytes(merged)}


def check_input_bytes(paths: Paths, request: Request) -> None:
    require(sha256(read_regular(paths.listing)) == request.expected_listing_sha256
            and sha256(read_regular(paths.record)) == request.expected_record_sha256,
            "STALE_INPUT", "inputs")


def path_key(path: Path) -> list[str]:
    return [part.casefold() for part in path.parts]


def overlaps(left: Path, right: Path) -> bool:
    a, b = path_key(left), path_key(right)
    return a[:len(b)] == b or b[:len(a)] == a


def publication_paths(paths: Paths) -> tuple[Path, Path]:
    require(paths.out is not None and paths.private_out is not None,
            "INVALID_FIELD", "outputs")
    review, private = safe_local(cast(Path, paths.out)), safe_local(cast(Path, paths.private_out))
    inputs = (safe_local(paths.listing), safe_local(paths.record))
    require(inputs[0] != inputs[1] and path_key(inputs[0]) != path_key(inputs[1]),
            "PATH_ALIAS", "inputs")
    require(not overlaps(review, private)
            and not any(overlaps(target, source) for target in (review, private) for source in inputs),
            "INPUT_OUTPUT_OVERLAP", "outputs")
    for target in (review, private):
        require(not target.exists(), "OUTPUT_EXISTS", "outputs")
        require(target.parent.is_dir(), "IO_UNAVAILABLE", "outputs.parent")
    return review, private


def publish_new(paths: Paths, request: Request,
                files: tuple[dict[str, bytes], dict[str, bytes]]) -> None:
    check_input_bytes(paths, request)
    review, private = publication_paths(paths)
    require(set(files[0]) == set(REVIEW_NAMES) and set(files[1]) == set(PRIVATE_NAMES),
            "INVALID_FIELD", "outputs.inventory")
    for file_map in files:
        for name, data in file_map.items():
            relative_path(name, "outputs.inventory")
            require(isinstance(data, bytes), "INVALID_FIELD", "outputs.bytes")
    reserved = False
    receipt_written = False
    try:
        with contextlib.ExitStack() as stack:
            review_stage = Path(stack.enter_context(tempfile.TemporaryDirectory(
                dir=review.parent, prefix=".workspace-review-")))
            private_stage = Path(stack.enter_context(tempfile.TemporaryDirectory(
                dir=private.parent, prefix=".workspace-private-")))
            for stage, payload in ((review_stage, files[0]), (private_stage, files[1])):
                for name, data in payload.items():
                    target = stage / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with target.open("xb") as stream:
                        stream.write(data)
                    verify_staged(target, data)
            check_input_bytes(paths, request)
            safe_local(private).mkdir()
            reserved = True
            safe_local(review).mkdir()
            (review / "kit").mkdir()
            for name in PRIVATE_NAMES:
                safe_local(private / name)
                os.link(private_stage / name, private / name, follow_symlinks=False)
            for name in REVIEW_NAMES:
                safe_local(review / name)
                os.link(review_stage / name, review / name, follow_symlinks=False)
                if name == "report.json":
                    receipt_written = True
    except OSError as error:
        code = "PUBLICATION_INCOMPLETE" if reserved and not receipt_written else "IO_UNAVAILABLE"
        raise WorkspaceError(code, "outputs") from error
    except WorkspaceError as error:
        if reserved:
            raise WorkspaceError("PUBLICATION_INCOMPLETE", "outputs") from error
        raise


class WorkspaceParser(argparse.ArgumentParser):
    def error(self, _message: str) -> None:
        raise WorkspaceError("INVALID_FIELD", "arguments")


def parser(mode: Literal["plan", "check"]) -> argparse.ArgumentParser:
    result = WorkspaceParser(description="Offline Workspace proposals/checks; no remote operations.",
                             allow_abbrev=False)
    for flag in ("listing", "engagement", "customer", "slug", "engagement-id",
                 "root", "as-of", "max-age-days", "expected-listing-sha256",
                 "expected-record-sha256"):
        result.add_argument("--" + flag, required=True)
    if mode == "plan":
        result.add_argument("--out-dir", required=True)
        result.add_argument("--private-out-dir", required=True)
        result.add_argument("--workspace-url")
    return result


def run_cli(mode: Literal["plan", "check"], argv: list[str] | None) -> int:
    request = None
    try:
        args = parser(mode).parse_args(argv)
        identity = identity_value({
            "customer": args.customer, "slug": args.slug,
            "engagement_id": args.engagement_id, "root": args.root,
        })
        age = text(args.max_age_days, "max_age_days")
        require(re.fullmatch(r"0|[1-9][0-9]*", age) is not None,
                "INVALID_FIELD", "max_age_days")
        paths = Paths(Path(args.listing), Path(args.engagement),
                      Path(args.out_dir) if mode == "plan" else None,
                      Path(args.private_out_dir) if mode == "plan" else None)
        listing_bytes = read_regular(paths.listing)
        record_bytes = read_regular(paths.record)
        expected_listing = digest(args.expected_listing_sha256, "expected_listing_sha256")
        expected_record = digest(args.expected_record_sha256, "expected_record_sha256")
        require(sha256(listing_bytes) == expected_listing and sha256(record_bytes) == expected_record,
                "STALE_INPUT", "inputs")
        record = read_object(record_bytes, "record")
        request = Request(identity, iso_date(args.as_of, "as_of"), int(age),
                          expected_listing, expected_record,
                          args.workspace_url if mode == "plan" else None,
                          read_engine_reference(record, identity))
        listing = normalise_listing(read_object(listing_bytes, "listing"))
        checked = check_snapshot(listing, record, request)
        checked["mode"] = mode
        if checked["status"] != "ok":
            print(json_bytes(checked).decode("utf-8"), end="")
            return 2
        if mode == "check":
            print(json_bytes(checked).decode("utf-8"), end="")
            return 0
        files = render_files(*propose(listing, record, request))
        publish_new(paths, request, files)
        print(files[0]["report.json"].decode("utf-8"), end="")
        return 0
    except WorkspaceError as error:
        status = "publication-incomplete" if error.code == "PUBLICATION_INCOMPLETE" else "error"
        print(json_bytes(report(mode, status, request, [finding(error.code, error.field)]))
              .decode("utf-8"), end="")
        return 1 if error.code in {"PUBLICATION_INCOMPLETE", "IO_UNAVAILABLE"} else 2
    except OSError:
        print(json_bytes(report(mode, "error", request,
                                [finding("IO_UNAVAILABLE", "inputs")])).decode("utf-8"), end="")
        return 1
