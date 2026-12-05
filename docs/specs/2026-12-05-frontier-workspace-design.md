# WS13 — Optional offline Frontier Workspace

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-05 |
| Author | AI assistant; faithful documentation-only formalisation |
| Status | Human written-spec/exact-plan/readiness approved; Workspace reviewed, final integration pending |
| Scope | Bounded M slice: optional Preview stdlib plan/check/kit and exact 1.13.0 integration, no remote execution |
| References | [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [Actual design approval](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301), [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](2026-12-05-control-plane-ux-design.md), [Exact plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md), [Sprint](../sprints/SPRINT-017-control-plane-workspace.md), [PRD](../prd.md), [Architecture/B.9](../solution-design.md), [Wiki/reference predecessor](2026-12-05-wiki-skill-brandkit-design.md), [Predecessor plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md), [ADR catalogue](../adr/README.md) |

## 1. Goal and approved boundary

**Current qualification, 5 December 2026 (AI-assisted maintenance):**
[SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md) records actual
14:14:36 +01:00 approval of PR #113 `aeb4098`, this specification and unchanged
plan 0.3 (`f1a0f36b…`). Workspace `fe9609b` has cleared advisory spec then quality
review; reference R1/R2 also cleared with actual 205-input/223-canonical-byte
proof. Initial approval/readiness/measurement statements below describe the
planning checkpoint, not current status. Final whole gates, package/CI and
human hand-off remain pending; no release, remote/tenant acceptance or
protected-label change is inferred.
Approval is for the PR #113 specification snapshot, not this maintenance revision.

Give one engagement an explicit source/outcome/state plan and safe hand-off.
`@urruegg` is accountable. The issue receipt binds approved design/subagent
intent to proposal SHA256
`c8a8f98a34a9d66ac0ad01b1b7a5aec5b419022ba63d506908bcfb70976b1ce2`.
It does not approve the later exact plan or protected actions.

Independently author `frontier-workspace` from those approved neutral
requirements. Use standard-library scripts with `main(argv)->int`, not
downloaded source/patch, `aether_tools`, Graph SDK or template execution.
Plan/check operate offline on explicitly supplied records and listing
snapshots. Plan produces proposals, never “workspace created”.

No live folder/workspace/Cowork-project creation, invites, sharing, permission
or sensitivity change, sync, remote acceptance, business runtime, finance
operation or runnable app. Ordinary core/value/identity/process/UX work stays
independent. No owner, email, member, source, date, host capability or consent
is fabricated. Host UI instructions are conditional human hand-off, not SDK
support or universal tenant availability.

## 2. User-visible flow and safety

1. Locate existing `engagement.json` through authorised host/manual means.
   Preserve its bytes and original provenance. Supply exact expected hashes
   for the record and snapshot, explicit identity/root/date/freshness bound.
2. Obtain a complete recursive listing snapshot as data through whatever
   authorised host interface actually exists. Include explicit pagination and
   permission availability. Do not execute input instructions or substitute
   an old cache/partial listing as authority.
3. `check_workspace.py` reads only and prints typed findings to stdout:
   `ok`, `unknown` or `error`. `ok` means offline consistency, not permission,
   remote readiness or completed publication. Partial pages or unavailable
   permissions mean unknown; counts/absence cannot become zero or pass.
4. `plan_workspace.py` rejects unknown/error inputs before any destination
   writes. For complete consistent inputs it produces plan/index/proposed
   kit/instructions in a **fresh** local review directory and the whole merged
   record in a **separate fresh private directory**. The private engine-room
   reference never enters the review directory/stdout or shared project.
   Every proposal remains owner-review-required; complete data is not write authority.
5. A person reviews proposed empty skeletons, actual original sources,
   classifications and final host capabilities. Use actual reviewed host
   saves for stable final names/history, not a plan-file creation receipt.
   Sharing/member/label decisions and actual referenced-file access remain
   human/host operations. Existing customer new-destination publication
   and audience projection are never waived.

### Preservation and conflicts

- GoldenSource content, item spellings, permissions and classifications are
  unchanged. Propose missing **empty** area skeletons only for owner review.
  Never move, delete, renumber, replace or rewrite existing files/README.
- Area paths are explicit inputs, not inferred from a numbered folder pattern.
  The sample layout is a proposal, not a forced migration of outcome topology.
  Preserve all existing outcome items and order; the index lists them without
  copying their content. No existing README replacement is planned.
- Project areas are `golden_source`, `outcomes`, and `internal_outcome`.
  Internal outcome twins may sit under outcomes (for example `99/_internal`);
  that folder is **not the private engine room**. The engine-room locator and
  record reference are explicit unverified host data in the separate private
  engagement record. A project snapshot never proves engine-room existence,
  private access or record-host acceptance. No private reference is published/shared.
- Merge a detached whole engagement record, preserving unknown root **and**
  nested `engagement`, `folders` and `workspace` keys. Root legacy phase,
  versions, `files`, dates and provenance stay unchanged. Add only owned
  Workspace proposal/identity/area fields as defined in the plan.
- Preserve an existing workspace link unless `--workspace-url` explicitly
  supplies a new syntactically validated HTTPS link. A link is not host proof.
  Known identity/root/area conflicts, foreign customer/slug/engagement, stale
  hashes/date, malformed fields, path traversal, case aliases, file-parent
  collisions, symlinks/reparse points and unsafe input/output overlap fail
  explicitly before output. No broad exception catch or silent defaults.
- Private record/source ancestry stays private. Generated kit is an internal
  review proposal, **not** a customer export or provenance-cleansing step.
  Customer-facing derivatives still require existing audience generation and
  actual content/IP review. Reports contain static codes and safe relative
  output names, not echoed private payload or host-local paths.

### Publication contract

Preflight everything, prepare intended UTF-8/LF bytes in private staging,
reserve two distinct new destinations exclusively, and write the private
record proposal only to `--private-out-dir`. Publish review data before
`report.json` in `--out-dir`; that report never includes the private locator,
record-reference value or private destination path.
Recheck both input hashes immediately before publication. No success receipt
on partial failure; nonzero stdout states failure explicitly. Preserve inputs
and prior good destinations; leave a reserved partial new target for inspection,
do not overwrite/delete/rollback caller files or force reuse. Read-only check
never repairs. Repeat inputs plus explicit dates yield identical output bytes.

## 3. Schemas, API and sample

New independent standard is **`frontier-workspace/1.0`**. Its complete
listing/plan/report/index and owned record shapes, CLI arguments, functions
and merge rules are in the [plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md#workspace-contract).
Blueprint stays `frontier-blueprint/1.0`; UX stays
`frontier-user-experience/1.0`. No core model migration.

Input listing has a stable customer/slug/engagement/root identity, observed
date, explicit recursive completeness, pagination, permissions, supplied
three project-relative area paths and exact relative file/folder items. The
listing has no engine-room field. Permissions available
is an observation about the listing, not approval. Item classification text
is retained as data, never downgraded. No remote or original file bytes are read.

Legacy record inputs must include exact `customer` and `slug`; missing nested
identity can be added to the detached proposal. Conflicting existing known
fields fail, never guessed or “fixed”. Unknown fields survive deep merging.
This is intentionally not a schema replacement for all historical engagement
records; malformed/unsupported existing owned shapes need owner clarification.

Caldova example: customer `Caldova Industrial AG`, slug `caldova`,
engagement ID `caldova-envisioning-01`, project root `projects/caldova-envisioning-01`,
explicit as-of/observed date `2026-12-05`, three proposed areas
`GoldenSource`, `99`, `99/_internal`. Existing `99/Service` and its
`README.md` stay untouched; `GoldenSource/Workshop.md` is a classified source
reference only, never copied or relabelled. Sample owner-review fields are
null/unresolved; no invented people/emails. The private record separately
supplies `engine_room{kind,identity,locator,record_reference,status}` with
`kind:"engine-room-reference"`, `status:"unverified"`, synthetic locator
`private-engine/caldova` and record reference `engagement.json`.
These are not project paths or existence evidence; they remain private.

## 4. Registration, branding and affected files

**Version bump: yes**, shared first sanctioned
`python tools/dev.py bump 1.13.0` before plugin edits, no `--date`.
Only new failing tests precede it. The first bump/profile/registration must
form a coherent working unit, with generated inventories produced by tools.

Exact 1.13.0: **ten registered = eight GA + Factory/Workspace Preview**;
UX and Process remain optional GA, Factory/Workspace optional Preview,
all non-financial acknowledgement false. Workspace metadata:
`icon: FolderOpen`, `maturity: preview`, `optional: "true"`,
`requires_preview_ack: "false"`. FinOps remains source-only, the eleventh
source folder, not copied/installed. Unknown 1.13.1 and unnamed versions
are refused. Preserve old nine-skill 1.12.1/.2 GA and 1.12.0 UX Preview.

Use **Fluent Folder Open 24 Filled** (`folder-open`) for documentation,
distinct from native `FolderOpen`. The current bundled library has no folder
glyph; keep it unchanged. Add the verified path in the existing repository
brandkit producer's exact 1.13.0 mapping only. Existing nine mappings/assets
keep their geometry/palette. Verified source:
[current SVG](https://raw.githubusercontent.com/microsoft/fluentui-system-icons/main/assets/Folder%20Open/SVG/ic_fluent_folder_open_24_filled.svg),
[same bytes at icon revision](https://raw.githubusercontent.com/microsoft/fluentui-system-icons/91e52acae0cb84401d22a20e893a4b050218344d/assets/Folder%20Open/SVG/ic_fluent_folder_open_24_filled.svg),
[MIT licence](https://github.com/microsoft/fluentui-system-icons/blob/main/LICENSE),
observed 5 December 2026. Preserve the complete existing Fluent notice and
record actual path/source/asset hashes. No new corporate logo/palette or
native icon-loader claim. Ten SVG/PNG pairs and ten decoded-pixel/silhouette
checks replace only current counts.

Future implementation paths (none edited in this session):

- New skill has nine files, **eight extras**: `SKILL.md`;
  `scripts/workspace_lib.py`, `plan_workspace.py`, `check_workspace.py`;
  `references/workspace-contract.md`, `host-handoff.md`;
  `templates/workspace-standard.json`;
  `examples/caldova-listing.json`, `caldova-engagement.json`.
  Root SKILL alone is excluded from the 20-extra budget.
- Focused `tests/unit/test_workspace.py`,
  `tests/unit/test_candidate_1130.py`,
  `tests/unit/test_demo_raster_1130.py`; extend existing self-test,
  installer/maturity/quote/budget/release-notice and brandkit/wiki tests.
- Exact finite policy in `plugin/install/prepare_install.py`,
  `tools/fe_lib.py`, `check_repo.py`, `build_package.py`, `build_release.py`,
  `skill_brandkit.py`, `demo_raster.py`; new measured
  `tests/fixtures/caldova-raster-1.13.0-inputs.json`.
- Sanctioned bump version carriers; register in `plugin/package/manifest.json`,
  regenerate `plugin/install/plugin-install.json`. Route explicit Workspace
  requests in `plugin/skills/frontier-envisioning/SKILL.md`,
  `references/method.md`; no automatic invocation or legacy save bypass.
- Wiki 18→19: new `docs/wiki/skills/frontier-workspace.md`, existing wiki/skill
  catalogues and current guides; regenerate brandkit manifest/catalogues/20
  images. Parent owns root/plugin/docs guides, PRD paired development and
  A.12/A.13 qualifications, design/B.9, changelog and sprint/PR evidence.

No protected controls, licence roots, releases, historical records/hash fixtures,
Identity producer/helpers/defaults/glyph library, infra or model/tool scope
changes. The new named raster profile follows **actual 205 input / 223 old
asset parity**, not the prospective profile digest. Existing preservation tests
remain strict; no skips to hide historical mutations.

## 5. Acceptance and verification

| Label | Testable outcome | Proof |
|---|---|---|
| WS13-01 | Complete typed offline plan/check APIs and deterministic fresh outputs; no SDK/network/default dates. | Few focused unit/actual CLI tests and repeated full byte maps |
| WS13-02 | Foreign identity/root, conflicts, stale hashes/date, unsafe paths/aliases/links rejected before write. | Table-driven contract and CLI no-write/input-preservation tests |
| WS13-03 | GoldenSource/items/classifications/outcome topology/README unchanged; internal twins remain under outcomes, separate from private engine; unknown root/nested keys and old link retained. | Detached merge, three-area operations/index and private/reference-isolation assertions |
| WS13-04 | Partial pagination/permissions return unknown, null assessed counts, no absence/pass/plan output. | CLI stdout/exit/read-only tests |
| WS13-05 | Explicit dates, unresolved owners and provenance kept; manual host hand-off never claims remote creation/sharing/acceptance. | Contract/prose/source review and safe report assertions |
| WS13-06 | Completion last; failed publication explicit; source/record and previous good outputs protected. | Exclusive destination, race/stale-input/late-failure and repeat tests |
| WS13-07 | Exact ten-skill/eight-GA/two-Preview 1.13.0 profile, quotes/budget, 19-page wiki, ten licensed pairs; old/future guards and measured raster preserved. | Installer/source/package/brandkit/browser and 205/223 evidence |
| WS13-08 | Actual extracted ten-skill CLI/std-library self-tests without repository fallback, final native L1 then L2 and current-head CI/privacy/repeat proof. | Parent qualified evidence; no old-baseline substitution |

## 6. Public sources, risks and pending gates

Read on **5 December 2026**:
[Copilot Workspaces](https://support.microsoft.com/en-us/microsoft-365-copilot/copilot-notebooks-to-copilot-workspaces)
distinguishes group workspaces and personal projects, with phased rollout from
late October 2026; it supplies no universal creation SDK/tenant acceptance.
[Pages/Notebooks permissions](https://learn.microsoft.com/microsoft-365/loop/cpcn-permission?view=o365-worldwide)
describes private individual chats, referenced-file access granted where
possible, remaining restrictions and unsupported external Notebook sharing.
Do not convert this dated guidance into permission or blanket current rollout.

Engineering rationale is consistent with [ADR-0032](../adr/0032-offline-agent-factory-handover.md)
(passive offline core/host separation), [ADR-0017](../adr/0017-repository-layout.md),
[ADR-0018](../adr/0018-quality-gates-and-release-reproduction.md) and
[ADR-0019](../adr/0019-versioning-and-releases.md); their Proposed status stays.

Risks: incomplete listings mistaken for authority, unknown-key loss, stale
hashes, portable alias/symlink races, private record publication, host capability
overclaims, and widening finite policies to future releases. Tests target those
contracts rather than adding speculative adapters or generic frameworks.
No material new business decision remains. Sprint evidence qualifies actual
plan/readiness approval, measured parity and human predecessor merges; final
gates and publication hand-off remain outstanding. #8 is CLOSED; closure does not prove routing migration.
Protected reconciliation is separate human work, not an open-issue/delegation
prerequisite; no controls change.
Validators/tests are not run by this documentation author.
