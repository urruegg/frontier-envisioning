# 1.13.0 — Exact test-first control-plane and Workspace plan

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-05 |
| Author | AI assistant; documentation-only test-first planning and parent self-review |
| Status | Draft exact plan; human approval/readiness pending, no production delegation authorised |
| Scope | Two bounded M work packages and parent integration on verified 1.12.2; requested target 1.13.0, no invented milestone/date |
| References | [Catalogue](README.md), [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [Actual design/subagent intent](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301), [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [Sprint](../sprints/SPRINT-017-control-plane-workspace.md), [AGENTS](../../AGENTS.md), [PRD/A.12/A.13](../prd.md), [Architecture/B.9](../solution-design.md), [ADRs](../adr/README.md), [UX1 plan](2026-12-03-user-experience-foundation-plan.md), [Wiki/reference predecessor plan](2026-12-05-wiki-skill-brandkit-plan.md), [Predecessor PR109](https://github.com/urruegg/frontier-envisioning/pull/109) |

> **For agentic workers:** REQUIRED: After explicit approval of this exact plan
> and human readiness evidence, use available Superpowers
> `superpowers:subagent-driven-development`, `superpowers:test-driven-development` and
> `superpowers:verification-before-completion`. Use `superpowers:brainstorming` and `superpowers:writing-plans`
> for material design/plan amendments. AGENTS section 3 is the fallback only
> if those skills are actually unavailable. Execution mode is already selected.
> Checkboxes describe future work, not permission to launch workers now.

## Approval and execution boundary

**Goal:** coherent offline desktop/mobile control planes plus safe, optional
Workspace plans/checks, with truthful version/package/source evidence.

**Architecture:** reuse the HTML renderer, UX1 model and protected review drawer;
three independently authored stdlib Workspace scripts; exact finite 1.13.0
policies and existing brandkit/raster/package/test mechanisms. No runtime SDK,
code generator, new per-version codemod/measurement tool or speculative adapter.

**Tech Stack:** Markdown/JSON, Python 3.11 stdlib/unittest, existing Node/happy-dom
and Playwright Chromium. Use the active harness's available Superpowers
brainstorming/writing-plans/subagent-driven skills; do not infer availability
from an installation-path guess. AGENTS fallback applies only if actually unavailable.
Subagent execution is already selected; do not ask the mode again.

The human-approved proposal digest is
`c8a8f98a34a9d66ac0ad01b1b7a5aec5b419022ba63d506908bcfb70976b1ce2`.
That receipt approves bounded design and source-publication intent for only
independently neutral technical material, **not this later exact plan**.
Parent must obtain explicit human approval against the exact reviewed plan
revision/digest and readiness evidence before any production delegation.
No Ready/approved labels or assignees are inferred; fetched issues have neither
protected label, no assignees and null milestones. No new blocking product
decision is introduced. Stop for missing evidence or a material new decision.

Planning writes **only nine Markdown files**: this plan, the linked idea/two
specs/sprint, and the four direct-child planning catalogues. No production,
version, template, asset, test, infra, protected or historical-record edits;
no Downloads reads/execution, GitHub mutation, staging, commit, push or workers.
The documentation author was instructed not to execute commands.
Docs/tests/gates/commit were **NOT RUN by that author** at the initial checkpoint.
The parent must validate the nine-file diff and strict docs before presenting
the plan for approval. Do not interpret document status as approval/readiness.

Base: `b397e96dbe8458a5892d497ff05c17aa9c52030b`, supplied verified 1.12.2
candidate, branch `feat/110-control-plane-workspace-1130`. PR109 is reported
open/unmerged. Stacked development is allowed; human predecessor merge is
required before 1.13.0 main/release hand-off. Preserve the separate original
dirty checkout and unrelated changes. Published 1.12.0 stays immutable/original
UX Preview. #8 is CLOSED. Closure does not prove routing migration; protected
reconciliation is separate human work, not a reopened issue or delegation
prerequisite. No controls change.

Supplied predecessor proof: native `9d36` L1 ALL GATES PASSED, 1,271 tests/
4,606 subtests, 22 qualified skips, 219 DOM; sequential L2 79. Final `b397`
CI [47509293189](https://github.com/urruegg/frontier-envisioning/actions/runs/47509293189)
passed L1/L2/IaC, 1,281/4,613/12 skips/219 DOM/79 browsers and CodeQL.
No repeat old full baseline is needed. New-feature whole gates are mandatory.

## Ownership and exact future file map

`@urruegg` is the accountable human owner of all paths. These are **future**
implementation assignments after Task 0, not workers launched now. Existing
harness/tool/model scopes stay unchanged; unsupported custom hand-offs use
the AGENTS method. Parent coordinates shared paths and serialises generation.
Do not have two implementers edit the same file.

| Owner | Exact paths and responsibility |
|---|---|
| frontier-builder, Workspace | New `plugin/skills/frontier-workspace/SKILL.md`, `scripts/workspace_lib.py`, `scripts/plan_workspace.py`, `scripts/check_workspace.py`, `references/workspace-contract.md`, `references/host-handoff.md`, `templates/workspace-standard.json`, `examples/caldova-listing.json`, `examples/caldova-engagement.json`; new `tests/unit/test_workspace.py`; extend `tools/selftest.py` |
| frontier-builder, finite version/reference | New `tests/unit/test_candidate_1130.py`, `tests/unit/test_demo_raster_1130.py`, `tests/fixtures/caldova-raster-1.13.0-inputs.json`; `tools/fe_lib.py`, `tools/check_repo.py`, `tools/build_package.py`, `tools/build_release.py`, `tools/skill_brandkit.py`, `tools/demo_raster.py`, `plugin/install/prepare_install.py`; extend `tests/unit/test_skill_brandkit.py`, `test_skill_maturity.py`, `test_cowork_install.py`, `test_user_experience.py`, `test_candidate_1122.py`, `test_wiki_108.py`, `test_docs_contract.py`, `tests/e2e/brandkit.spec.mjs` |
| frontier-renderer, UX | `src/renderer/template.js`, `src/renderer/template.css`, `tests/dom/user-experience.test.mjs`, `tests/e2e/user-experience.spec.mjs`; existing helpers stay, no unnecessary split helper files |
| Parent, version/generation | Sanctioned bump carriers: `plugin/.claude-plugin/plugin.json`, `plugin/package/manifest.json`, existing ten `plugin/skills/*/SKILL.md` version lines, `plugin/skills/frontier-blueprint/scripts/build_blueprint.py`, `plugin/README.md`, `CHANGELOG.md`; register Workspace after bump; regenerate `plugin/install/plugin-install.json` and `plugin/skills/frontier-blueprint/templates/frontier-blueprint-template.html` using tools |
| Parent, current guidance | `AGENTS.md` section 1 only, root `README.md`, `docs/README.md`, `plugin/README.md`, `CHANGELOG.md`; `plugin/skills/frontier-envisioning/SKILL.md`, `references/method.md`; UX `SKILL.md`, `references/user-experience-method.md`; `docs/getting-started.md`, `docs/starter-prompts.md`, `docs/prd.md`, `docs/solution-design.md`, these nine planning records |
| Eligible docs-agent prose, if supported | New `docs/wiki/skills/frontier-workspace.md`; current `docs/wiki/README.md`, `docs/wiki/skills/README.md`, `overview.md`, `installation.md`, `method.md`, `architecture-data.md`, `ux-identity.md`, `engineering.md`, `troubleshooting.md`, `skills/frontier-envisioning.md`, `skills/frontier-user-experience.md`; `docs/demo/README.md`, `docs/demo/user-experience.md`. Parent assigns single-file ownership before dispatch; no terminal/code/protected work for docs-agent |
| Parent, current assets | Existing producer regenerates `docs/brandkit/README.md`, `assets/README.md`, `manifest.json`, `fluent-license.txt`, `assets/frontier-*.svg`, `assets/frontier-*.png` (exact ten mapped names below); existing `docs-demo` refreshes `docs/demo/caldova-blueprint.html`, `manifest.json`, ten `docs/images/caldova/*.png`; actual UX capture copies to `docs/images/user-experience/{m365-copilot,teams-preview,react-control-plane,ios-iphone,ios-ipad}.png` and new `control-plane-compact.png`, `control-plane-actions.png`, `control-plane-role.png` |

Raster tests whose **current finite sets** may add 1.13.0 are exactly
`tests/unit/test_demo_raster.py`, `test_demo_raster_17.py`,
`test_demo_raster_19.py`, `test_demo_raster_110.py`,
`test_demo_raster_1101.py`, `test_demo_raster_111.py` (all under `tests/unit/`).
Only existing synthetic **negative 1.13.0 selectors** move to 1.13.1 in
`tests/unit/test_demo_raster_1120.py`, `test_candidate_1122.py` and any
verified negative tuple in the same listed policy tests. Keep 1.12.3 and other
unnamed-version refusal. Do not blanket-replace strings, old fixture hashes,
version-qualified fixtures or historical evidence.

No `releases/**`, `.github/hooks/**`, CODEOWNERS, licences at repository/plugin
roots, protected workflows, neutrality denylist, vendored skills, infra,
Identity producer/helpers/defaults/glyph library, old records or new tools/models.
Repair any touched current local links in place without moving/deleting history.

## Workspace contract

This is the implementable field/API contract for the new scripts. Types below
are complete Python 3.11 declarations, not executable downloaded input. Keep
these types and validators in **one** `workspace_lib.py`. No core/UX schema change.

```python
import argparse
import copy
import contextlib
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
```

Functions to implement, with exact signatures and responsibilities:

| Signature | Required result/algorithm |
|---|---|
| `json_bytes(value: object) -> bytes` | `json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + '\n'`, UTF-8; accepts the declared TypedDict/JSON shapes, rejects non-JSON values; strict duplicate-key/NaN rejection on input, never `default=str` |
| `sha256(data: bytes) -> str` | `hashlib.sha256(data).hexdigest()` |
| `relative_path(value: object, field: str) -> str` | Require nonempty NFC forward-slash relative path, no empty/dot/dotdot segments, colon/backslash/control/DEL/`<>"|?*`, trailing dot/space or Windows reserved device basenames; no decoding/normalisation/repair |
| `read_regular(path: Path) -> bytes` | Inspect every existing ancestor by lstat before resolving; reject symlink/reparse/nonregular, portable case alias and >1 MiB; bounded read; do not echo paths/raw errors |
| `read_object(data: bytes, field: str) -> dict[str, JsonValue]` | Strict UTF-8 JSON object, duplicate/NaN errors become `INVALID_JSON`; source data only |
| `normalise_listing(raw: dict[str, JsonValue]) -> ListingSnapshot` | Exact schema/kind/owned keys and real bool/int types; ISO date, all paths/identities/pagination/items validated; deep copy, order preserved; max 10,000 items; no duplicate/casefold alias, file parent or unsupported link kind |
| `check_snapshot(listing: ListingSnapshot, record: dict[str, JsonValue], request: Request) -> WorkspaceReport` | Validate identities, freshness, existing owned record shapes and area conflicts; complete recursive pages and all permissions known required for assessed counts; unknown never proves absence. No writes |
| `merge_record(record: dict[str, JsonValue], plan: WorkspacePlan, workspace_url: str | None) -> dict[str, JsonValue]` | Deep-copy merge below, no mutation or unknown-key loss |
| `propose(listing: ListingSnapshot, record: dict[str, JsonValue], request: Request) -> tuple[WorkspacePlan, dict[str, JsonValue], OutcomeIndex]` | Require check `ok`, build ordered three area operations, detached record and source-order index; no file/remote writes |
| `read_engine_reference(record: dict[str, JsonValue], identity: Identity) -> EngineRoomReference` | Validate explicit private record reference/identity; preserve it privately; status stays unverified, no project-listing existence inference |
| `render_files(plan: WorkspacePlan, merged: dict[str, JsonValue], index: OutcomeIndex) -> tuple[dict[str, bytes], dict[str, bytes]]` | Six review files plus one separate private proposed-record file; private reference never enters review files/stdout |
| `publish_new(paths: Paths, request: Request, files: tuple[dict[str, bytes], dict[str, bytes]]) -> None` | Preflight two distinct safe fresh targets, stage privately, rehash inputs, reserve exclusively, private record to private target only, review completion last. Partial failure explicit; caller/old outputs preserved |
| `parser(mode: Literal["plan", "check"]) -> argparse.ArgumentParser` | Shared exact argument definitions; reject unsupported flags and invalid values, no inferred dates/hash/identity |
| `run_cli(mode: Literal["plan", "check"], argv: list[str] | None) -> int` | Read/hash/validate/propose or read-only check; one JSON stdout report on all handled outcomes, safe static diagnostics; catch only `WorkspaceError`, JSON/UTF-8/expected I/O errors, not programmer bugs |

CLI wrappers are complete:

```python
# scripts/plan_workspace.py
import sys
from workspace_lib import run_cli

def main(argv: list[str] | None = None) -> int:
    return run_cli("plan", argv)

if __name__ == "__main__":
    sys.exit(main())
```

```python
# scripts/check_workspace.py
import sys
from workspace_lib import run_cli

def main(argv: list[str] | None = None) -> int:
    return run_cli("check", argv)

if __name__ == "__main__":
    sys.exit(main())
```

Both require `--listing`, `--engagement`, `--customer`, `--slug`,
`--engagement-id`, `--root`, `--as-of YYYY-MM-DD`, `--max-age-days N`,
`--expected-listing-sha256`, `--expected-record-sha256`.
Plan additionally requires `--out-dir` and `--private-out-dir` and optionally accepts
`--workspace-url`; check accepts neither output nor replacement-link flag.
No `--force`, network or customer-export flag. Freshness bound is an explicit
nonnegative integer, not a silent default. ISO dates must round-trip exactly.
Argument/data refusal exits 2 with report `error`; check unknown and plan
unknown exit 2 with `unknown` and no writes; I/O/publication failure exits 1
with `error`/`publication-incomplete`. Success exits 0: check `ok`, plan
`plan-only`. `remote_status` is always `not-performed`.

Complete field/merge rules:

- Identity strings are nonempty and exact; slug is canonical lowercase
  `[a-z0-9]+(?:-[a-z0-9]+)*`; engagement ID uses that same pattern.
  Root is a validated relative host identity, **not** a local folder to modify.
- Pagination complete requires integer pages_received ≥1, nonnull equal
  pages_expected, null next_token; malformed contradictory complete claims
  are errors. Partial/recursive false/unavailable permissions are unknown,
  counts both null, no missing-area proposals. Full empty listing with known
  permissions is distinguishable from unknown, but still grants no write.
- `observed_on` cannot be future or older than explicit max_age_days.
  Hash strings are lowercase 64 hex; mismatch is `STALE_INPUT`.
- Record requires exact top-level customer/slug. Preserve all root keys
  including phase/workshop_date/version/files/updated/provenance. Optional
  existing `engagement`, `folders`, `workspace` must be objects, not repaired
  strings/null. Nested `engagement.{id,customer,slug,root}` and
  `folders.{golden_source,outcomes,internal_outcome}` must agree when present.
  Add missing owned keys in the **proposal only**; preserve all unknown keys.
- `record.engine_room` is the explicit separate private host reference. Validate
  its identity/kind/status, nonempty locator/record_reference and separation
  from project root. Keep it unchanged in the private record proposal only.
  Unknown root/nested fields, including legacy `folders.engine_room`, remain
  private/preserved; never reinterpret them as internal outcome twins.
- `workspace.{schema,engagement_id,root}` agree if present; add them when absent.
  `workspace.link` is preserved when no explicit replacement is supplied.
  A supplied new link must have HTTPS scheme, hostname, no user/password/control
  or whitespace. Do not claim its tenant/host/permission authenticity.
  `workspace.proposal` is a deep merged object with owned
  `{schema,status,as_of,input_sha256,operations}` from the new plan;
  preserve unknown nested keys. Preserve any unrelated existing workspace
  status/collaboration/project/member/provenance fields; never mark them created.
- Three project area paths are explicit and distinct casefold. Internal outcome
  is strictly under outcomes; this parent relation is allowed. GoldenSource
  cannot overlap outcomes. Parents may be existing folders or the explicitly
  proposed outcomes root; no invented intermediate folders. Missing parents,
  existing area files and known different folder mappings are conflicts.
  Three operations in golden_source/outcomes/internal_outcome order: present or
  propose-empty; owner is null, owner_review required, static rationale.
  No source item operation, no renumber/move/delete/README replacement.
- Index root is the supplied outcomes area. Include unchanged listing items
  strictly under that prefix in original order, including README/classification/
  source_refs; do not copy original file contents or assert missing metrics.
- Review files: `plan.json`, `outcome-index.json`, `kit/README.md`,
  `kit/owner-review.md`, `instructions.md`, `report.json`.
  Separate private file: `engagement.proposed.json`. Report outputs lists only
  the six review files; engine_room_status is unverified, without locator,
  record-reference value or private destination path.
  counts items=validated listing length, proposals=propose-empty count.
  No self-hash/report timestamp/local absolute path. Unknown/error/incomplete
  stdout has outputs=[] and null assessed counts, never a success receipt.
- Standard template is data `{schema:"frontier-workspace/1.0",kind:"standard",
  areas:{golden_source:"GoldenSource",outcomes:"99",internal_outcome:"99/_internal"}}`.
  It is an illustrative proposal to review/copy into a snapshot, **not**
  silently loaded as layout authority by the CLI.

Static finding codes: `INVALID_JSON`, `INVALID_FIELD`, `UNSAFE_PATH`,
`PATH_ALIAS`, `IDENTITY_CONFLICT`, `AREA_CONFLICT`, `AREA_PARENT`,
`STALE_INPUT`, `STALE_LISTING`, `INCOMPLETE_LISTING`,
`PERMISSIONS_UNKNOWN`, `OWNER_REVIEW_REQUIRED`, `OUTPUT_EXISTS`,
`INPUT_OUTPUT_OVERLAP`, `IO_UNAVAILABLE`, `PUBLICATION_INCOMPLETE`.
Fields are static schema field names; messages are static corrective guidance,
not exception payload/URLs/person names. Unknown is not downgraded to pass.
No broad catches/empty defaults. Unexpected KeyError/TypeError propagate in
unit tests rather than being presented as successful plan/check results.

## Task 0 — Parent: evidence, worktree and isolated runtime

Each checkbox below is a small action; build/gates have honest longer runtimes.
Do not commit a half-finished bump/profile, dispatch before approval or alter
the preserved original worktree.

- [ ] Read real #110/#111/#112 and receipt; present this exact plan fingerprint,
  obtain separate explicit human plan approval and verify readiness. Record
  decision source/time/revision, owner and AC, separately from protected labels.
  Missing approval/access/blocking decision: stop.
- [ ] Verify branch/base ancestry/status and unrelated changes; confirm supplied
  predecessor proof rather than rerunning old full gates. Verify PR109 is still
  the human predecessor dependency before final main/release hand-off.
- [ ] Select the existing verified isolated Python 3.11 interpreter through the
  harness's local runtime configuration before this invocation. Keep its
  machine-specific bootstrap outside the repository. From the feature worktree,
  run these checks; a wrong interpreter fails rather than installing or guessing:

```powershell
Remove-Item Env:PYTHONHOME -ErrorAction SilentlyContinue
$env:PYTHONPATH = (Get-Location).Path
$env:PYTHONNOUSERSITE = "1"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location) "build\playwright-browsers"
$env:CI = "true"
python -B -c "import sys; assert sys.version_info[:2] == (3, 11); print(sys.version)"
if ($LASTEXITCODE -ne 0) { throw "Verified isolated Python 3.11 required" }
node --version
git branch --show-current
git merge-base --is-ancestor b397e96dbe8458a5892d497ff05c17aa9c52030b HEAD
if ($LASTEXITCODE -ne 0) { throw "Wrong base ancestry" }
git rev-parse HEAD
git status --short
Get-FileHash docs/plans/2026-12-05-control-plane-workspace-1130-plan.md -Algorithm SHA256
```

Expected: isolated 3.11, existing Node/cache, exact feature branch and approved
planning revision descendant of b397; no global 3.14 substitution. The
allowlist and branch cannot be command-verified by this author.
- [ ] Capture source/old fixture/asset file maps privately in ignored local
  evidence or memory. Keep actual file bytes, not normalised customer exports.
  Parent owns final gates/root guides/PR; assign builder then renderer disjoint
  slices, or sequential AGENTS fallback if custom agents unavailable. No mode
  selection or model/tool override. All remaining tasks require this gate.

## Task 1 — Builder: finite 1.13.0 tests RED (before bump)

**Create:** `tests/unit/test_candidate_1130.py`. Only tests are new code before
Task 2. Reuse existing synthetic installer fixture, not old ZIPs.

```python
import unittest
from tests.unit import test_cowork_install as fixture
from tests.unit._util import load

class Candidate1130(unittest.TestCase):
    names = (*fixture.CoworkInstall.names,
             "frontier-user-experience", "frontier-workspace")
    make_package = fixture.CoworkInstall.make_package
    write_json = fixture.CoworkInstall.write_json
    invoke = fixture.CoworkInstall.invoke

    def setUp(self):
        fixture.CoworkInstall.setUp(self)
        self.package = self.base / "candidate-1130"
        self.spec = self.make_package(self.package, version="1.13.0")
        for row in self.spec["skills"]:
            preview = row["name"] in {"frontier-agent-factory", "frontier-workspace"}
            optional = row["name"] in {
                "frontier-process", "frontier-agent-factory",
                "frontier-user-experience", "frontier-workspace",
            }
            row.update(maturity="preview" if preview else "ga",
                       optional=optional, requires_preview_ack=False)
            text = "---\nname: " + row["name"] + "\nmetadata:\n"
            text += '  version: "1.13.0"\n'
            text += "  maturity: " + row["maturity"] + "\n"
            text += '  optional: "' + str(optional).lower() + '"\n'
            text += '  requires_preview_ack: "false"\n---\nSynthetic skill.\n'
            path = self.package / row["folder"] / "SKILL.md"
            path.write_text(text, encoding="utf-8", newline="\n")
            row["files"] = self.installer.tree_hashes(path.parent)
        self.write_json(self.package / "install/plugin-install.json", self.spec)

    def test_exact_ten_eight_ga_two_preview_and_no_install_claim(self):
        shipped = frozenset("skills/" + name for name in self.names)
        self.assertEqual(self.installer.FINITE_SKILLS.get("1.13.0"),
                         (shipped, frozenset({"skills/frontier-finops"})))
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        self.assertEqual(len(result["skills"]), 10)
        self.assertEqual(sum(row["maturity"] == "ga" for row in result["skills"]), 8)
        self.assertEqual({row["name"] for row in result["skills"]
                          if row["maturity"] == "preview"},
                         {"frontier-agent-factory", "frontier-workspace"})
        self.assertEqual(result["copy_calls"], [])
        self.assertEqual(result["installation"], "not-verified")
        self.assertIn("Workspace is optional Preview", result["preview_notice"])

    def test_workspace_typed_tamper_and_future_refusal(self):
        old = self.spec["skills"][-1].copy()
        for key, value in (("maturity", "ga"), ("optional", False),
                           ("optional", 1), ("requires_preview_ack", True),
                           ("requires_preview_ack", 0)):
            with self.subTest(key=key, value=value):
                self.spec["skills"][-1] = dict(old, **{key: value})
                self.write_json(self.package / "install/plugin-install.json", self.spec)
                code, result = self.invoke()
                self.assertNotEqual(code, 0)
                self.assertEqual(result["copy_calls"], [])
        self.assertNotIn("1.13.1", self.installer.FINITE_SKILLS)
        self.assertTrue(self.installer.skill_inventory_errors(
            "1.13.1", list(self.installer.RELEASE_SKILLS_1122),
            list(self.installer.RELEASE_SKILLS_1122), source_tree=False))

class Maturity1130(unittest.TestCase):
    def test_named_ux_ga_and_workspace_preview_only(self):
        lib = load("tools/fe_lib.py")
        ga = {"maturity": "ga", "optional": True, "requires_preview_ack": False}
        preview = dict(ga, maturity="preview")
        for version in ("1.12.1", "1.12.2", "1.13.0"):
            self.assertEqual(lib.maturity_errors(
                "frontier-user-experience", dict(ga, version=version)), [])
        self.assertEqual(lib.maturity_errors(
            "frontier-user-experience", dict(preview, version="1.12.0")), [])
        self.assertTrue(lib.maturity_errors(
            "frontier-user-experience", dict(ga, version="1.13.1")))
        self.assertEqual(lib.maturity_errors(
            "frontier-workspace", dict(preview, version="1.13.0")), [])
        for version in ("1.12.0", "1.12.2", "1.13.1"):
            self.assertTrue(lib.maturity_errors(
                "frontier-workspace", dict(preview, version=version)))
        bundle = load("tools/build_release.py")
        self.assertIn("ten skills", bundle.skill_notice("1.13.0"))
        self.assertIn("eight GA", bundle.skill_notice("1.13.0"))
        self.assertIn("Workspace", bundle.skill_notice("1.13.0"))
        self.assertEqual(bundle.skill_notice("1.12.2"), bundle.SKILL_NOTICE_1121)
        self.assertEqual(bundle.skill_notice("1.12.0"), bundle.LEGACY_SKILL_NOTICE)
        self.assertEqual(bundle.skill_notice("1.13.1"), bundle.LEGACY_SKILL_NOTICE)
```

- [ ] Run `python -B -m unittest tests.unit.test_candidate_1130 -v`.
  Expected **actual RED**: missing named profile/Workspace guard/notice and
  missing 1.13.0 UX exception. Record failures; fixture must run, not syntax fail.
- [ ] Add two focused source/package mutations using
  `CandidatePolicy1122.test_1122_raw_quote_source_and_packager_budget_gate`
  as the existing method: new Workspace raw unquoted optional and a 21st
  recursive extra fail both repo/package before dist writes; root SKILL alone
  excluded. Keep old-method fixtures/version assertions. Run same command RED.

## Task 2 — Parent/builder: first bump and coherent finite working unit GREEN

**Exact modified files:** bump carriers/file map, installer, fe_lib,
check_repo, build_package, build_release; new Workspace SKILL/reference/template/
examples, not scripts yet. No direct generated edits.

- [ ] Run **`python tools/dev.py bump 1.13.0`**, no `--date`; inspect sanctioned
  version-only deltas before any further `plugin/` edit. Keep generated template
  and installer edits for the corresponding generators.
- [ ] Add exact installer profile:
  `RELEASE_SKILLS_1130 = RELEASE_SKILLS_1122 | frozenset({"skills/frontier-workspace"})`;
  `RETAINED_SOURCE_1130 = RETAINED_SOURCE_1122`;
  FINITE_SKILLS["1.13.0"] pairs them. Do not add 1.13.1.
- [ ] Add Workspace preview/optional/false-ack checks to installer (exclude it
  from GA-core branch), and shared `maturity_errors`; Workspace under another
  version is refused. UX GA exception is exactly
  `{"1.12.1","1.12.2","1.13.0"}` in shared and installer logic/notices.
  Add 1.13.0 to current quote/budget gate sets in check_repo/build_package.
  All other old sets/assertions remain.

Complete shared `tools/fe_lib.py` replacement (the installer mirrors these
same named conditions in its already-read per-row checks, not a new runtime):

```python
def maturity_errors(name: str, fields: dict) -> list[str]:
    errors = []
    expected = "preview" if name in {
        "frontier-finops", "frontier-agent-factory",
        "frontier-user-experience", "frontier-workspace",
    } else "ga"
    if name == "frontier-user-experience" and isinstance(fields.get("version"), str) and fields.get("version") in {
        "1.12.1", "1.12.2", "1.13.0",
    }:
        expected = "ga"
    if name == "frontier-workspace" and fields.get("version") != "1.13.0":
        errors.append(f"{name}: Workspace is not registered for this version")
    if fields.get("maturity") != expected:
        errors.append(f"{name}: product maturity must be {expected}")
    for key in ("optional", "requires_preview_ack"):
        if type(fields.get(key)) is not bool:
            errors.append(f"{name}: {key} must be an explicit boolean")
    if name == "frontier-finops":
        if fields.get("optional") is not True or fields.get("requires_preview_ack") is not True:
            errors.append(f"{name}: FinOps must be optional Preview with acknowledgement required")
    elif name == "frontier-agent-factory":
        if fields.get("optional") is not True or fields.get("requires_preview_ack") is not False:
            errors.append(f"{name}: Factory must be optional Preview without a cost acknowledgement gate")
    elif name == "frontier-workspace":
        if fields.get("optional") is not True or fields.get("requires_preview_ack") is not False:
            errors.append(f"{name}: Workspace must be optional Preview without a cost acknowledgement gate")
    elif name == "frontier-user-experience":
        if fields.get("optional") is not True or fields.get("requires_preview_ack") is not False:
            errors.append(f"{name}: UX must be optional without a financial acknowledgement gate")
    elif fields.get("requires_preview_ack") is not False:
        errors.append(f"{name}: GA core must not require FinOps Preview acknowledgement")
    return errors
```
- [ ] Add `SKILL_NOTICE_1130` in build_release: ten skills, eight GA including
  optional Process/UX, optional Preview Factory/Workspace, absent FinOps,
  no financial acknowledgement/host/runtime assurance. Map only 1.13.0;
  leave old notices and unknown fallback unchanged.
- [ ] Register last `{"folder":"skills/frontier-workspace"}` in product manifest.
  Write honest SKILL procedure/frontmatter below and the six remaining data/
  reference files from the contract. Description has quoted routing requests,
  “Do NOT use” sibling boundaries, ≤900 UTF-16 units; no automatic invocation.
  Script claims become implemented only after Tasks 4–8, not at this checkpoint.

```yaml
metadata:
  category: productivity
  icon: FolderOpen
  version: "1.13.0"
  plugin: frontier-envisioning
  maturity: preview
  optional: "true"
  requires_preview_ack: "false"
```

- [ ] Move only the old **negative** 1.13.0 selectors in
  `test_candidate_1122.py` to 1.13.1; retain positive historical 1.12.0/.1/.2
  cases. Extend synthetic helper metadata in `test_cowork_install.py` for
  Workspace preview/optional and exact 1.13.0 UX GA; do not change old examples.
- [ ] Extend only live source-inventory assertions in `test_skill_maturity.py`
  to exact current 1.13.0 eleven source folders/ten registered (old named profiles
  retain ten/nine). Its Workspace fields follow the new preview/optional guard.
  Do not rewrite historical source fixtures or inherit this count in 1.13.1.
- [ ] Run `python tools/dev.py package`, then
  `python -B -m unittest tests.unit.test_candidate_1130 tests.unit.test_candidate_1122 tests.unit.test_skill_maturity tests.unit.test_cowork_install -v`.
  Expected GREEN for finite metadata/quotes/budget, ten installed folders,
  eleven source folders, FinOps excluded. Full L1 waits for current reference/
  raster/renderer/docs integration; do not call intermediate package final.
- [ ] Commit tests+bump+finite profile/registration as one coherent unit only
  after focused GREEN, not a bump-alone broken snapshot; parent serialises
  shared guides and script completion. Refs/trailer in Task 19.

## Task 3 — Builder: focused Workspace contract tests RED

**Create:** `tests/unit/test_workspace.py`. Use this complete neutral fixture/
test code; copy its listing/record values to the two bundled JSON examples with
`json_bytes`, preserving their explicit synthetic status in accompanying prose.

```python
import copy
import datetime as dt
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from tests.unit._util import ROOT

SCRIPTS = ROOT / "plugin/skills/frontier-workspace/scripts"

def examples():
    identity = {
        "customer": "Caldova Industrial AG", "slug": "caldova",
        "engagement_id": "caldova-envisioning-01",
        "root": "projects/caldova-envisioning-01",
    }
    areas = {"golden_source": "GoldenSource", "outcomes": "99",
             "internal_outcome": "99/_internal"}
    items = [
        {"path": "GoldenSource", "kind": "folder", "permission_state": "known",
         "classification": "unchanged", "source_refs": []},
        {"path": "GoldenSource/Workshop.md", "kind": "file",
         "permission_state": "known", "classification": "internal",
         "source_refs": ["synthetic-source-01"]},
        {"path": "99", "kind": "folder", "permission_state": "known",
         "classification": "unchanged", "source_refs": []},
        {"path": "99/Service", "kind": "folder", "permission_state": "known",
         "classification": "unchanged", "source_refs": []},
        {"path": "99/Service/README.md", "kind": "file",
         "permission_state": "known", "classification": "review-required",
         "source_refs": ["synthetic-source-02"]},
    ]
    listing = {
        "schema": "frontier-workspace/1.0", "kind": "listing",
        "identity": identity, "observed_on": "2026-12-05", "recursive": True,
        "pagination": {"state": "complete", "pages_received": 1,
                       "pages_expected": 1, "next_token": None},
        "permission_state": "known", "areas": areas, "items": items,
    }
    record = {
        "customer": identity["customer"], "slug": identity["slug"],
        "phase": "design", "workshop_date": "2026-12-05",
        "files": ["99/Service/README.md"], "future_root": {"keep": [1, 2]},
        "engine_room": {"kind": "engine-room-reference", "identity": copy.deepcopy(identity),
                        "locator": "private-engine/caldova", "record_reference": "engagement.json",
                        "status": "unverified", "future": {"keep": "private"}},
        "engagement": {"id": identity["engagement_id"], "future": {"keep": True}},
        "folders": {**areas, "future": {"keep": "spelling"}},
        "workspace": {"link": "https://example.invalid/caldova/previous",
                      "future": {"private_provenance": "synthetic-source-01"}},
    }
    return listing, record

class WorkspaceFixture:
    def setUp(self):
        spec = importlib.util.spec_from_file_location(
            "workspace_contract_under_test", SCRIPTS / "workspace_lib.py")
        self.lib = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = self.lib
        spec.loader.exec_module(self.lib)
        self.listing, self.record = examples()

    def request(self, listing=None, record=None, url=None):
        listing = self.listing if listing is None else listing
        record = self.record if record is None else record
        return self.lib.Request(
            identity=copy.deepcopy(listing["identity"]), as_of=dt.date(2026, 12, 5),
            max_age_days=0,
            expected_listing_sha256=self.lib.sha256(self.lib.json_bytes(listing)),
            expected_record_sha256=self.lib.sha256(self.lib.json_bytes(record)),
            workspace_url=url,
            engine_room=self.lib.read_engine_reference(record, listing["identity"]),
        )

class WorkspaceContract(WorkspaceFixture, unittest.TestCase):
    def test_known_area_conflict_is_not_downgraded_to_unknown(self):
        listing = copy.deepcopy(self.listing)
        listing["pagination"].update(state="partial", pages_expected=None,
                                     next_token="opaque-next")
        listing["items"] = [
            dict(self.listing["items"][2], kind="file")
        ]
        checked = self.lib.check_snapshot(
            self.lib.normalise_listing(listing), self.record, self.request(listing))
        self.assertEqual(checked["status"], "error")
        self.assertEqual(checked["findings"][0]["code"], "AREA_CONFLICT")
        self.assertEqual(checked["counts"], {"items": None, "proposals": None})
        self.assertEqual(checked["outputs"], [])

    def test_deeply_nested_untrusted_json_is_an_explicit_input_error(self):
        data = b'{"deep":' + b"[" * 1100 + b"0" + b"]" * 1100 + b"}"
        with self.assertRaisesRegex(self.lib.WorkspaceError, "INVALID_JSON"):
            self.lib.read_object(data, "listing")

    def test_internal_parent_and_private_engine_are_independent(self):
        listing = copy.deepcopy(self.listing)
        listing["items"] = []
        checked = self.lib.check_snapshot(
            self.lib.normalise_listing(listing), self.record, self.request(listing))
        self.assertEqual(checked["status"], "ok")
        self.assertEqual(checked["engine_room_status"], "unverified")
        plan, merged, _ = self.lib.propose(
            self.lib.normalise_listing(listing), self.record, self.request(listing))
        self.assertEqual([op["path"] for op in plan["operations"]],
                         ["GoldenSource", "99", "99/_internal"])
        self.assertTrue(all(op["state"] == "propose-empty" for op in plan["operations"]))
        self.assertNotIn("engine_room", plan["areas"])
        self.assertEqual(merged["engine_room"], self.record["engine_room"])
        wrong = copy.deepcopy(self.record)
        wrong["engine_room"]["locator"] = listing["identity"]["root"]
        with self.assertRaisesRegex(self.lib.WorkspaceError, "ENGINE_ROOM_LOCATION"):
            self.lib.read_engine_reference(wrong, listing["identity"])

    def test_detached_merge_plan_index_and_repeat_bytes(self):
        before = copy.deepcopy((self.listing, self.record))
        listing = self.lib.normalise_listing(self.listing)
        plan, merged, index = self.lib.propose(listing, self.record, self.request())
        self.assertEqual(plan["status"], "plan-only")
        self.assertEqual([op["state"] for op in plan["operations"]],
                         ["present", "present", "propose-empty"])
        self.assertTrue(all(op["owner"] is None and op["owner_review"] == "required"
                            for op in plan["operations"]))
        self.assertEqual(merged["future_root"], self.record["future_root"])
        for key in ("engagement", "folders", "workspace"):
            self.assertEqual(merged[key]["future"], self.record[key]["future"])
        self.assertEqual(merged["workspace"]["link"], self.record["workspace"]["link"])
        self.assertEqual(merged["files"], self.record["files"])
        self.assertEqual(index["items"], self.listing["items"][3:])
        files, private = self.lib.render_files(plan, merged, index)
        self.assertEqual(set(files), {
            "plan.json", "outcome-index.json",
            "kit/README.md", "kit/owner-review.md", "instructions.md", "report.json",
        })
        self.assertEqual(set(private), {"engagement.proposed.json"})
        self.assertEqual((files, private), self.lib.render_files(
            *self.lib.propose(listing, self.record, self.request())))
        self.assertEqual(merged["engine_room"], self.record["engine_room"])
        self.assertFalse(any(b"private-engine/caldova" in data for data in files.values()))
        self.assertIn(b"private-engine/caldova", private["engagement.proposed.json"])
        self.assertEqual((self.listing, self.record), before)
        report = json.loads(files["report.json"])
        self.assertEqual(report["remote_status"], "not-performed")
        self.assertEqual(report["engine_room_status"], "unverified")
        self.assertEqual(report["audience"], "internal")
        self.assertEqual(report["counts"], {"items": 5, "proposals": 1})
        merged["engagement"]["future"]["keep"] = False
        self.assertEqual((self.listing, self.record), before)

    def test_unknown_never_proves_absence_or_produces_a_plan(self):
        for change in ("pagination", "permissions", "item-permissions", "recursive"):
            listing = copy.deepcopy(self.listing)
            if change == "pagination":
                listing["pagination"] = {
                    "state": "partial", "pages_received": 1,
                    "pages_expected": None, "next_token": "opaque-next",
                }
            elif change == "permissions":
                listing["permission_state"] = "unavailable"
            elif change == "item-permissions":
                listing["items"][0]["permission_state"] = "unavailable"
            else:
                listing["recursive"] = False
            with self.subTest(change=change):
                normal = self.lib.normalise_listing(listing)
                report = self.lib.check_snapshot(normal, self.record, self.request(listing))
                self.assertEqual(report["status"], "unknown")
                self.assertEqual(report["counts"], {"items": None, "proposals": None})
                self.assertEqual(report["outputs"], [])
                with self.assertRaises(self.lib.WorkspaceError):
                    self.lib.propose(normal, self.record, self.request(listing))

    def test_path_and_owned_record_conflicts_are_explicit(self):
        for value in ("../escape", "/absolute", "a//b", "a\\b", "a:b",
                      "a/CON.txt", "a/trailing.", "a/space ", "a/\x01"):
            with self.subTest(path=value), self.assertRaises(self.lib.WorkspaceError):
                self.lib.relative_path(value, "listing.items.path")
        listing = copy.deepcopy(self.listing)
        listing["items"].append(dict(listing["items"][0], path="goldensource"))
        with self.assertRaises(self.lib.WorkspaceError):
            self.lib.normalise_listing(listing)
        for field in ("customer", "engagement", "folders", "workspace"):
            record = copy.deepcopy(self.record)
            if field == "customer":
                record[field] = "Foreign synthetic identity"
            elif field == "engagement":
                record[field]["id"] = "another-synthetic-engagement"
            elif field == "folders":
                record[field]["outcomes"] = "Renumbered"
            else:
                record[field]["root"] = "different-root"
            with self.subTest(field=field):
                report = self.lib.check_snapshot(
                    self.lib.normalise_listing(self.listing), record, self.request(record=record))
                self.assertEqual(report["status"], "error")
                with self.assertRaises(self.lib.WorkspaceError):
                    self.lib.propose(self.lib.normalise_listing(self.listing),
                                     record, self.request(record=record))
```

- [ ] Run `python -B -m unittest tests.unit.test_workspace.WorkspaceContract -v`.
  Expected RED before module/functions exist. Preserve genuine failures.
- [ ] Add table cases in the same class for bool-as-int pagination, contradictory
  complete pages, future/old observed dates, file-parent/area-as-file, nested
  unknown workspace.proposal keys, unsupported owned schema, explicit new valid
  link versus invalid userinfo/http link. No broad new test/helper framework.
  Run again RED before adding each corresponding implementation.

## Task 4 — Builder: pure Workspace working unit, declarations and validation

**Create:** `scripts/workspace_lib.py`, types/signatures in contract.

Tasks 4/5 are one test-first working unit: concatenate the contract declarations
and these complete code blocks in that one library, then run the Task 3 tests.
There is no commit or claimed GREEN between incomplete function sets. Each
checkbox is a small insertion/review action, not an invitation to invent code.

```python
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

def json_bytes(value: object) -> bytes:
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
    path = path.absolute()
    for entry in (*reversed(path.parents), path):
        try:
            info = entry.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode)
                and not getattr(info, "st_file_attributes", 0) & 0x400,
                "UNSAFE_PATH", "paths")
        if entry != path:
            require(stat.S_ISDIR(info.st_mode), "UNSAFE_PATH", "paths")
        if entry.name and entry.parent.is_dir():
            names = {p.name for p in entry.parent.iterdir()}
            require(entry.name in names or not any(
                name.casefold() == entry.name.casefold() for name in names),
                "PATH_ALIAS", "paths")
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
    except (UnicodeDecodeError, ValueError, RecursionError) as error:
        raise WorkspaceError("INVALID_JSON", field) from error
    return cast(dict[str, JsonValue], obj(value, field))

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
    for item in raw["items"]:
        item = obj(item, "listing.items")
        require(set(item) == {"path", "kind", "permission_state", "classification", "source_refs"},
                "INVALID_FIELD", "listing.items")
        path = relative_path(item["path"], "listing.items.path")
        require(path.casefold() not in folded, "PATH_ALIAS", "listing.items.path")
        folded.add(path.casefold())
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
```

- [ ] Implement JSON/hash/date/path/read helpers with duplicate/NaN/type/link/
  case/reserved-name checks; literal errors use the static code table.
  No repository imports, downloading or execution of templates.
- [ ] Implement `normalise_listing`, preserving source order and class/source
  strings; validator cannot mutate input. Add one validation function at a time.
- [ ] Implement `check_snapshot`: conflicts/errors take precedence over unknown;
  no absence/proposal calculation until complete recursive known-permission
  input; dates/hash formats explicit. Build report with null assessed counts
  for any unknown/error, remote_status not-performed, static findings.
- [ ] Review the complete validation block and append Task 5 before running
  the full pure tests. Do not claim standalone GREEN for a partial library.

## Task 5 — Builder: deep merge/proposal/render GREEN

**Modify:** only workspace_lib plus focused tests, same contracts.

Append this complete second part to the same library:

```python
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
    validate_url(request.workspace_url)

def area_operations(listing: ListingSnapshot, *, complete: bool = True) -> list[Operation]:
    paths = {item["path"]: item["kind"] for item in listing["items"]}
    planned = set(listing["areas"].values())
    result = []
    for key in AREA_KEYS:
        path = listing["areas"][key]
        require(path not in paths or paths[path] == "folder",
                "AREA_CONFLICT", "listing.areas." + key)
        require(not any(p.casefold() == path.casefold() and p != path for p in paths),
                "PATH_ALIAS", "listing.areas." + key)
        parts = path.split("/")
        for i in range(1, len(parts)):
            parent = "/".join(parts[:i])
            require(parent not in paths or paths[parent] == "folder",
                    "AREA_CONFLICT", "listing.areas." + key)
            require(not any(p.casefold() == parent.casefold() and p != parent for p in paths),
                    "PATH_ALIAS", "listing.areas." + key)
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
    proposal.update(schema=SCHEMA, status="plan-only", as_of=plan["as_of"],
                    input_sha256=copy.deepcopy(plan["input_sha256"]),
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
```

- [ ] Implement deep conflict-aware owned-key merge. Unknown nested keys remain,
  legacy files/phase/versions/dates/provenance untouched. New validated link
  replaces only with explicit flag. Workspace proposal is not remote status.
- [ ] Implement `propose`: three ordered area operations, no missing parent
  migration, no original file writes, source-order outcome index. Require check
  `ok`; unknown raises a specific incomplete/permissions error.
- [ ] Insert the supplied `render_files`: six review files and one separately
  private proposed record, plain internal kit and conditional host/manual
  hand-off. No invented people/date/labels/creation assertion or customer
  projection. Private reference stays in the private file only.
- [ ] Run `python -B -m unittest tests.unit.test_workspace.WorkspaceContract -v`.
  Expected GREEN, detached input equality, all byte maps equal on repeats and
  fields consistent with the standard/reference. Reject programmer-error masks.

## Task 6 — Builder: actual CLI/publication tests RED

Append this class to `test_workspace.py` (imports are complete):

```python
import hashlib
import os
import subprocess
from unittest import mock

class WorkspaceCLI(WorkspaceFixture, unittest.TestCase):
    def cli(self, mode, folder, out=None, listing=None, record=None, extra=()):
        listing = self.listing if listing is None else listing
        record = self.record if record is None else record
        lp, rp = folder / "listing.json", folder / "engagement.json"
        lp.write_bytes(self.lib.json_bytes(listing))
        rp.write_bytes(self.lib.json_bytes(record))
        args = [
            "--listing", str(lp), "--engagement", str(rp),
            "--customer", listing["identity"]["customer"], "--slug", "caldova",
            "--engagement-id", "caldova-envisioning-01",
            "--root", "projects/caldova-envisioning-01", "--as-of", "2026-12-05",
            "--max-age-days", "0", "--expected-listing-sha256",
            hashlib.sha256(lp.read_bytes()).hexdigest(),
            "--expected-record-sha256", hashlib.sha256(rp.read_bytes()).hexdigest(),
        ]
        if out is not None:
            args += ["--out-dir", str(out),
                     "--private-out-dir", str(folder / (out.name + "-private"))]
        env = {key: value for key, value in os.environ.items()
               if key not in {"PYTHONPATH", "PYTHONHOME"}}
        result = subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
             str(SCRIPTS / (mode + "_workspace.py")), *args, *extra],
            cwd=folder, env=env, capture_output=True, text=True,
            encoding="utf-8", timeout=30,
        )
        return result, {lp: lp.read_bytes(), rp: rp.read_bytes()}

    def test_actual_stdlib_cli_fresh_repeat_check_and_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            maps = []
            for name in ("one", "two"):
                result, inputs = self.cli("plan", folder, folder / name)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["status"], "plan-only")
                self.assertEqual(inputs, {p: p.read_bytes() for p in inputs})
                maps.append((
                    {p.relative_to(folder / name).as_posix(): p.read_bytes()
                     for p in (folder / name).rglob("*") if p.is_file()},
                    {p.relative_to(folder / (name + "-private")).as_posix(): p.read_bytes()
                     for p in (folder / (name + "-private")).rglob("*") if p.is_file()},
                ))
            self.assertEqual(*maps)
            before = {p.relative_to(folder).as_posix(): p.read_bytes()
                      for p in folder.rglob("*") if p.is_file()}
            result, _ = self.cli("check", folder)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["status"], "ok")
            self.assertEqual(before, {p.relative_to(folder).as_posix(): p.read_bytes()
                                     for p in folder.rglob("*") if p.is_file()})
            result, _ = self.cli("plan", folder, folder / "one")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(maps[0][0], {p.relative_to(folder / "one").as_posix(): p.read_bytes()
                                      for p in (folder / "one").rglob("*") if p.is_file()})
            partial = copy.deepcopy(self.listing)
            partial["pagination"].update(state="partial", pages_expected=None,
                                         next_token="opaque-next")
            for mode in ("plan", "check"):
                out = folder / "unknown" if mode == "plan" else None
                result, _ = self.cli(mode, folder, out, listing=partial)
                self.assertEqual(result.returncode, 2)
                report = json.loads(result.stdout)
                self.assertEqual(report["status"], "unknown")
                self.assertEqual(report["counts"], {"items": None, "proposals": None})
                self.assertFalse((folder / "unknown").exists())

    def test_stale_input_and_last_completion_failure_preserve_prior_good_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            result, _ = self.cli("plan", folder, folder / "good")
            self.assertEqual(result.returncode, 0, result.stderr)
            good = {p.relative_to(folder / "good"): p.read_bytes()
                    for p in (folder / "good").rglob("*") if p.is_file()}
            paths = self.lib.Paths(folder / "listing.json", folder / "engagement.json",
                                   folder / "stale", folder / "stale-private")
            request = self.request()
            files = self.lib.render_files(*self.lib.propose(
                self.lib.normalise_listing(self.listing), self.record, request))
            paths.record.write_bytes(paths.record.read_bytes() + b"\n")
            with self.assertRaisesRegex(self.lib.WorkspaceError, "STALE_INPUT"):
                self.lib.publish_new(paths, request, files)
            self.assertFalse(paths.out.exists())
            paths.record.write_bytes(self.lib.json_bytes(self.record))
            partial = self.lib.Paths(paths.listing, paths.record,
                                     folder / "partial", folder / "partial-private")
            real_link = os.link
            def fail_completion(source, destination, **kwargs):
                if Path(destination).name == "report.json":
                    raise OSError("Synthetic last-file failure")
                return real_link(source, destination, **kwargs)
            with mock.patch.object(self.lib.os, "link", side_effect=fail_completion):
                with self.assertRaisesRegex(self.lib.WorkspaceError, "PUBLICATION_INCOMPLETE"):
                    self.lib.publish_new(partial, request, files)
            self.assertTrue(partial.out.exists())
            self.assertFalse((partial.out / "report.json").exists())
            self.assertEqual(good, {p.relative_to(folder / "good"): p.read_bytes()
                                   for p in (folder / "good").rglob("*") if p.is_file()})
```

- [ ] Run `python -B -m unittest tests.unit.test_workspace.WorkspaceCLI -v`.
  Expected RED before CLIs/publisher. Add in-process `run_cli` assertions for
  missing args and unreadable inputs producing one safe JSON error report,
  and targeted symlink/reparse/input-output-alias tests using existing
  platform qualification patterns (actual skip reasons, not assumed zero).
- [ ] Add programmer-error mock tests: injected KeyError/TypeError propagate,
  expected WorkspaceError/OSError produce nonzero safe reports and no receipt.
  Add destination-race test using os.mkdir mock/create prior-good target;
  never weaken it to delete/retry a conflicting destination.

## Task 7 — Builder: CLI and fresh publication GREEN

**Create:** plan_workspace/check_workspace wrappers. **Modify:** workspace_lib.

Append this complete final library part; wrappers remain the complete two
`main(argv)` blocks in the contract. Private output is a separate injected path,
never a project area or an inferred host operation.

```python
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
                    require(read_regular(target) == data, "IO_UNAVAILABLE", "staging")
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
    result = WorkspaceParser(description="Offline Workspace proposals/checks; no remote operations.")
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
```

All data/parser errors use allowlisted static messages; programmer KeyError/
TypeError are not swallowed. `--help` is argparse's ordinary read-only help
exit, not a plan receipt. Existing parents must exist; callers choose private
locations explicitly and verify actual access separately. This does not create
a remote/private engine room or claim filesystem/host permission certification.
If owned staging cleanup fails after every file and the atomic report link
completed, report local I/O failure, not false partial-publication status; the
completed proposal files remain intact. Partial publication before the report
still has no receipt, and neither failure deletes caller files.

- [ ] Implement shared parser/run_cli; all required fields/hashes/dates are
  explicit. CLI validates raw file hashes before parsing/proposal and rechecks
  immediately before publishing. Argparse errors are represented as static
  `INVALID_FIELD` JSON report/exit 2, not silent success or payload echo.
- [ ] Insert the supplied publisher: validate both fresh paths/overlap/case/links
  before writes, private record only in private destination, review data and
  report last in review destination. No caller-file rollback; late publication
  error is explicit and preserves prior good bytes.
  Do not promise immunity to arbitrary hostile OS races/device certification;
  actual injected collision/link tests must pass and unsafe host conditions stop.
- [ ] Use explicit input/output Paths, never runtime absolute paths/constants.
  No broad catches/default dates/network imports/SDK or executable templates.
- [ ] Run `python -B -m unittest tests.unit.test_workspace -v`.
  Expected GREEN for all focused pure/CLI/failure tests, actual `-S` subprocesses,
  source/record byte preservation and repeated outputs. Record qualified skips.
- [ ] Finalise the nine-file skill procedure/reference/template/examples
  to match actual APIs/results; routing requests “plan the engagement workspace”
  and “check the engagement workspace” go here, not Factory/Design/Discovery/
  Identity/UX/finance. Host/manual review steps stay conditional and offline.

## Task 8 — Builder/parent: extracted stdlib self-tests RED→GREEN

**Modify:** `tools/selftest.py`; add one focused extraction assertion to
`tests/unit/test_workspace.py` using existing build-package mechanisms.
No new generic package checker or repository import fallback.

- [ ] Before adding the self-test call, add a unit assertion that
  `workspace_checks` is present/callable and uses the extracted `package/skills`
  directory, then run `python -B -m unittest tests.unit.test_workspace -v`
  RED for the absent callable. Add actual final ZIP CLI repeat test after
  package generation; all ten registered scripts run from extracted bytes.
- [ ] Implement this complete self-test helper using existing `installed_run`:

```python
def workspace_checks(package: Path, work: Path, check) -> None:
    skill = package / "skills/frontier-workspace"
    listing = skill / "examples/caldova-listing.json"
    record = skill / "examples/caldova-engagement.json"
    before = {path: path.read_bytes() for path in (listing, record)}
    common = [
        "--listing", str(listing), "--engagement", str(record),
        "--customer", "Caldova Industrial AG", "--slug", "caldova",
        "--engagement-id", "caldova-envisioning-01",
        "--root", "projects/caldova-envisioning-01", "--as-of", "2026-12-05",
        "--max-age-days", "0",
        "--expected-listing-sha256", hashlib.sha256(before[listing]).hexdigest(),
        "--expected-record-sha256", hashlib.sha256(before[record]).hexdigest(),
    ]
    repeated = []
    for name in ("workspace-one", "workspace-two"):
        target = work / name
        result = installed_run(
            skill / "scripts/plan_workspace.py",
            [*common, "--out-dir", str(target),
             "--private-out-dir", str(work / (name + "-private"))], work)
        valid = result.returncode == 0 and (target / "report.json").is_file()
        check("installed Workspace creates only proposed local outputs: " + name,
              valid, result.stderr[-300:])
        if not valid:
            return
        report = json.loads(result.stdout)
        check("installed Workspace does not claim remote creation",
              report["status"] == "plan-only" and report["remote_status"] == "not-performed")
        private = work / (name + "-private")
        repeated.append((
            {p.relative_to(target).as_posix(): p.read_bytes()
             for p in target.rglob("*") if p.is_file()},
            {p.relative_to(private).as_posix(): p.read_bytes()
             for p in private.rglob("*") if p.is_file()},
        ))
    check("installed Workspace repeats all bytes", repeated[0] == repeated[1])
    result = installed_run(skill / "scripts/check_workspace.py", common, work)
    check("installed Workspace check is read-only and consistent",
          result.returncode == 0 and json.loads(result.stdout)["status"] == "ok",
          result.stderr[-300:])
    check("installed Workspace preserves record and listing bytes",
          before == {path: path.read_bytes() for path in before})
```

- [ ] Call `workspace_checks(t / "pkg", installed_work, check)` immediately
  alongside the existing extracted `user_experience_checks` call, before any
  retained FinOps source is added to that package. Preserve old self-tests.
  The existing runner uses `-E -s -S -B`, cleaned PYTHONPATH/HOME and temp cwd.
- [ ] Run `python tools/dev.py package` and `python -B tools/selftest.py`.
  Expected actual ten-skill extracted checks and all existing stdlib self-tests
  pass. Intermediate whole self-test may expose pending raster integration;
  stop/report it accurately and complete named parity before final proof.
  No assertion/root fallback or financial guard is removed to obtain GREEN.

## Task 9 — Renderer: app-shell DOM tests RED

**Modify:** `tests/dom/user-experience.test.mjs`. Reuse its actual `open`, `q`,
`select`, `txt`, `wait`, `openBlueprint` helpers/imports. Add these real tests
before renderer edits:

```javascript
it("CP13 shell has one role lens, compact accessible nav and untranslated content", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    assert.equal(bp.doc.querySelectorAll("#ux-role").length, 1);
    assert.ok(q(bp, "#ux-app-header").contains(q(bp, "#ux-role")));
    assert.ok(q(bp, "#ux-app-header").contains(q(bp, "#ux-language")));
    for (const id of ["ux-app-nav", "ux-app-main", "ux-app-actions", "ux-app-footer"])
      q(bp, "#" + id);
    assert.equal(q(bp, "#ux-actions-open").getAttribute("aria-expanded"), "false");
    const authored = txt(q(bp, ".ux-recommendation"));
    await select(bp, "ux-language", "de");
    assert.equal(txt(q(bp, ".ux-recommendation")).includes(
      JSON.parse(q(bp, "#bp-data").textContent).user_experience.scenarios[0].recommendation.summary), true);
    assert.match(txt(q(bp, "#ux-language-notice")), /verfasst|Originalsprache/);
    await bp.click(q(bp, "#ux-nav-toggle"));
    assert.equal(q(bp, "#ux-nav-toggle").getAttribute("aria-expanded"), "false");
    const destination = q(bp, '#ux-app-nav [data-scenario="UXS-buy"]');
    assert.ok(destination.getAttribute("aria-label"));
    assert.ok(destination.getAttribute("title"));
    assert.equal(bp.doc.activeElement.id, "ux-nav-toggle");
    await select(bp, "ux-language", "en");
    assert.equal(txt(q(bp, ".ux-recommendation")), authored);
    await select(bp, "ux-role", "UXR-sales");
    assert.equal(q(bp, "#ux-scenario").value, "UXS-brief");
    // uxChoose(role) resets scenario/surface; explicitly select the available app.
    await select(bp, "ux-surface", "ios-native");
    assert.equal(q(bp, "#ux-surface").value, "ios-native");
    assert.match(txt(q(bp, "#ux-app-main")), /Inspect a meeting brief/);
    assert.equal(bp.doc.querySelectorAll("#ux-role").length, 1);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 contextual assistant and action launchers keep protected review and reset", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    const storage = Object.assign({},bp.window.localStorage);
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-prompt-recommendation"));
    assert.match(txt(q(bp, "#ux-assistant-response")), /single front door/);
    assert.match(txt(q(bp, "#ux-assistant")), /offline|Offline/);
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    const stale = q(bp, "#ux-confirm-action");
    await bp.click(q(bp, "#drawer-close"));
    await bp.click(stale);
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    await bp.click(q(bp, "#ux-actions-close"));
    assert.equal(q(bp, "#ux-actions-open").getAttribute("aria-expanded"), "false");
    assert.equal(bp.doc.activeElement.id, "ux-actions-open");
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-cancel-action"));
    assert.equal(bp.doc.activeElement.id, "ux-actions-open",
      "collapsed launcher is hidden; explicit local fallback receives focus");
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    await bp.click(q(bp, "#ux-confirm-action"));
    assert.match(txt(q(bp, "#ux-simulated-outcome")), /Simulated result/);
    await select(bp, "ux-role", "UXR-sales");
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.ok(!bp.doc.querySelector("#ux-assistant-response"));
    assert.deepEqual(Object.assign({},bp.window.localStorage), storage);
  } finally { await bp.close(); }
});
```

- [ ] Build fresh explicit SVG-only UX fixture **for DOM RED only**:

```powershell
python tools/build_demo.py --out build/cp13-dom-red --no-png --user-experience plugin/skills/frontier-user-experience/examples/caldova-user-experience.json
if ($LASTEXITCODE -ne 0) { throw "UX fixture build failed" }
$env:BLUEPRINT_UX_HTML = Join-Path (Get-Location) "build/cp13-dom-red/Frontier Company Blueprint - Template (Caldova sample).html"
node --test tests/dom/user-experience.test.mjs
```

Expected RED: missing new shell/control IDs, not core-only fallback or stale HTML.
The filename above is the inspected `fe_lib.DEMO_HTML_NAME`; interface drift is
a stop/review condition, not permission to invent a second fixture name.
SVG-only is not final raster acceptance.
- [ ] Add one detached DOM synthetic buy-scenario iOS selection via existing
  `open({change})` to test role/device token invalidation, plus literal injected
  markup in new chrome/title/prompt paths. Retain existing widget/storage/
  empty-role/stale-token tests. RED must precede its implementation.

## Task 10 — Renderer: shared shell working unit, header/nav/main/language

**Modify:** `src/renderer/template.js`; keep helper functions in this file.

Tasks 10/11 form one bounded JS working unit. Replace the state initializer and
the named existing UX functions with these complete blocks; add the new local
functions beside them. Keep `uxContext`, `uxChoose`, `uxSelect`, `uxAgent`,
`uxRecommendation`, `uxEvidence`, `uxGaps`, `uxPermissions`, `uxHost`,
`uxDemoState`, `uxExpanded` and `uxChat` unchanged. Their current definitions
were read, not guessed. `h` makes text nodes/attributes and event listeners;
only constant existing renderer icon keys are passed to `icon`.

```javascript
state.ux = {
  role:null, scenario:null, surface:null, device:"iphone", expanded:false,
  demo:"normal", review:null, outcome:null, chrome:"en", navCompact:false,
  prompt:null, notice:""
};
var UX_CHROME = {
  en:{role:"Demo role",language:"Chrome language",nav:"Work queue",
      toggle:"Toggle navigation",actions:"Context and actions",close:"Close context",
      assistant:"Local assistant",recommendation:"Recommendation",evidence:"Evidence",
      gaps:"Gaps",offline:"Offline simulation; no service or business action.",
      limits:"Suggested prompts use this model only. Free-form AI answers are unavailable.",
      untranslated:"Business content remains in its authored language.",
      mark:"Synthetic concept mark",signals:"Source-led signals",details:"Task details",
      missing:"Metrics are not supplied by this UX model; no KPI confidence is inferred.",
      cancelled:"Local review cancelled; no change.",version:"Version unavailable"},
  de:{role:"Demo-Rolle",language:"Sprache der Oberfläche",nav:"Aufgaben",
      toggle:"Navigation umschalten",actions:"Kontext und Aktionen",close:"Kontext schliessen",
      assistant:"Lokaler Assistent",recommendation:"Empfehlung",evidence:"Belege",
      gaps:"Lücken",offline:"Offline-Simulation; keine Dienst- oder Geschäftsaktion.",
      limits:"Vorgeschlagene Fragen nutzen nur dieses Modell. Freie KI-Antworten sind nicht verfügbar.",
      untranslated:"Geschäftsinhalte bleiben in ihrer verfassten Originalsprache.",
      mark:"Synthetisches Konzeptzeichen",signals:"Quellenbezogene Signale",details:"Aufgabendetails",
      missing:"Dieses UX-Modell liefert keine Kennzahlen; keine KPI-Sicherheit wird abgeleitet.",
      cancelled:"Lokale Prüfung abgebrochen; keine Änderung.",version:"Version nicht verfügbar"}
};
function uxChrome(key){
  return UX_CHROME[state.ux.chrome][key];
}
function uxIsApp(){
  return state.ux.surface === "react-control-plane" || state.ux.surface === "ios-native";
}
function uxFocusAfterRender(id, fallback){
  render();
  var ids = [id, fallback || "", "ux-reset"];
  for (var i = 0; i < ids.length; i++){
    var node = document.getElementById(ids[i]);
    if (node && node.isConnected && !node.matches(":disabled") &&
        !node.closest("[hidden],[inert]")){
      node.focus({preventScroll:true});
      return;
    }
  }
}
function uxCompact(){
  if (state.ux.surface === "ios-native" && state.ux.device === "iphone") return true;
  var app = document.querySelector(".ux-app");
  var width = app ? app.getBoundingClientRect().width : 0;
  return width > 0 ? width < 760 : window.innerWidth > 0 && window.innerWidth < 760;
}
function uxAppHeader(c){
  var logo = M.logo_data_uri && /^data:image\/(png|jpeg|gif|webp);base64,/.test(M.logo_data_uri) ?
    h("img",{class:"ux-app-logo",src:M.logo_data_uri,alt:""}) :
    h("span",{class:"ux-concept-mark","aria-label":uxChrome("mark"),title:uxChrome("mark")},
      M.short === "Caldova" ? "C" : "\u25c7");
  var language = h("select",{id:"ux-language",onchange:function(e){
    var value = e.target.value;
    if (value !== "en" && value !== "de") return;
    uxClear(); state.ux.chrome = value;
    uxFocusAfterRender("ux-language");
  }},["en","de"].map(function(value){
    return h("option",{value:value,selected:state.ux.chrome === value},value.toUpperCase());
  }));
  return h("header",{id:"ux-app-header"},logo,
    h("div",{class:"ux-app-name"},h("b",null,UX.meta.title),
      h("p",null,state.ux.surface === "react-control-plane" ?
        "Fluent-aligned role workspace \u00b7 design concept \u2014 not a running React app" :
        "Native-style HTML simulation, not running SwiftUI or a web app.")),
    h("div",{class:"ux-control"},h("label",{for:"ux-language"},uxChrome("language")),language),
    uxSelect("ux-role",uxChrome("role"),arr(UX.roles).map(function(role){
      return [role.id,role.label];
    }),state.ux.role,"role"));
}
function uxQueue(c, cls){
  return h("div",{class:cls},c.scenarios.map(function(sc,i){
    var id = "ux-queue-" + i, tip = "ux-queue-tip-" + i;
    return h("button",{id:id,type:"button",class:"btn ux-nav-item",
      "data-scenario":sc.id,"aria-label":sc.title,title:sc.title,"aria-describedby":tip,
      "aria-pressed":String(sc.id === c.scenario.id),onclick:function(e){
        if (!e.currentTarget.isConnected || e.currentTarget.closest("[hidden],[inert]")) return;
        uxChoose("scenario",sc.id,id);
      }},icon("usecases"),h("span",{class:"ux-nav-label"},sc.title),
      h("span",{id:tip,class:"ux-nav-tip",role:"tooltip"},sc.title));
  }));
}
function uxAppNav(c){
  return h("nav",{id:"ux-app-nav","aria-label":uxChrome("nav")},
    h("button",{id:"ux-nav-toggle",type:"button",class:"btn",
      "aria-expanded":String(!state.ux.navCompact),"aria-controls":"ux-app-queue",
      onclick:function(e){
        if (!e.currentTarget.isConnected || e.currentTarget.closest("[inert]")) return;
        state.ux.navCompact = !state.ux.navCompact;
        uxFocusAfterRender("ux-nav-toggle");
      }},uxChrome("toggle")),
    h("div",{id:"ux-app-queue"},uxQueue(c,state.ux.surface === "ios-native" ?
      "ux-task-nav" : "ux-work-queue")));
}
function uxAppMain(c){
  return h("section",{id:"ux-app-main",class:"ux-work-details ux-native-detail",
    role:"region","aria-label":uxChrome("details")},
    h("section",{id:"ux-signals",class:"ux-card"},h("h3",null,uxChrome("signals")),
      h("p",null,uxChrome("missing")),evPills(c.scenario.src)),
    uxRecommendation(c.scenario),
    h("div",{class:"ux-work-evidence"},uxEvidence(c),uxGaps(c),uxPermissions(c.scenario)));
}
function uxAppFooter(c){
  return h("footer",{id:"ux-app-footer"},
    h("p",null,uxChrome("offline")),
    h("p",null,c.role.label + " \u00b7 " + c.scenario.title + " \u00b7 " +
      (M.plugin_version || uxChrome("version"))),
    h("p",{id:"ux-language-notice"},uxChrome("untranslated")),
    state.ux.notice ? h("p",{role:"status"},uxChrome(state.ux.notice)) : null);
}
function uxControlPlane(c, native){
  return h("div",{class:"ux-app " + (native ?
    "ux-native " + (state.ux.device === "ipad" ? "ux-ipad" : "ux-iphone") : "ux-workspace"),
    "data-nav-compact":String(state.ux.navCompact),
    "data-actions-open":String(state.ux.expanded)},
    uxAppHeader(c),
    h("div",{class:"ux-planes " + (native ?
      (state.ux.device === "ipad" ? "ux-split-view" : "ux-compact-view") : "")},
      uxAppNav(c),uxAppMain(c),uxAppActions(c)),
    uxAppFooter(c));
}
function uxWorkspace(c){
  return uxControlPlane(c,false);
}
function uxNative(c){
  return uxControlPlane(c,true);
}
```

`uxFocusAfterRender` defines the actual fallback implementation; it does not
assume a second argument on another helper. The inspected current
`refreshControl(id,fallback)` does have one, but new app code depends only on
the explicit local helper above. The checked DOM helper/data fixture uses
`#bp-data` (`tests/dom/helpers.mjs`, `user-experience.test.mjs`); do not rename
or infer a different data island. All role switches must account for
`uxChoose("role")` clearing scenario/surface before explicitly selecting an app.
The checked skeleton already owns `main#view`; the inner logical main plane is
therefore a labelled section/region, avoiding nested-main landmark violations.

- [ ] Extend only memory state, retaining existing fields:

```javascript
state.ux = {
  role:null, scenario:null, surface:null, device:"iphone",
  expanded:false, demo:"normal", review:null, outcome:null,
  chrome:"en", navCompact:false, prompt:null, notice:""
};
```

- [ ] Add `uxChrome(key)` with explicit EN/DE strings for shell labels/notices;
  no business-content translation. Use a special `#ux-language` change handler
  (not generic business `uxChoose`) to set `state.ux.chrome` and refresh focus.
  Keep authored recommendation/action/role/evidence fields byte/text unchanged.
  Existing widgets call existing English helpers unchanged.
- [ ] Implement these exact renderer signatures using existing `h`, `arr`,
  `icon`, `uxSelect`, `uxQueue`, `uxRecommendation`, `uxEvidence`, `uxGaps`,
  `uxPermissions`, `refreshControl` and `uxContext`:

| Function | Composition and stable DOM |
|---|---|
| `uxAppHeader(c)` | `header#ux-app-header`, existing UX meta title, authorised existing logo or labelled synthetic mark, language, exactly one existing uxSelect call using ID ux-role/options from UX.roles/value state.ux.role/field role; never a permission control |
| `uxAppNav(c)` | `nav#ux-app-nav`, toggle `#ux-nav-toggle`, existing scenario queue buttons with icons + labels; compact visually hidden labels, aria-label/title, no unsupported Fluent Nav claim |
| `uxAppMain(c)` | `section#ux-app-main[role=region]`: logical main plane inside the existing main#view, not a nested main landmark; signals/gaps, recommendation, details/evidence; retain compatibility classes |
| `uxAppFooter(c)` | `footer#ux-app-footer`: offline status, selected role/scenario, actual `M.plugin_version`, language scope notice `#ux-language-notice` |
| `uxControlPlane(c, native)` | `.ux-app` header, body nav/main/right, footer; retain `.ux-workspace` for React and `.ux-native.ux-iphone/.ux-ipad`, `.ux-task-nav`, `.ux-compact-view/.ux-split-view` for native, with data-device state |

`c` is the existing `uxContext()` object, not a new model/type. `native` is a
boolean. Replace `uxWorkspace(c,evidence)`/`uxNative(c)` bodies with calls to
this shared composition. Existing outer showcase scenario/surface/device/demo
controls remain; render `#ux-role` there only for non-app/empty contexts.
No duplicate IDs, new route/model fields or widget shell.
- [ ] Compact navigation uses separate accessible button composition; keep
  scenario IDs/source-order navigation and focus restoration. Add icon via
  existing renderer helpers only, not new glyph/image imports.
- [ ] Append the complete Task 11 functions before template generation/testing;
  do not claim GREEN for a partial JS working unit. Update only intentional
  app-header select assertions (role/language now present); widget select/
  input/nav count stays zero.

## Task 11 — Renderer: contextual actions/assistant and lifecycle GREEN

**Modify:** same JS/DOM files; no new service/store.

Replace the corresponding UX functions and `renderUserExperience` with this
complete second JS part. Existing global drawer lifecycle/focus trap stays
unchanged; only context-sheet dismissal events are intercepted, never review/
confirmation events. There is no new overlay implementation.

```javascript
function uxClear(){
  state.ux.review = null; state.ux.outcome = null; state.ux.expanded = false;
  state.ux.prompt = null; state.ux.notice = "";
  closeDrawer();
  var body = document.getElementById("drawer-body");
  if (body.querySelector("#ux-review,#ux-confirmation,#ux-context-sheet")) body.replaceChildren();
}
function uxAssistant(c){
  var prompts = ["recommendation","evidence","gaps"];
  var response = null;
  if (state.ux.prompt === "recommendation")
    response = c.scenario.recommendation.summary + " " + c.scenario.recommendation.why;
  if (state.ux.prompt === "evidence")
    response = srcList(c.scenario.src).concat(srcList(c.scenario.recommendation.src)).join(", ") ||
      uxChrome("missing");
  if (state.ux.prompt === "gaps")
    response = arr(c.role.gaps).concat(arr(c.scenario.gaps),arr(c.surface.gaps)).join(" \u00b7 ") ||
      uxChrome("missing");
  return h("section",{id:"ux-assistant"},h("h3",null,uxChrome("assistant")),
    h("p",null,uxChrome("offline")),h("p",null,uxChrome("limits")),
    prompts.map(function(prompt){
      return h("button",{id:"ux-prompt-" + prompt,type:"button",class:"btn",
        disabled:state.ux.demo !== "normal",onclick:function(e){
          if (!e.currentTarget.isConnected || e.currentTarget.closest("[hidden],[inert]") ||
              state.ux.scenario !== c.scenario.id || state.ux.demo !== "normal") return;
          state.ux.prompt = prompt;
          var sheet = document.getElementById("ux-context-sheet");
          if (sheet && drawer.classList.contains("open")){
            openDrawer(uxChrome("actions"),uxChrome("offline"),uxContextSheet(uxContext()));
            document.getElementById("ux-prompt-" + prompt).focus();
          } else uxFocusAfterRender("ux-prompt-" + prompt);
        }},uxChrome(prompt));
    }),
    response !== null ? h("p",{id:"ux-assistant-response",role:"status"},response) : null);
}
function uxActionsContent(c){
  return [
    h("button",{id:"ux-actions-close",type:"button",class:"btn",onclick:function(){
      uxCloseActions("ux-actions-open");
    }},uxChrome("close")),
    h("div",{class:"ux-work-review"},uxActionButtons(c.scenario,false)),
    uxAssistant(c)
  ];
}
function uxContextSheet(c){
  return h("section",{id:"ux-context-sheet",class:"ux-sheet"},uxActionsContent(c));
}
function uxAppActions(c){
  return h("aside",{id:"ux-app-actions","aria-label":uxChrome("actions")},
    h("button",{id:"ux-actions-open",type:"button",class:"btn",
      "aria-expanded":String(state.ux.expanded),"aria-controls":"ux-app-action-body",
      onclick:function(e){
        if (!e.currentTarget.isConnected || e.currentTarget.closest("[inert]")) return;
        if (state.ux.expanded) uxCloseActions("ux-actions-open");
        else uxOpenActions(c,"ux-actions-open");
      }},uxChrome("actions")),
    h("div",{id:"ux-app-action-body",hidden:!state.ux.expanded},
      uxCompact() ? null : uxActionsContent(c)));
}
function uxOpenActions(c, trigger){
  state.ux.expanded = true; state.ux.notice = "";
  var compact = uxCompact();
  uxFocusAfterRender(trigger);
  if (compact){
    openDrawer(uxChrome("actions"),uxChrome("offline"),uxContextSheet(c));
  } else uxFocusAfterRender("ux-actions-close",trigger);
}
function uxCloseActions(trigger){
  uxClear(); state.ux.notice = "cancelled";
  uxFocusAfterRender(trigger,"ux-actions-open");
}
function uxDismissContext(e){
  if (!drawer.classList.contains("open") ||
      !document.getElementById("drawer-body").querySelector("#ux-context-sheet")) return;
  e.preventDefault(); e.stopImmediatePropagation();
  uxCloseActions("ux-actions-open");
}
document.getElementById("drawer-close").addEventListener("click",uxDismissContext,true);
scrim.addEventListener("click",uxDismissContext,true);
document.addEventListener("keydown",function(e){
  if (e.key === "Escape") uxDismissContext(e);
},true);
window.addEventListener("resize",function(){
  if (state.view === "user-experience" && uxIsApp()){
    uxClear(); uxFocusAfterRender("ux-actions-open");
  }
});
function uxActionButtons(sc, inline){
  var firstChange = arr(sc.actions).find(function(a){
    return a.kind === "propose-change" && (!inline || a.primary);
  });
  return h("div",{class:"ux-actions"},arr(sc.actions).filter(function(a){
    return !inline || a.primary;
  }).map(function(a,i){
    var id = a === firstChange ? "ux-action-review" : "ux-action-" + i;
    return h("button",{id:id,type:"button",
      class:"btn" + (a.primary ? " primary ux-primary-action" : ""),
      disabled:state.ux.demo !== "normal" || !!state.ux.outcome,onclick:function(e){
        if (!e.currentTarget.isConnected || e.currentTarget.closest("[hidden],[inert]") ||
            (uxIsApp() && !state.ux.expanded)) return;
        uxReview(sc,a,id);
      }},a.label);
  }));
}
function uxReview(sc, action, trigger){
  if (state.view !== "user-experience" || state.ux.demo !== "normal" ||
      state.ux.outcome || state.ux.scenario !== sc.id || arr(sc.actions).indexOf(action) < 0) return;
  if (document.getElementById("drawer-body").querySelector("#ux-context-sheet")){
    closeDrawer(); document.getElementById("drawer-body").replaceChildren();
    state.ux.expanded = false;
    trigger = "ux-actions-open";
    uxFocusAfterRender(trigger);
  }
  var review = {role:state.ux.role,device:state.ux.device,scenario:sc.id,
    surface:state.ux.surface,action:action,trigger:trigger,step:"review"};
  state.ux.review = review;
  uxReviewDrawer(review);
}
function uxReviewActive(review){
  return state.view === "user-experience" && state.ux.review === review &&
    state.ux.demo === "normal" && state.ux.role === review.role &&
    state.ux.device === review.device && state.ux.scenario === review.scenario &&
    state.ux.surface === review.surface && drawer.classList.contains("open");
}
function uxCancel(review){
  if (!uxReviewActive(review)) return;
  uxClear(); uxFocusAfterRender(review.trigger,"ux-actions-open");
}
function uxReviewDrawer(review){
  var a = review.action, confirming = review.step === "confirm";
  var requiresConfirmation = a.kind === "propose-change" || a.requires_confirmation;
  openDrawer(a.label,"Offline simulation \u00b7 no business action",
    h("section",{id:confirming ? "ux-confirmation" : "ux-review",class:"ux-review-content"},
      h("h3",null,confirming ? "Separate confirmation \u00b7 simulation only" : "Review the proposed action"),
      h("p",null,a.description),uxAgent(a.agent_id),
      a.proposed_tool ? h("p",null,"Proposed tool (explanatory only): " + a.proposed_tool) : null,
      h("h4",null,"Permission requirements \u00b7 not grants"),
      arr(a.permission_requirements).length ? ul(a.permission_requirements) :
        h("p",null,"Integration permissions still need owner review."),
      evPills(a.src),
      h("p",null,confirming ?
        "Confirm only the local simulation. No service is contacted or business data changed." :
        "Reviewing does not create an outcome. A change proposal needs separate confirmation."),
      h("div",{class:"ux-actions"},
        requiresConfirmation ? h("button",{id:confirming ? "ux-confirm-action" :
          "ux-request-confirmation",type:"button",class:"btn primary",onclick:function(e){
            if (!e.currentTarget.isConnected || !uxReviewActive(review)) return;
            if (!confirming){
              review.step = "confirm"; uxReviewDrawer(review);
              document.getElementById("ux-confirm-action").focus();
              return;
            }
            if (review.step !== "confirm") return;
            state.ux.review = null;
            closeDrawer(); document.getElementById("drawer-body").replaceChildren();
            state.ux.outcome = a.label;
            uxFocusAfterRender("ux-simulated-outcome");
          }},confirming ? "Confirm local simulation" : "Continue to separate confirmation") : null,
        h("button",{id:"ux-cancel-action",type:"button",class:"btn",onclick:function(){
          uxCancel(review);
        }},requiresConfirmation ? "Cancel \u2014 no change" : "Close inspection"))));
}
function renderUserExperience(){
  var c = uxContext(), sc = c.scenario, app = !!sc && uxIsApp();
  return [h("section",{class:"ux-showcase",onkeydown:function(e){
    if (/^Arrow/.test(e.key)) e.stopPropagation();
  }},
    h("h2",{class:"sec"},"User Experience"),h("p",{class:"lead"},UX.meta.title),
    h("div",{id:"ux-notice",class:"ux-notice",role:"note"},
      h("b",null,"GA UX \u00b7 Offline simulation"),
      h("p",null,"Design concepts only. No MCP, tool or service calls. Stored selections are not consent or business approval."),
      h("p",null,"Role selection is a demo lens, not access control. No generated MCP, React or SwiftUI project.")),
    h("div",{class:"ux-controls","aria-label":"Showcase controls"},
      !app ? uxSelect("ux-role","Demo role",arr(UX.roles).map(function(r){
        return [r.id,r.label];
      }),state.ux.role,"role") : null,
      uxSelect("ux-scenario","Scenario",c.scenarios.map(function(s){
        return [s.id,s.title];
      }),state.ux.scenario,"scenario"),
      uxSelect("ux-surface","Selected surface",c.surfaces.map(function(f){
        return [f.surface,UX_SURFACES[f.surface]];
      }),state.ux.surface,"surface"),
      state.ux.surface === "ios-native" ? uxSelect("ux-device","Device concept",
        [["iphone","iPhone"],["ipad","iPad"]],state.ux.device,"device") : null,
      uxSelect("ux-demo-state","Synthetic demo state",Object.keys(UX_DEMO).map(function(k){
        return [k,k];
      }),state.ux.demo,"demo")),
    h("div",{class:"ux-actions"},h("button",{id:"ux-reset",type:"button",class:"btn",onclick:function(){
      uxClear(); state.ux.demo = "normal"; uxFocusAfterRender("ux-reset");
    }},"Reset local simulation")),uxDemoState(),
    sc ? [
      h("section",{class:"ux-card","aria-label":"Design context"},
        h("h3",null,c.role.label),
        h("p",null,arr(c.role.persona_bindings).map(function(b){
          return b.journey_id + " \u00b7 " + b.persona_role;
        }).join("; ")),
        h("p",null,"Journey " + sc.journey_id + " \u00b7 " + arr(sc.use_case_ids).join(", ")),
        h("p",null,c.surface.rationale),h("p",{class:"note"},
          "Selected in the supplied design model; not runtime consent.")),
      uxHost(state.ux.surface),
      h("section",{id:"ux-preview","data-surface":state.ux.surface,"aria-label":"Offline surface preview"},
        state.ux.surface === "react-control-plane" ? uxWorkspace(c) :
          state.ux.surface === "ios-native" ? uxNative(c) : uxChat(sc,state.ux.surface === "teams")),
      state.ux.outcome ? h("section",{id:"ux-simulated-outcome",class:"ux-result",
        role:"status",tabindex:"-1","aria-label":"Simulated result \u2014 no business change"},
        h("h3",null,"Simulated result \u2014 no business change"),h("p",null,state.ux.outcome),
        h("p",null,"Confirmed only in this offline demonstration. No service was called and nothing was created or changed. Reset to explore again.")) : null,
      !app ? h("div",{class:"ux-design-context"},uxEvidence(c),uxGaps(c),uxPermissions(sc)) : null
    ] : h("p",{id:"ux-empty",class:"ux-card",role:"status"},
      "No selected scenario for this role. Select another demo role; no other role's data is substituted."))];
}
```

- [ ] `uxAppActions(c)` returns `aside#ux-app-actions` with persistent
  `#ux-actions-open` (`aria-expanded`, `aria-controls`), initially collapsed.
  Expanded content has `#ux-actions-close`, existing action launchers in
  `.ux-work-review`, and `#ux-assistant`. Prompt buttons
  `#ux-prompt-recommendation`, `#ux-prompt-evidence`, `#ux-prompt-gaps` select
  existing summary/why, evidence IDs or gaps. Response
  `#ux-assistant-response[role=status]` is rendered **only after** a prompt.
  Visible offline/no-free-form-LLM notice; no empty chat pretending to answer.
- [ ] `uxOpenActions(c, trigger)` opens inline context on wide apps, existing
  global drawer `#ux-context-sheet` for compact phone/tablet. Modal context/nav
  sheet closes before the protected review dialog replaces it; never two
  overlays. `uxCloseActions(trigger)` clears prompt/review/result context,
  closes any context/review sheet, explicitly reports cancellation/no change
  and returns focus to `#ux-actions-open`; collapse never confirms.
- [ ] Keep `uxReview(sc,action,trigger)` and `uxReviewDrawer(review)`; add role/
  device binding and connected launcher guard, not a new permission state.
  Review token is exactly:

```javascript
var review = {
  role:state.ux.role, device:state.ux.device, scenario:sc.id,
  surface:state.ux.surface, action:action, trigger:trigger, step:"review"
};
```

Retain/extend the entire active guard:

```javascript
function uxReviewActive(review){
  return state.view === "user-experience" && state.ux.review === review &&
    state.ux.demo === "normal" && state.ux.role === review.role &&
    state.ux.device === review.device && state.ux.scenario === review.scenario &&
    state.ux.surface === review.surface && drawer.classList.contains("open");
}
```

Keep the `e.currentTarget.isConnected`, review-step and invalidate-before-result
checks inside the existing confirmation handler. After sheets, cancellation
uses the defined `uxFocusAfterRender(review.trigger,"ux-actions-open")` so a detached sheet
button does not lose focus. Inspect-only still has no simulated-change result.
- [ ] Extend `uxClear()` to clear prompt and any UX sheet body in addition to
  review/outcome/expanded; `uxChoose` already calls it for all business lenses.
  Preserve normal/loading/empty/error/denied gates, one bounded activation,
  reset, role/scenario/surface/device invalidation and no storage/network calls.
- [ ] Regenerate template/fresh DOM fixture; run
  `node --test tests/dom/user-experience.test.mjs`.
  Expected GREEN for all old/new guards/widgets/absent UX and source escaping;
  do not remove drawer-open guard or relax stale tests to get a pass.
- [ ] The old “workspace evidence/review panes are functional” DOM case now
  explicitly opens `#ux-actions-open` before clicking `.ux-work-review`.
  Keep its evidence ownership/existing review assertions unchanged. The native
  role/language controls replace the old app-preview zero-select expectation
  with exactly one role/language selector; widget zero-select remains unchanged.

## Task 12 — Renderer: real geometry/mobile browser RED→GREEN

**Modify:** existing `tests/e2e/user-experience.spec.mjs`, then template.css.
Reuse `choose`/`review`; existing widget tests/qualifiers remain.

- [ ] Add this actual browser test before new CSS. It reuses existing imported
  `test`/`expect` and `choose`; add a light/dark loop around the test if needed
  beside, not multiplied into every old screenshot combination:

```javascript
for (const colorScheme of ["light", "dark"]) {
  test(`CP13 planes, toggles and distinct mobile reflow (${colorScheme})`, async ({ page }, info) => {
    const capture = async name => {
      const image = info.outputPath(name + ".png");
      await page.screenshot({ path: image, fullPage: true });
      await info.attach(name, { path: image, contentType: "image/png" });
    };
    await page.emulateMedia({ colorScheme });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    await choose(page, "UXR-requester", "react-control-plane");
    const box = selector => page.locator(selector).boundingBox();
    const shell = await box(".ux-app");
    for (const selector of ["#ux-app-header", "#ux-app-footer"]) {
      const plane = await box(selector);
      expect(Math.abs(plane.x - shell.x)).toBeLessThanOrEqual(2);
      expect(Math.abs(plane.width - shell.width)).toBeLessThanOrEqual(2);
    }
    const left = await box("#ux-app-nav"), main = await box("#ux-app-main");
    const right = await box("#ux-app-actions");
    expect(left.x + left.width).toBeLessThanOrEqual(main.x + 2);
    expect(main.x + main.width).toBeLessThanOrEqual(right.x + 2);
    await expect(page.locator("#ux-actions-open")).toHaveAttribute("aria-expanded", "false");
    await page.locator("#ux-nav-toggle").press("Enter");
    await expect(page.locator("#ux-nav-toggle")).toBeFocused();
    await page.locator("#ux-actions-open").press("Enter");
    await expect(page.locator("#ux-actions-close")).toBeFocused();
    await page.locator("#ux-actions-close").press("Enter");
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    for (const [device, width, height] of [
      ["iphone", 390, 844], ["iphone", 844, 390],
      ["ipad", 768, 1024], ["ipad", 1024, 768], ["ipad", 320, 900],
    ]) {
      await page.setViewportSize({ width, height });
      await choose(page, "UXR-sales", "ios-native", device);
      await expect(page.locator(".ux-" + device)).toHaveCount(1);
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)).toBe(true);
      const controls = await page.locator(".ux-app button:visible, .ux-app select:visible").all();
      for (const control of controls) {
        const rect = await control.boundingBox();
        expect(rect.height).toBeGreaterThanOrEqual(44);
        expect(rect.width).toBeGreaterThanOrEqual(44);
      }
      if ((device === "iphone" && width === 390) || (device === "ipad" && width === 1024))
        await capture(`ux-ios-native-${device}-${colorScheme}-${width}`);
    }
    await page.setViewportSize({ width: 320, height: 900 });
    await choose(page, "UXR-sales", "ios-native", "iphone");
    const fontStress = await page.locator(".ux-app").evaluate(app => {
      const elements = [app, ...app.querySelectorAll("*")].filter(el => el instanceof HTMLElement);
      const sizes = elements.map(el => [el, parseFloat(getComputedStyle(el).fontSize)]);
      const previous = elements.map(el => [el, el.style.fontSize]);
      try {
        for (const [el, size] of sizes) el.style.fontSize = `${size * 2}px`;
        return {
          doubled: sizes.every(([el, size]) =>
            Math.abs(parseFloat(getComputedStyle(el).fontSize) - size * 2) < 0.1),
          fits: document.documentElement.scrollWidth <= innerWidth + 1
        };
      } finally {
        for (const [el, value] of previous) el.style.fontSize = value;
      }
    });
    expect(fontStress.doubled, "every app text/control font is actually doubled").toBe(true);
    expect(fontStress.fits, "320px layout reflows with actually doubled fonts").toBe(true);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)).toBe(true);
    await page.locator("#ux-actions-open").click();
    await expect(page.locator("#ux-context-sheet")).toBeVisible();
    await page.keyboard.press("Tab");
    expect(await page.locator("#drawer").evaluate(el => el.contains(document.activeElement))).toBe(true);
    await page.keyboard.press("Escape");
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    await page.setViewportSize({ width: 1440, height: 900 });
    await choose(page, "UXR-requester", "react-control-plane");
    if (await page.locator("#ux-nav-toggle").getAttribute("aria-expanded") === "true")
      await page.locator("#ux-nav-toggle").click();
    await capture(`control-plane-compact-${colorScheme}`);
    await page.locator("#ux-actions-open").click();
    await capture(`control-plane-actions-${colorScheme}`);
    await page.locator("#ux-actions-close").click();
    await choose(page, "UXR-sales", "ios-native", "iphone");
    await capture(`control-plane-role-${colorScheme}`);
  });
}
```

- [ ] Use Task 0 CI/cache environment, a **checked free** port and fresh
  explicit UX site. Run this focused RED before styling:

```powershell
$env:SITE_PORT = "4178"
if (Get-NetTCPConnection -LocalPort 4178 -State Listen -ErrorAction SilentlyContinue) {
    throw "Port occupied; choose another checked free port"
}
python tools/build_demo.py --out build/cp13-browser-red --no-png --user-experience plugin/skills/frontier-user-experience/examples/caldova-user-experience.json
if ($LASTEXITCODE -ne 0) { throw "Fresh UX build failed" }
python tools/build_site.py --out build/cp13-site-red --ux-demo build/cp13-browser-red --auth none
if ($LASTEXITCODE -ne 0) { throw "Fresh site build failed" }
$env:FRONTIER_SITE_DIR = Join-Path (Get-Location) "build/cp13-site-red"
$env:CI = "true"
node node_modules/@playwright/test/cli.js test tests/e2e/user-experience.spec.mjs --grep CP13
```

Expected actual missing-layout/44px RED; no core-only fixture or reused server.
No `--headed`/model overrides or fake-native proof. Non-PNG mode here is focused
DOM/layout development only, not full asset acceptance.
- [ ] Replace only app CSS: header/footer span grid, body left/main/right;
  expanded nav about 220px, compact 56px; contextual column 48px collapsed,
  bounded ~280px expanded. Main/nav/inspector `min-width:0`, wrapping text,
  bounded independent desktop scroll. Scope ≥44px controls to `.ux-app` and
  UX sheets, not compact widget styling. Use existing light/dark tokens.

Append this complete scoped CSS after the existing styles (higher-specificity
app rules override only old app frames; compact Copilot/Teams rules stay):

```css
.ux-app.ux-workspace,.ux-app.ux-native{
  display:block;container-type:inline-size;min-width:0;max-width:100%;
  padding:0;margin:16px auto;border:1px solid var(--line);
  border-radius:12px;background:var(--panel);overflow-wrap:anywhere
}
.ux-app.ux-workspace{width:100%}
.ux-app.ux-iphone{width:100%;max-width:560px}
.ux-app.ux-ipad{width:100%;max-width:1100px}
.ux-app #ux-app-header,.ux-app #ux-app-footer{
  width:100%;min-width:0;padding:16px;box-sizing:border-box;background:var(--chip)
}
.ux-app #ux-app-header{
  display:flex;align-items:center;flex-wrap:wrap;gap:12px;border-bottom:1px solid var(--line);
  padding-top:max(16px,env(safe-area-inset-top))
}
.ux-app #ux-app-footer{
  border-top:1px solid var(--line);padding-bottom:max(16px,env(safe-area-inset-bottom))
}
.ux-app .ux-app-name{flex:2 1 240px;min-width:0}
.ux-app .ux-control{flex:1 1 160px;min-width:0;max-width:100%}
.ux-app .ux-app-logo,.ux-app .ux-concept-mark{
  display:inline-flex;align-items:center;justify-content:center;flex:none;
  width:44px;height:44px;object-fit:contain
}
.ux-app .ux-concept-mark{border:1px solid var(--line);border-radius:50%;font-weight:700}
.ux-app .ux-planes{
  display:grid;grid-template-columns:220px minmax(0,1fr) 48px;gap:12px;padding:12px;min-width:0
}
.ux-app[data-nav-compact="true"] .ux-planes{grid-template-columns:56px minmax(0,1fr) 48px}
.ux-app[data-actions-open="true"] .ux-planes{grid-template-columns:220px minmax(0,1fr) 280px}
.ux-app[data-nav-compact="true"][data-actions-open="true"] .ux-planes{
  grid-template-columns:56px minmax(0,1fr) 280px
}
.ux-app #ux-app-main,.ux-app #ux-app-nav,.ux-app #ux-app-actions{
  min-width:0;max-height:70vh;overflow-y:auto;overflow-wrap:anywhere
}
.ux-app #ux-app-main{padding:0;background:var(--panel)}
.ux-app #ux-app-actions{align-self:stretch}
.ux-app .ux-work-evidence{padding:0;background:transparent}
.ux-app .ux-work-queue,.ux-app .ux-task-nav{display:flex;flex-direction:column;gap:8px}
.ux-app button,.ux-app select,.ux-sheet button,.ux-review-content button{
  min-width:44px;min-height:44px;max-width:100%;white-space:normal;overflow-wrap:anywhere
}
.ux-app #ux-nav-toggle,.ux-app #ux-actions-open{width:100%;padding:8px}
.ux-app .ux-nav-item{position:relative;display:flex;align-items:center;gap:8px;text-align:start}
.ux-app .ux-nav-item .ic-wrap{flex:none}
.ux-app .ux-nav-item svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.5}
.ux-app .ux-nav-tip{display:none}
.ux-app[data-nav-compact="true"] .ux-nav-label{
  position:absolute;width:1px;height:1px;clip-path:inset(50%);overflow:hidden
}
.ux-app[data-nav-compact="true"] .ux-nav-item:is(:hover,:focus-visible) .ux-nav-tip{
  display:block;position:absolute;z-index:2;inset-inline-start:0;top:100%;
  width:max-content;max-width:min(18rem,calc(100vw - 3rem));padding:8px;
  border:1px solid var(--line);background:var(--panel);color:var(--ink);white-space:normal
}
.ux-app h3{font-size:1.1em}
.ux-app h4{font-size:1em}
.ux-app #ux-app-action-body[hidden]{display:none}
.ux-sheet{
  min-width:0;max-height:calc(100dvh - 9rem);overflow-y:auto;overflow-wrap:anywhere;
  padding-bottom:max(12px,env(safe-area-inset-bottom))
}
.ux-sheet .ux-actions,.ux-sheet #ux-assistant{display:flex;flex-wrap:wrap;gap:8px}
.ux-sheet #ux-assistant h3,.ux-sheet #ux-assistant p{flex-basis:100%;min-width:0}
.ux-app.ux-iphone .ux-planes{display:flex;flex-direction:column}
.ux-app.ux-iphone #ux-app-main{order:0}
.ux-app.ux-iphone #ux-app-nav{order:1}
.ux-app.ux-iphone #ux-app-actions{order:2}
.ux-app.ux-iphone #ux-app-main,.ux-app.ux-iphone #ux-app-nav,
.ux-app.ux-iphone #ux-app-actions{max-height:none;overflow:visible}
.ux-app.ux-iphone .ux-task-nav{flex-direction:row;flex-wrap:wrap}
@container (max-width:759px){
  .ux-app .ux-planes{display:flex;flex-direction:column}
  .ux-app #ux-app-main{order:0}
  .ux-app #ux-app-nav{order:1}
  .ux-app #ux-app-actions{order:2}
  .ux-app #ux-app-main,.ux-app #ux-app-nav,.ux-app #ux-app-actions{
    max-height:none;overflow:visible
  }
  .ux-app .ux-task-nav,.ux-app .ux-work-queue{flex-direction:row;flex-wrap:wrap}
  .ux-app #ux-app-action-body{display:none}
}
```
- [ ] Use container-width responsive disclosure (not forced orientation):
  narrow app body one main-first column, nav/context via sheet/tab controls;
  iPad wide sidebar/main/detail/optional inspector, compact windows disclose.
  Use `env(safe-area-inset-*)`, `100dvh` bounded scrollable sheet bodies,
  normal text sizes and wrapping labels. No page overflow-hiding workaround.
- [ ] Regenerate template; run focused DOM module, then repeat the exact browser
  recipe with **fresh** `build/cp13-browser-green`/`build/cp13-site-green`
  directories and FRONTIER_SITE_DIR pointing to the latter. Run the same grep.
  Expected GREEN for measured app/mobile behaviour. Run the existing full UX
  module against that site as well to retain widget behaviour.
  Final whole proof is full-PNG `python tools/dev.py site e2e` **after** L1 in
  Task 18, using the existing dev fixture preparation.
  Text-size stress is automation evidence; actual browser zoom/screen reader/
  keyboard on a device remain explicit manual gaps, not certification.

## Task 13 — Builder: version-aware brandkit/pixel tests RED

**Modify:** `tests/unit/test_skill_brandkit.py`, `tests/e2e/brandkit.spec.mjs`.
Keep old nine mapping constants and profile regressions; don't edit Identity.

- [ ] Add current-profile assertions before producer/generation:
  manifest version 1.13.0, ten distinct glyphs/SVG/PNG, Factory/Workspace Preview,
  current file count 24 (20 images + two catalogues + manifest + full notice).
  Native Workspace is FolderOpen, documentation glyph folder-open; unknown
  1.13.1 refused. Existing old 1.12.1/.2 source-copy tests use nine mappings.
- [ ] Existing real source-copy helper copies current mapped SKILL sources,
  not `module.NATIVE` blindly. Require old-profile copies use explicit
  `native_for_version("1.12.2")`, current copies use
  `native_for_version("1.13.0")`; no fabricated old source as current proof.
  Current real-source metadata tests use actual 1.13.0 text/version. Historical
  profile unit fixtures retain nine folders and change only their temporary
  manifest/SKILL version lines to the explicitly tested old version; they are
  synthetic policy regressions, not historical artefact reproduction. No
  production codemod or historical source/hash rewrite.
  The existing source-copy helper also copies the trusted
  `tools/skill_brandkit.py` bytes because the current manifest now records its
  producer hash. Alternate roots never supply executable helpers.
  Add mutation tests for missing/new non-Fluent path/licence/grid, duplicate
  geometry, source mismatch, typed quotes, unknown version; preserve all old
  checker read-only/no-fallback/programmer-error tests.
- [ ] Run `python -B -m unittest tests.unit.test_skill_brandkit -v`.
  Expected RED: producer still accepts only nine/old versions and tracked assets
  still old. Add browser count **10/20/10** before generating assets: ten rows,
  20 decoded images, ten unique decoded PNG pixel hashes, IoU >0.9 for all pairs.
  Run `node node_modules/@playwright/test/cli.js test tests/e2e/brandkit.spec.mjs`
  RED against actual current tracked files. No header-only PNG/synthetic ROOT.

## Task 14 — Builder/parent: exact ten mapping, generation and pixels GREEN

**Modify:** existing `tools/skill_brandkit.py`; generated docs/brandkit only.
Do not create a glyph helper file or change Identity's `glyphs.json`.

- [ ] Preserve `NATIVE`/`GLYPHS` as old nine maps. Implement
  `native_for_version(version: str) -> dict[str,str]` and
  `glyphs_for_version(version: str) -> dict[str,str]`: exact 1.12.1/.2 returns
  old maps; exact 1.13.0 appends Workspace FolderOpen/folder-open; anything
  else raises ValueError. Version-dependent optional set includes Workspace
  only for 1.13.0. Existing shared maturity/quote helpers stay authoritative.

Complete finite mapping helpers in the existing producer:

```python
def native_for_version(version: str) -> dict[str, str]:
    if isinstance(version, str) and version in {"1.12.1", "1.12.2"}:
        return dict(NATIVE)
    if version == "1.13.0":
        return dict(NATIVE, **{"frontier-workspace": "FolderOpen"})
    raise ValueError("unreviewed reference version")

def glyphs_for_version(version: str) -> dict[str, str]:
    if isinstance(version, str) and version in {"1.12.1", "1.12.2"}:
        return dict(GLYPHS)
    if version == "1.13.0":
        return dict(GLYPHS, **{"frontier-workspace": "folder-open"})
    raise ValueError("unreviewed reference version")
```
- [ ] Add the actual verified MIT path constant here, not in the plugin library:

```python
FOLDER_OPEN_FILLED = (
    "M5.25 3C3.45507 3 2 4.45507 2 6.25V15.1618L4.04451 11.6206"
    "C4.8037 10.3057 6.20674 9.49561 7.72512 9.49561L20 9.49561V8.75"
    "C20 6.95507 18.5449 5.5 16.75 5.5H11.5607L9.71967 3.65901"
    "C9.29771 3.23705 8.72542 3 8.12868 3H5.25ZM7.72512 10.9956"
    "L20.7445 10.9956C22.4765 10.9956 23.5591 12.8706 22.6931 14.3706"
    "L19.6569 19.6294C19.1657 20.4802 18.2578 21.0044 17.2753 21.0044"
    "H4.25594C2.52389 21.0044 1.44136 19.1294 2.30738 17.6294"
    "L5.34355 12.3706C5.83479 11.5198 6.74264 10.9956 7.72512 10.9956Z"
)
FOLDER_OPEN_SOURCE = (
    "https://raw.githubusercontent.com/microsoft/fluentui-system-icons/"
    "91e52acae0cb84401d22a20e893a4b050218344d/assets/Folder%20Open/"
    "SVG/ic_fluent_folder_open_24_filled.svg"
)
```

The complete changed producer methods below reuse **defined current**
`_object`, `_read`, `_safe_path`, `_trusted_raster`, `frontmatter`,
`maturity_fields`, `maturity_errors`, `quoted_metadata_errors`, `json_bytes`,
`sha256_bytes`, `SCRIPTS`, `GLYPH_PATH`, `UPSTREAM`, `NOTICE`, `ROOT`.
Keep existing build/check/new-destination handling unchanged. Add `import copy`
to the existing imports; no helper split, new tool or executable alternate root.

```python
def skill_metadata(text: str, name: str, version: str) -> dict:
    native = native_for_version(version)
    if not isinstance(text, str) or name not in native:
        raise ValueError("unsupported skill metadata")
    block = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if block is None:
        raise ValueError("frontmatter missing")
    metadata = re.findall(r"(?ms)^metadata:\s*\n(.*?)(?=^\S|\Z)", block[1])
    if len(metadata) != 1:
        raise ValueError("one owned metadata block required")
    for field in ("version", "maturity", "optional", "requires_preview_ack", "icon"):
        if len(re.findall(rf"(?m)^  {field}:", metadata[0])) != 1:
            raise ValueError("one owned metadata field required")
    if len(re.findall(r"(?m)^name:", block[1])) != 1:
        raise ValueError("one name required")
    fields = frontmatter(text)
    if fields.get("name") != name or fields.get("metadata.version") != version:
        raise ValueError("source name/version differs")
    result = maturity_fields(fields)
    errors = quoted_metadata_errors(text) + maturity_errors(name, dict(result, version=version))
    optional = {"frontier-process", "frontier-agent-factory", "frontier-user-experience"}
    if version == "1.13.0":
        optional.add("frontier-workspace")
    if result.get("optional") is not (name in optional):
        errors.append("optionality differs")
    icon = re.findall(r"(?m)^  icon:[ \t]*([^\r\n]*)\r?$", metadata[0])[0].strip()
    if len(icon) >= 2 and icon[0] == icon[-1] and icon[0] in "\"'":
        icon = icon[1:-1]
    if icon != native[name]:
        errors.append("native icon differs")
    if errors:
        raise ValueError("; ".join(errors))
    return dict(result, native_icon=icon)

def render_assets(lib: dict, root: Path = ROOT, *, version: str = "1.12.2") -> dict[str, bytes]:
    mapping = glyphs_for_version(version)
    lib = copy.deepcopy(_object(lib, "glyph library"))
    if lib.get("schema") != "agent-glyphs/1.0" or type(lib.get("viewBox")) is not int or lib["viewBox"] != 24:
        raise ValueError("glyph schema/grid differs")
    fluent = _object(_object(lib.get("sources"), "sources").get("fluent"), "Fluent source")
    if fluent.get("license") != "MIT" or fluent.get("url") != UPSTREAM:
        raise ValueError("Fluent licence/source differs")
    glyphs = _object(lib.get("glyphs"), "glyphs")
    if version == "1.13.0":
        if "folder-open" in glyphs:
            raise ValueError("unexpected duplicate folder glyph")
        glyphs["folder-open"] = {"source": "fluent", "filled": [FOLDER_OPEN_FILLED]}
    raster = _trusted_raster(root)
    assets = {}
    for name, key in mapping.items():
        glyph = _object(glyphs.get(key), "glyph")
        paths = glyph.get("filled")
        if glyph.get("source") != "fluent" or not isinstance(paths, list) or not 1 <= len(paths) <= 16:
            raise ValueError("verified bounded Fluent paths required")
        coverages = []
        for path in paths:
            if (not isinstance(path, str) or not path.strip() or len(path) > 16384
                    or re.fullmatch(r"[MmLlHhVvCcSsQqTtAaZz0-9eE+.,\s-]+", path) is None):
                raise ValueError("unsafe glyph path")
            try:
                segments = raster.parse_path(path)
                if not segments or segments[0][0] != "M" or any(
                    not math.isfinite(value) or abs(value) > 10000
                    for segment in segments for value in segment[1:]
                ):
                    raise ValueError("invalid glyph coordinates")
                coverage = raster.fill_coverage(
                    raster.flatten(path, transform=(4.0, 4.0, 48.0, 48.0)), 192, 192)
                if not any(value > 0 for value in coverage):
                    raise ValueError("empty glyph coverage")
            except (ValueError, OverflowError) as error:
                raise ValueError("invalid glyph geometry") from error
            coverages.append(coverage)
        canvas = raster.Canvas(192, 192, "#FFFFFF")
        for coverage in coverages:
            canvas.blend(coverage, "#000000")
        svg_paths = "".join(f'<path d="{html.escape(path, quote=True)}"/>' for path in paths)
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">'
            f"<title>{html.escape(name)} reference illustration</title>"
            '<rect width="192" height="192" fill="#FFFFFF"/>'
            f'<g transform="translate(48 48) scale(4)" fill="#000000">{svg_paths}</g></svg>\n'
        )
        assets[f"assets/{name}.svg"] = svg.encode("utf-8")
        assets[f"assets/{name}.png"] = canvas.png()
    for suffix in (".svg", ".png"):
        if len({data for name, data in assets.items() if name.endswith(suffix)}) != len(mapping):
            raise ValueError("distinct reference assets required")
    return assets

def _catalogue(assets: bool = False, *, version: str = "1.12.2") -> bytes:
    native, glyphs = native_for_version(version), glyphs_for_version(version)
    prefix = "../" if assets else ""
    wiki = "../../wiki" if assets else "../wiki"
    asset_prefix = "" if assets else "assets/"
    text = (
        "# Skill documentation reference\n\n| Field | Value |\n|---|---|\n"
        "| Version | 0.1 |\n| Date | 2026-12-05 |\n| Author | AI-assisted generator |\n"
        "| Status | Reference; not brand approval or runtime acceptance |\n"
        f"| Scope | {len(native)} documentation illustrations outside the plugin |\n"
        f"| References | [Wiki]({wiki}/README.md), [Manifest]({prefix}manifest.json), "
        f"[Full MIT notice]({prefix}fluent-license.txt) |\n\n"
        "Neutral black/white 192px documentation tiles, not a corporate logo/palette, "
        "customer brand, Entra identity or native icon loader. FinOps is source-only. "
        "Native keys and documentation glyphs are deliberately separate. "
        "Current-source hashes do not claim these assets existed in the inspected baseline.\n\n"
        f"[Microsoft Fluent UI System Icons]({UPSTREAM}), MIT, Copyright (c) 2020 Microsoft Corporation. "
        "Existing glyph retrieval: 2026-10-28; licence observed: 2026-12-05. "
        "The additional 1.13.0 Folder Open path was observed on 2026-12-05.\n\n"
        "| Skill | Native key | Documentation glyph | SVG | PNG |\n|---|---|---|---|---|\n"
    )
    for name, icon in native.items():
        text += (
            f"| [{name}]({wiki}/skills/{name}.md) | `{icon}` | `{glyphs[name]}` | "
            f"[SVG]({asset_prefix}{name}.svg) | "
            f"![{name} reference illustration]({asset_prefix}{name}.png) |\n"
        )
    if assets:
        text += "\n[Reference catalogue](../README.md)\n"
    else:
        text += "\n[Asset catalogue](assets/README.md)\n"
    return text.encode("utf-8")

def expected_files(root: Path = ROOT) -> dict[str, bytes]:
    root = _safe_path(root)
    product_path = "plugin/package/manifest.json"
    product_bytes = _read(root / product_path)
    product = _object(json.loads(product_bytes), "product")
    version = product.get("version")
    if not isinstance(version, str):
        raise ValueError("product version must be a string")
    native, glyphs = native_for_version(version), glyphs_for_version(version)
    registered = product.get("agentSkills")
    if (not isinstance(registered, list) or len(registered) != len(native)
            or any(not isinstance(row, dict) or set(row) != {"folder"} for row in registered)
            or [row["folder"] for row in registered] != [f"skills/{name}" for name in native]):
        raise ValueError("exact named skill registration required")
    sources = (
        GLYPH_PATH, f"{SCRIPTS}/raster.py", f"{SCRIPTS}/identity_lib.py",
        "tools/fe_lib.py", product_path,
        *(f"plugin/skills/{name}/SKILL.md" for name in native),
    )
    if version == "1.13.0":
        sources += ("tools/skill_brandkit.py",)
    inputs = {name: _read(root / name) for name in sources}
    metadata = {
        name: skill_metadata(inputs[f"plugin/skills/{name}/SKILL.md"].decode("utf-8"), name, version)
        for name in native
    }
    files = render_assets(_object(json.loads(inputs[GLYPH_PATH]), "glyph library"), root, version=version)
    manifest = {
        "schema": "frontier-skill-brandkit/1.0", "version": version,
        "source_baseline": {
            "revision": ("b397e96dbe8458a5892d497ff05c17aa9c52030b" if version == "1.13.0"
                         else "a1479f5792877ed06ebbe69d50797b026b69caa2"),
            "role": "inspected base; no claim these generated assets existed in that commit",
        },
        "sources": {name: sha256_bytes(data) for name, data in inputs.items()},
        "license": {
            "spdx": "MIT", "copyright": "Copyright (c) 2020 Microsoft Corporation",
            "upstream_url": UPSTREAM, "license_url": f"{UPSTREAM}/blob/main/LICENSE",
            "observed": "2026-12-05", "glyph_retrieval": "2026-10-28",
            "path": "fluent-license.txt", "sha256": sha256_bytes(NOTICE.encode("utf-8")),
        },
        "render": {"method": "trusted-stdlib-raster", "style": "filled", "size": 192,
                   "viewBox": 24, "scale": 4, "offset": 48,
                   "foreground": "#000000", "background": "#FFFFFF"},
        "skills": [],
    }
    if version == "1.13.0":
        manifest["additional_glyphs"] = {"folder-open": {
            "source_url": FOLDER_OPEN_SOURCE,
            "revision": "91e52acae0cb84401d22a20e893a4b050218344d",
            "observed": "2026-12-05", "license": "MIT",
            "path_sha256": sha256_bytes(FOLDER_OPEN_FILLED.encode("utf-8")),
        }}
    for name in native:
        row = dict(name=name, glyph=glyphs[name], source=f"plugin/skills/{name}/SKILL.md", **metadata[name])
        for kind in ("svg", "png"):
            path = f"assets/{name}.{kind}"
            row[kind] = {"path": path, "sha256": sha256_bytes(files[path]), "bytes": len(files[path])}
        manifest["skills"].append(row)
    files.update({
        "manifest.json": json_bytes(manifest), "fluent-license.txt": NOTICE.encode("utf-8"),
        "README.md": _catalogue(version=version),
        "assets/README.md": _catalogue(assets=True, version=version),
    })
    return files
```

Complete CLI replacement keeps the same flags/exit/error boundary, with truthful
current 24-file/ten-pair versus old 22-file/nine-pair messages:

```python
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "docs/brandkit")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        product = _object(json.loads(_read(ROOT / "plugin/package/manifest.json")), "product")
        count = len(native_for_version(product.get("version")))
        if args.check:
            errors = check(ROOT, args.out)
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            print(f"brandkit check: {count * 2 + 4} files verified; no files rewritten")
        else:
            build(ROOT, args.out)
            print(f"brandkit built: {count} reference pairs and full MIT notice")
    except (OSError, ValueError) as error:
        print(f"brandkit refused: {error}", file=sys.stderr)
        return 1
    return 0
```

Current main and that icon revision were read and have identical path bytes;
Microsoft copyright 2020, MIT notice observed 5 December. No private source
or unverifiable substitute. Manifest records actual UTF-8 path hash plus
source URL/revision/observed date in an `additional_glyphs` object for 1.13.0
only, and includes producer source hash; old-profile manifest shape stays.
- [ ] Extend existing signatures with explicit version where needed:
  `render_assets(lib: dict, root: Path=ROOT, *, version: str="1.12.2")`,
  `_catalogue(assets: bool=False, *, version: str="1.12.2")`.
  `expected_files(root: Path=ROOT)` reads actual product version then passes it.
  For 1.13.0 only, deep-copy lib and add verified
  `{"source":"fluent","filled":[FOLDER_OPEN_FILLED]}` under folder-open before
  existing path/coverage validation. Never modify source library or add runtime
  fallback. Render exact current mapping count, old nine geometry unchanged.
- [ ] Expected_files validates exact registered folder order/version; source
  SKILL read list uses named map, optionality/maturity/native icons guarded.
  Current manifest/catalogue title/text/CLI counts say ten/24; old nine source
  profiles remain nine/22. Source_baseline for 1.13.0 is inspected b397, explicitly
  not a claim new assets existed then. Keep complete notice and 192px black/
  white geometry, no palette/logo/native-loader change.
- [ ] Build into new `build/brandkit-1130`, check it read-only, repeat into
  `build/brandkit-1130-repeat` and compare every byte using expected_files.
  Parent replaces **only current tracked generated** docs/brandkit with trusted
  generated bytes after checks; no old release/fixture edit or unchecked delete.
  Reuse build/check methods; do not hand-edit generated manifest/catalogues.
  Exact CLI commands:

```text
python tools/skill_brandkit.py --out build/brandkit-1130
python tools/skill_brandkit.py --out build/brandkit-1130 --check
python tools/skill_brandkit.py --out build/brandkit-1130-repeat
python tools/skill_brandkit.py --out build/brandkit-1130-repeat --check
```

  The parent refreshes current tracked files from `expected_files()` only after
  both generated maps equal it; any unexpected current file is a stop/review
  condition, not permission for a broad directory delete. Record actual new
  source/asset hashes and check the complete current output after refresh.
- [ ] Run `python tools/skill_brandkit.py --check`, unit module and existing
  brandkit browser test. Expected GREEN: ten actual decoded pairs, licence/
  source/output hashes, IoU>0.9, no external requests. Existing tracked-current
  guard `test_real_registered_sources_distinct_assets_and_exclusive_build`
  remains required by L1. Newly generated docs links wait for Task 16's page.

## Task 15 — Builder: raster RED, actual measurement, fixture-only generation GREEN

**Create:** `tests/unit/test_demo_raster_1130.py`; then measured new fixture.
**Modify after proof only:** tools/demo_raster and current finite expectations.
No producer/helpers/defaults/old pins/fixtures change.

- [ ] Add the focused inherited synthetic refusal tests:

```python
from tests.unit import test_demo_raster_1120 as fixtures

class ControlPlaneWorkspace1130Raster(fixtures.UserExperience1120Raster):
    version = "1.13.0"
    profile_field = "CONTROL_WORKSPACE_INPUT_PROFILE"
```

Run `python -B -m unittest tests.unit.test_demo_raster_1130 -v` RED before
named profile support. Preserve tamper/no-write/present-release authority.
Only the now-approved **negative** 1.13.0 in the inherited future tuple moves
to 1.13.1; 1.12.3 stays refused, no other old assertions/hashes change.
- [ ] Build actual normal non-PNG inputs:
  `python tools/build_demo.py --out build/cpws-1130-measure --no-png`.
  Expected `variant: svg-only`; not final raster proof. First compare preserved
  Identity producer/kit/examples/default source bytes with b397:

```powershell
git diff --exit-code b397e96dbe8458a5892d497ff05c17aa9c52030b -- plugin/skills/frontier-agent-identity/scripts plugin/skills/frontier-agent-identity/kit plugin/skills/frontier-agent-identity/examples plugin/skills/frontier-blueprint/templates/blueprint-defaults.json
if ($LASTEXITCODE -ne 0) { throw "Identity/default preservation differs; stop" }
```

- [ ] Run this **one complete PowerShell/stdin recipe**. It measures all actual
  generated inputs and historical asset bytes before exclusively writing only
  the new JSON fixture; it never rewrites policy source or trusts a cache/ZIP.
  Shell variables remain in the same invocation:

```powershell
$report = Get-Content build/cpws-1130-measure/build-report.json -Raw | ConvertFrom-Json
$kit = $report.identity.kit
if (-not $kit) { throw "Actual kit path missing" }
$recipe = @'
import json
import stat
import sys
from pathlib import Path

if sys.version_info[:2] != (3, 11):
    raise SystemExit("Python 3.11 required")
sys.path.insert(0, str(Path.cwd() / "tools"))
from fe_lib import ROOT, load_module, sha256_bytes
raster = load_module(ROOT / "tools/demo_raster.py", "cpws1130_measure")
OLD_SHA = "baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea"
NEW_SHA = "c0c298eaef2db4f5972869ac97c507a00c68ccf158d7fd109871671dedf9e416"
BASE_SHA = "46d37eef1a55f8655c4d09447b6335e39ec3b356621186339404c813ecfa5d15"

def unlinked(path):
    for current in (path, *path.parents):
        info = current.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("link/reparse refused")

def regular(path):
    unlinked(path)
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("regular file required")
    return path.read_bytes()

def inventory(folder):
    unlinked(folder)
    if not folder.is_dir():
        raise ValueError("directory required")
    files = {}
    folded = set()
    for path in folder.rglob("*"):
        unlinked(path)
        relative = path.relative_to(folder).as_posix()
        if relative.casefold() in folded:
            raise ValueError("case alias refused")
        folded.add(relative.casefold())
        if path.is_file():
            files[relative] = path
        elif not path.is_dir():
            raise ValueError("special entry refused")
    return files

def run():
    if len(sys.argv) != 3 or sys.argv[2] not in {"measure", "generate"}:
        raise ValueError("kit and measure/generate required")
    kit = Path(sys.argv[1]).absolute()
    if raster.BASE_PROFILE_SHA256 != BASE_SHA or raster.WIKI_INPUT_PROFILE_SHA256 != OLD_SHA:
        raise ValueError("old source pins differ")
    old_path = ROOT / "tests/fixtures/caldova-raster-1.12.2-inputs.json"
    if ROOT / raster.WIKI_INPUT_PROFILE != old_path:
        raise ValueError("old fixture path differs")
    old_bytes = regular(old_path)
    raster._verify(old_bytes, OLD_SHA, "old profile")
    base_path = raster.PROFILE / "manifest.json"
    raster._verify(regular(base_path), BASE_SHA, "base profile")
    base = raster._read_record(base_path, "base")
    if base.get("schema") != "frontier-demo-raster/1.0" or base.get("version") != "1.4.0":
        raise ValueError("base schema/version differs")
    if base.get("source_archive_sha256") != raster._release_identity_digest("1.6.0"):
        raise ValueError("release ancestry differs")
    expected, _ = raster._current_inputs(base["inputs"], "1.12.2")
    files = inventory(kit)
    actual = {name: path for name, path in files.items()
              if path.suffix.lower() != ".png" and path != kit / "README.md"}
    if len(expected) != 205 or set(actual) != set(expected):
        raise ValueError("actual 205-input inventory differs")
    for name, digest in expected.items():
        raster._verify(regular(actual[name]), digest, "actual input")
    assets = base["assets"]
    asset_root = raster.PROFILE / "assets"
    old_assets = inventory(asset_root)
    if len(assets) != 223 or set(old_assets) != set(assets):
        raise ValueError("actual 223-asset inventory differs")
    for name, digest in assets.items():
        data = regular(old_assets[name])
        if old_assets[name].suffix.lower() != ".png" or not data.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("old asset is not PNG")
        raster._verify(data, digest, "old asset")
    produced_pngs = {name: path for name, path in files.items() if path.suffix.lower() == ".png"}
    if not set(produced_pngs) <= set(assets):
        raise ValueError("unexpected produced PNG")
    for name, path in produced_pngs.items():
        raster._verify(regular(path), assets[name], "produced PNG")
    record = json.loads(old_bytes)
    record["version"] = "1.13.0"
    candidate = (json.dumps(record, indent=2) + "\n").encode("utf-8")
    if sha256_bytes(candidate) != NEW_SHA:
        raise ValueError("prospective digest differs")
    print("actual parity: 205/205 inputs, 223/223 old assets; candidate " + NEW_SHA)
    if sys.argv[2] == "generate":
        target = ROOT / "tests/fixtures/caldova-raster-1.13.0-inputs.json"
        unlinked(target.parent)
        with target.open("xb") as stream:
            stream.write(candidate)
        if regular(target) != candidate:
            raise ValueError("new fixture bytes differ")
        print("only new 1.13.0 fixture generated")

try:
    run()
except (OSError, ValueError, KeyError, raster.RasterProfileError):
    raise SystemExit("measurement refused; no policy or old record rewritten")
'@
$recipe | python -B - $kit measure
if ($LASTEXITCODE -ne 0) { throw "Actual parity failed; stop" }
$recipe | python -B - $kit generate
if ($LASTEXITCODE -ne 0) { throw "Fixture generation failed; stop" }
Get-FileHash tests/fixtures/caldova-raster-1.13.0-inputs.json -Algorithm SHA256
```

The supplied prospective digest is **not** actual parity evidence. This recipe
is future work, not executed here. Any 205/223/hash/source mismatch stops;
no changed old fixtures, cache/golden ZIP substitution or producer repair.
Existing new fixture is refused, not overwritten.
- [ ] Only after actual proof, manually patch the literal named pin/mapping:

```python
CONTROL_WORKSPACE_INPUT_PROFILE = "tests/fixtures/caldova-raster-1.13.0-inputs.json"
CONTROL_WORKSPACE_INPUT_PROFILE_SHA256 = "c0c298eaef2db4f5972869ac97c507a00c68ccf158d7fd109871671dedf9e416"
```

Add only `"1.13.0"` to existing PREVIEW_VERSIONS and exactly
`"1.13.0": (CONTROL_WORKSPACE_INPUT_PROFILE, CONTROL_WORKSPACE_INPUT_PROFILE_SHA256)`
in `_current_inputs` profiles. Archive preview means unreleased/no authoritative
archive digest, not skill maturity. Preserve every existing pin/release check.
- [ ] Add only 1.13.0 to listed **current** finite expectation sets; move only
  two verified synthetic 1.13.0 negatives to 1.13.1. Run:

```text
python -B -m unittest tests.unit.test_demo_raster_1130 tests.unit.test_demo_raster_1122 tests.unit.test_demo_raster_1120 tests.unit.test_demo_raster_1111 tests.unit.test_demo_raster_111 tests.unit.test_demo_raster_1101 tests.unit.test_demo_raster_110 tests.unit.test_demo_raster_19 tests.unit.test_demo_raster_17 tests.unit.test_demo_raster -v
python tools/build_demo.py --out build/cpws-1130-full
```

Expected GREEN for inherited tamper/no-write/unknown/published authority and
actual full demo restored 223/verified 205/current Identity validation/tests.
No old hash changes. Save actual measurement/source qualification privately.

## Task 16 — Parent/prose owner: current docs, bounded CP13/WS13 links and wiki 19

**Modify:** current guidance/file map. Prose uses strict docs/link/source review,
not fictional failing code tests. Checker changes/tests still require RED.

- [ ] First extend `test_wiki_108.py` current NAMES by Workspace, and
  `PreviewMaturityDocumentation.test_working_agreement_catalogue_names_all_nine_registered_skills`
  in `test_docs_contract.py` to a finite **current** count:
  `{"1.12.2":9,"1.13.0":10}[manifest["version"]]` with unknown-version refusal
  retained by existing policy. No disabling preservation checks. Run:
  `python -B -m unittest tests.unit.test_wiki_108 tests.unit.test_docs_contract -v`
  RED for missing page/current registration prose. Preserve all historical
  identifier/content/hash fixtures and fourteen UX1 requirement pairs.
- [ ] Add Workspace page with existing seven headings: Purpose and routing,
  Inputs, Steps and commands, Outputs, Caldova example, Review and failures,
  Limits. Link actual SKILL/contract/host guidance/brandkit; complete flag
  walkthrough computes real input hashes, not synthetic approval/host creation.
  Wiki now exactly 19 Markdown pages: 10 skills, 7 guides, 2 catalogues.
  Update coupled wiki/catalogues/current guides and explicit neighbour routing.
- [ ] Parent updates AGENTS section 1 inventory only, root/plugin/docs guides,
  current version notices and changelog. Published 1.12.0 download/install
  references remain actual release; label 1.13.0 candidate truthfully. Route
  Workspace only on explicit planning/check request, not after every engagement/
  PRD. Existing Step 7 save/sharing and customer publication safeguards remain;
  Workspace proposal files do not bypass them.
- [ ] In **both existing UX development blocks** add
  `### 1.13.0 Control-plane and Workspace candidate` before the existing
  1.12.2 subsection, not a new top H2. PRD has exactly CP13-01–08 and WS13-01–08
  rows with spec links; companion design has matching flow/verification labels
  and links. No new FR/AC/D/TD/ADR numeric IDs or old ID renumbering.
  A.12/A.13 new **qualified paragraphs before historical tables** record design
  approval, exact-plan approval only if actually obtained, no milestone/date,
  stacked predecessor/human release limits and unresolved protected routing.
  B.9 new qualified paragraph within existing qualification region records
  actual new-source tests/manual gaps; never relabel historical counts.
- [ ] Add focused pair/label/link assertions to `test_docs_contract.py` using
  existing paired UX regions; mutations of historical ID/text/hash must still
  fail. Preserve `prd-design-identifiers.json`, section-content digests and
  exactly fourteen original UX1 FR/AC rows. No new strip/skip to hide a failure.
- [ ] UX method/guide explains five logical planes, compact Nav distinction,
  one role selector, EN/DE authored-language notice, offline prompts and
  protected dialog lifecycle; phone/tablet are HTML not native. Retain existing
  Copilot/Teams source dates and widget limits; 5 December public shell sources
  do not refresh 3 December host capability facts.
- [ ] Review Workspace hand-off against dated public sources: team workspaces
  versus personal projects, private individual chats, possible linked-file
  access consequences and unsupported external Notebook sharing. No SDK/
  availability/tenant acceptance claim. Private/classified references remain
  unimported/unlinked; sample names only Caldova and unresolved owner fields.
- [ ] Run `python tools/dev.py docs --strict` and the focused wiki/docs tests.
  Expected GREEN after actual brandkit/page links exist; report any preserved
  historical link issue for narrow current-link repair, never rewrite history.

## Task 17 — Parent: regenerate, repeat all bytes and exact extracted package

No parallel generators/checkers touching dist/build/site/current captures.
**Commands:** existing template/package/demo/docs-demo; no generated hand edits.

- [ ] Run `python tools/dev.py template package demo docs-demo`.
  Expected current template/install manifest/core docs/demo match sources,
  core remains core-only; dedicated UX fixture remains explicit, no new
  automatic skill or FinOps/default behaviour.
- [ ] Repeat sanctioned package/core/explicit UX generation in fresh local
  directories, retaining input hashes. Run this complete ignored-output/stdin
  proof; Workspace CLI repeat/source self-tests are already in Task 8:

```powershell
$repeat = @'
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

root = Path.cwd()
sys.path.insert(0, str(root / "tools"))
from fe_lib import DEMO_HTML_NAME, load_module
pkg = load_module(root / "tools/build_package.py", "cpws1130_repeat_pkg")
demo = load_module(root / "tools/build_demo.py", "cpws1130_repeat_demo")
bundle = load_module(root / "tools/build_release.py", "cpws1130_repeat_bundle")
brand = load_module(root / "tools/skill_brandkit.py", "cpws1130_repeat_brand")
selftest = load_module(root / "tools/selftest.py", "cpws1130_repeat_selftest")
names = set(brand.native_for_version("1.13.0"))
assert len(names) == 10

def tree(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes()
            for p in folder.rglob("*") if p.is_file()}

with tempfile.TemporaryDirectory(dir=root / "build", prefix="cpws1130-proof-") as tmp:
    work = Path(tmp)
    package_maps, demo_maps, ux_maps = [], [], []
    for name in ("one", "two"):
        dist = work / ("dist-" + name)
        assert pkg.main(["--dist", str(dist)]) == 0
        core = work / ("core-" + name)
        assert demo.main(["--out", str(core)]) == 0
        demo_maps.append(tree(core))
        bundle.DEMO_DIR = core
        assert bundle.main(["--dist", str(dist)]) == 0
        package_maps.append(tree(dist))
        ux = work / ("ux-" + name)
        assert demo.main([
            "--out", str(ux), "--user-experience",
            str(root / "plugin/skills/frontier-user-experience/examples/caldova-user-experience.json"),
        ]) == 0
        ux_maps.append(tree(ux))
        assert (ux / DEMO_HTML_NAME).is_file()
    assert package_maps[0] == package_maps[1], "all package bytes differ"
    assert demo_maps[0] == demo_maps[1], "all core bytes differ"
    assert ux_maps[0] == ux_maps[1], "all explicit UX bytes differ"
    references = []
    for name in ("one", "two"):
        target = work / ("brand-" + name)
        brand.build(root, target)
        assert brand.check(root, target) == [], "generated reference validation failed"
        references.append(tree(target))
    assert references[0] == references[1] == tree(root / "docs/brandkit"), "actual reference bytes differ"
    archive = work / "dist-one/frontier-envisioning-plugin-1.13.0.zip"
    extracted = work / "extracted"
    with zipfile.ZipFile(archive) as zf:
        assert zf.testzip() is None
        for member in zf.infolist():
            if not member.is_dir():
                assert zf.read(member) == (root / "plugin" / member.filename).read_bytes(), \
                    "actual archive member differs from source"
        zf.extractall(extracted)
    assert {p.name for p in (extracted / "skills").iterdir() if p.is_dir()} == names
    assert not (extracted / "skills/frontier-finops").exists()
    assert not (extracted / "docs").exists()
    spec = json.loads((extracted / "install/plugin-install.json").read_bytes())
    assert len(spec["skills"]) == 10
    assert sum(row["maturity"] == "ga" for row in spec["skills"]) == 8
    for row in spec["skills"]:
        actual = tree(extracted / row["folder"])
        assert len(actual) - int("SKILL.md" in actual) <= 20
        original = tree(root / "plugin" / row["folder"])
        assert actual == original, "actual installed skill source bytes differ"
    def check(label, good, detail=""):
        if not good:
            raise AssertionError(label + ": " + detail)
        print("PASS " + label)
    isolated = work / "isolated"
    isolated.mkdir()
    selftest.workspace_checks(extracted, isolated, check)
    selftest.user_experience_checks(extracted, isolated, check)
    env = {key: value for key, value in os.environ.items()
           if key not in {"PYTHONPATH", "PYTHONHOME"}}
    result = subprocess.run([
        sys.executable, "-E", "-s", "-S", "-B", str(extracted / "install/prepare_install.py"),
        "--root", str(extracted), "--installed", str(work / "not-installed"),
    ], cwd=isolated, env=env, capture_output=True, text=True, encoding="utf-8", timeout=120)
    assert result.returncode == 0, result.stderr
    result_data = json.loads(result.stdout)
    assert result_data["installation"] == "not-verified"
    assert result_data["copy_calls"] == []
    print("complete repeat/extraction/stdlib proof passed; not Cowork acceptance")
'@
$repeat | python -B -
if ($LASTEXITCODE -ne 0) { throw "Repeat/extraction proof failed; stop" }
```

This is trusted repository execution after approval, not Downloads code.
If different days affect generated meta.generated, pin the explicit invocation
day using existing build contract or repeat within one day; **do not normalise/
exclude bytes in this proof**. No old cached package or golden ZIP substitute.
- [ ] Run `python tools/dev.py bundle` against the final current core/package
  after any source/prose changes; complete bundle/ZIP notice and checksums must
  match the reviewed 1.13.0 source, not an intermediate candidate.
- [ ] Run `python tools/dev.py scan`, `python tools/skill_brandkit.py --check`,
  full self-test and focused source/distribution/image/privacy tests. Review
  actual source/bundle/docs/reference/licence inventories; compare protected/
  old source/fixture/asset maps to Task 0. Confirm nine Workspace files/eight
  extras and complete original source/record byte maps, no private imports.

## Task 18 — Parent: final native L1, sequential L2, actual captures and CI

- [ ] Freeze product integration and record actual head. Use Task 0 UTF-8 pinned
  Python 3.11/Node/cache; CI=true requires fresh exact-version release evidence.
  Task 12 has already added capture code/names before this freeze, not after
  passing L1/L2. All final screenshots come from this full-PNG final-source run.
  Run `python tools/dev.py docs --strict`, then
  **`python tools/dev.py check`**. Expected exit 0 and **ALL GATES PASSED**,
  not inferred from predecessor or focused tests. Record actual tests/subtests/
  skips/DOM/self-test counts, each skip reason and exact source.
- [ ] Only after L1 completes, choose a free port and run full native L2:

```powershell
$env:SITE_PORT = "4179"
if (Get-NetTCPConnection -LocalPort 4179 -State Listen -ErrorAction SilentlyContinue) {
    throw "Selected port occupied; choose another checked free port"
}
$env:CI = "true"
python tools/dev.py site e2e
if ($LASTEXITCODE -ne 0) { throw "Full native L2 failed" }
```

Expected fresh isolated `site-e2e`, no existing server reuse, all current
browser tests pass; record actual totals/retries/flakes/skip reasons. Never
kill somebody else's server, parallelise with L1 or omit old widget tests.
- [ ] Select actual five current surface files plus Task 12's three state
  captures. Desktop control plane remains 1440×900; dedicated iPhone
  `ux-ios-native-iphone-light-390.png` is 390×844 and iPad
  `ux-ios-native-ipad-light-1024.png` is 1024×768 (full-page heights may extend).
  Compact/actions/role light captures use the exact Task 12 names. Role-change
  image shows the sales role's actually selected native-style surface, not an
  invented React selection. Portrait/320/text-size evidence is attached to PR.
- [ ] Copy matching **actual** light test PNGs byte-identically to the current
  five and three new documentation image paths in file map. Check file hashes
  before/after copy; no crop/retouch/private screenshot/logo. Core ten-capture
  manifest stays its own generator output. Update docs/image catalogue and
  capture provenance with actual date/head/template SHA/fixture/browser/
  Playwright/theme/viewport, distinguishing HTML phone/tablet from real devices.
  Copilot/Teams behaviour and dated host facts remain unchanged; any recapture
  date is recorded truthfully, never a fake new host validation.
- [ ] Manual gaps remain explicit: actual host/Cowork installation/save/sharing/
  tenant acceptance, browser zoom/assistive-tech/high-contrast/device keyboard/
  physical touch checks and native-app certification. If owner has new actual
  evidence, cite it; no metrics/clearance/acceptance invented.
- [ ] Validate current prose/capture links after evidence updates. If product/
  tests/assets changed after freeze, rerun whole L1 then sequential L2 against
  that final source; previous new-feature results no longer prove that head.
  The plan's final strict-docs/L1 commands below are those actual final checks,
  with Task 18 sequential L2 immediately after their successful completion.

## Task 19 — Parent: review, feature-only hand-off and stop

- [ ] Collect actual focused RED→GREEN, final source/diff/neutrality/licence/
  package/raster/byte/extraction/native/CI evidence in SPRINT-017/B.9/PR.
  No additive/predecessor test totals. Record current head, actual automatic
  L1/L2/IaC and CodeQL run IDs/status; do not report pending CI as success.
- [ ] Current local link repair and catalogue updates may be prose-only;
  retain every old dated record/hash and distinguish new qualified paragraphs.
  Present bounded acceptance and manual gaps for maintainer head-qualified
  sign-off, not formal self-approval/independent review.
- [ ] After actual plan approval/readiness and completed implementation only,
  commit exact approved files (never `git add .`) with Conventional message,
  body **`Refs #110, #111, #112`** and trailer
  **`Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>`**.
  Normal feature push/draft PR/candidate package only if authorised for that
  later execution. This planning author stages/commits/pushes nothing.
- [ ] Human owns PR109 predecessor merge and all main merge/push, tag, release,
  deploy, settings/protected controls/labels. Proposed policy/ADR acceptance
  and protected routing reconciliation are separate human work regardless of
  earlier main-push request. #8 remains CLOSED and is not a delegation
  prerequisite; closure alone does not prove migration. Preserve unrelated work.
- [ ] Require fresh final approval/checks for publication; no invented milestone,
  cutover, host setup, source clearance or release evidence. Stop after hand-off.

## Planning self-review and final validation

This plan/spec set preserves the approved bounded scope, exact finite inventory,
old nine mappings/Preview history, lifecycle guard, unknown-key/unknown-listing
contracts, complete typed APIs/neutral examples, genuine failing-test ordering,
fixture-only measured pin, generator ownership and human publication gates.
No unresolved material product decision is introduced. Execution prerequisites
remain exact-plan approval/readiness, actual measurement and final verification.
This author's strict docs/tests/gates/commit remain **NOT RUN**; parent must
validate all nine Markdown files and present the exact plan/digest for approval.

Parent review reported the prior strict-docs run FAILED on SPRINT-017's header.
This revision fixes the exact eight headings, uses active Superpowers without
path guesses, restores private engine/internal-twin separation, supplies complete
Python/JS/CSS working units and removes inherited pure-test duplication.
The actual DOM helpers were reread: `#bp-data` is present, role changes reset
surface selection, and the new focus helper explicitly implements its fallback.
No corrected validation result, exact-plan approval or readiness is claimed.

Parent inline review additionally keeps the machine-specific interpreter
bootstrap outside these published records, rejects recursive malformed input
explicitly, checks known area conflicts even when completeness is unknown,
compares area/engine aliases portably, measures actual doubled control fonts,
and compares two independently generated reference trees plus every ZIP member
to real source bytes. These are planned checks/code, not executed feature tests.

The parent's subsequent documentation checks are recorded in
[SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md#parent-planning-validation):
strict docs zero errors, 30 existing contract tests passed, 17 Python/seven
JavaScript code blocks syntax-checked without execution, neutrality scan
790 source/16,113 built files with zero findings. The NOT RUN statements above
describe the documentation author's earlier checkpoint, not these parent checks.
They do not establish new-feature tests, human approval or readiness.

Final parent validation entry points (L2 follows L1 sequentially as Task 18):

```text
python tools/dev.py docs --strict
python tools/dev.py check
```
