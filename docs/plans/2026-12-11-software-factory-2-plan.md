# Software Factory 2.0.0 Implementation Plan

| Field | Value |
|---|---|
| Version | 0.4 |
| Date | 2026-12-11 |
| Author | AI assistant; AI-assisted, read-only repository research and implementation planning |
| Status | Draft C0 amendment 0.4, unapproved; historical exact plan 0.3 approved; G0/G1 open; no implementation |
| Scope | Frontier Envisioning **2.0.0**, not 1.14.0: all selected P1–P11, including package-first contracts, explicit migration, independent capability reporting, offline board and required delivery/validation of user-optional bootstrap |
| References | [Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), [publication/design receipt](https://github.com/urruegg/frontier-envisioning/issues/119#issuecomment-7617648191), [published design commit](https://github.com/urruegg/frontier-envisioning/commit/28a4e65515dd4d945e03984b2f73431b3f6d01a8), [idea](../ideas/2026-12-11-software-factory-2.md), [design](../specs/2026-12-11-software-factory-2-design.md), [Current SPRINT-018 0.6](../sprints/SPRINT-018-software-factory-2.md), [plans](README.md), [ideas catalogue](../ideas/README.md), [specifications](../specs/README.md), [sprints catalogue](../sprints/README.md), [AGENTS](../../AGENTS.md), [PRD A.12](../prd.md#a12-release-plan), [PRD A.13](../prd.md#a13-open-decisions), [architecture and B.9](../solution-design.md#b9-quality-and-testing), [ADR catalogue](../adr/README.md) |

> **For agentic workers:** Historical plan 0.3 is human-approved. Current C0
> amendment 0.4 is unapproved. G0 and G1 remain open and Task1 is stopped until
> a person explicitly approves the exact spec/plan pair of full-file SHA256
> values. Use the selected later execution mode only after that receipt.

## Goal

Hand over reviewed requirements as one immutable Requirements Package (RP) per
Domain and declared hand-over scope. Keep proposed engineering boundaries,
business review, actual delivery and reported engineering state distinct.
Rename the optional Preview skill to `frontier-software-factory`. Preserve
source IDs, privacy, deterministic bytes and existing safety refusals.

## Architecture

Canonical RP JSON produces a checked Markdown projection and inventoried
attachments. A separate canonical Capability Baseline reports engineering
evidence for exact RP revisions, Subsystems and environments. A detached board
projection displays two independent state axes. One versioned naming profile
owns names, environments, thirteen English SDLC phases and checker vocabulary.
Identity configuration is its generated consumer, not another authority.

The default producer works offline without a receiving template. Explicit
migration writes new draft files without inherited sign-off/status. A separately
requested bootstrap may embed the same packages only after actual compatible
receiving-template acquisition and an immutable pin. No cloud service, tracker,
application generator, live synchronisation or automatic learning is added.

## Tech Stack

Python 3.11+ standard library in shipped scripts; existing bounded JSON/schema,
path, archive and publication mechanisms; `unittest` and existing test loaders;
vanilla self-contained HTML/CSS/JavaScript; `node:test` with happy-dom; Playwright
and axe for development/browser verification. Development dependencies do not
become plugin dependencies. Workspace stays offline; UX remains demo HTML;
FinOps stays source-only with unchanged financial authority/refusals.

## 1. Authority, evidence and stop conditions

The person requested on 11 December: “okay commit and push, afterwards please
start with sub agent driven implementation”. As recorded in real epic #119,
this approves publication of the presented sanitised design and selects an
execution mode. It cannot approve this subsequently written exact plan.
The parent owns publication, idea/spec/sprint reconciliation and remote work.
This planning worker edits only this document and its catalogue; no commands,
production changes, commits, issues, pushes or additional workers are performed.

At the planning checkpoint, the issue was read directly as an open planning
epic, explicitly **not Ready**, with `enhancement`, `area:engineering` and
`priority:P1`; no ready/approval label was observed. That historical observation
does not establish later state or a protected label. `@urruegg` is
accountable, not an invented issue assignee or engagement reviewer.

The parent published design revision 0.3 at
`28a4e65515dd4d945e03984b2f73431b3f6d01a8` on
`docs/119-software-factory-2` and verified its origin publication. Revision 0.3
records actual approval/tracking without changing requirements. Earlier
local-only/no-issue checkpoints remain history, not current restrictions on
the approved generic planning publication. No source material is cleared.
The eight real M child issues linked below were also read at that checkpoint:
all were drafts and explicitly not Ready; that observation did not prove or
disprove the later exact-plan authorisation recorded here.

Plan revision 0.2 was committed/pushed as `ca112e1` with a pending-approval
fingerprint. Revision 0.3 is a scope-faithful correction: the person already
selected **all P1–P11 for 2.0.0**. Bootstrap is optional for plugin users to
invoke, not optional to implement and validate for the full requested release.
The subsequent human merge of planning PR #128 from `a7fa56e` and the explicit
message “okay pr approved and you can proceed” approve historical exact plan
0.3. Revision 0.4 is a later C0 amendment and is not approved by that evidence.
It adds no product code.
No protected label, GitHub formal review, receiver availability, release or
deployment is implied, and authors cannot self-approve.

### Gates

These entries are plan0.3 execution gates with the C0 0.4 amendment. Current
readiness, evidence chronology and exact-head validation are governed by
[Current SPRINT-018 0.6](../sprints/SPRINT-018-software-factory-2.md);
draft-time observations below are not current status claims.

| Gate | Required evidence and action | Blocks |
|---|---|---|
| G0 — linked readiness | OPEN. Historical plan 0.3 is approved, but the current C0 revision/normalised Task0 changed the governing contract. Await issue evidence plus explicit human approval of both exact full-file SHA256 values; protected label state remains separate. | Every implementation worker |
| G1 — exact contracts | OPEN. C0 revision 0.4 proposes exact choices. The parent must compute the full-file SHA256 values for the spec then plan, and a person must explicitly approve both exact files before code. | All product/schema work |
| G2 — baseline/tooling | Parent has restored an isolated Python 3.11 environment with requirements and run `npm ci`; initial template/lint/docs/neutrality pass. Full check continues with no failures reported so far, but **no completed pass yet**. Record its result and exact interpreter/tool versions; no production workaround for earlier `tools` shadowing. An unresolved baseline is not a feature RED or a full-pass claim. | Credible test evidence and final acceptance |
| G3 — each slice | Real issue/sprint evidence for the approved bounded slice; actual focused RED/GREEN; specification review followed by quality review; parent integration against the approved contract. | Dependent slices |
| G4 — required bootstrap/receiver acceptance | G4a: after T1, human template rename/settings/release, actual newly acquired compatible pin and exact contract/schema/validator review. G4b: actual T2 receiver execution before bootstrap acceptance. Renaming is not compatibility. | SF2-T and full requested 2.0 completion/release recommendation; not template-independent coding after its own gates |
| G5 — integrated acceptance | All eight required work packages and P1–P11, including delivered SF2-T and G4b evidence; installed ZIP isolation, byte repeats, focused Python/DOM, strict docs, full L1, site/browser L2 and head-qualified maintainer sign-off. Actual delivery/host/release evidence remains separately qualified. | Full-request completion/release recommendation; partial-lane checks do not satisfy this gate |

No commands were run by this planning worker. The earlier parent-reported full
gate failed during pytest collection because a global Python site introduced
an unrelated `tools` package; Ruff/ESLint were unavailable then. The later
isolated-environment recovery above supersedes the missing-dependency state,
not the absence of a full passing result. No shared environment was modified.
Do not “fix” environmental failures through production imports, disabled tests
or a version bump. The approved future major bump is for the product change.

Issue #8 is closed; this plan does not reopen it or make an unconditional
#8 reopening a prerequisite. Check harness-specific routing drift rather than
inferring universal migration from closure. The current host's protected
instructions still mention legacy routing; that wording remains pending human
reconciliation against the #8 hand-over history. Never edit those instructions,
hooks, vendored skills, model/tool scopes, releases, old hashes or controls.

## 2. Delivery shape and ownership

Keep the selected package-first approach. A repository-first-only rewrite would
couple requirements to an unavailable receiver; a display-only rename would
leave state/identity ambiguity intact. A small contract-first extension reuses
hardening while making incompatible semantics explicit. No generic validation,
workflow, policy or plugin-loader framework is justified by this work.

Every child work package is scoped at M; numbered steps are roughly two to five
minutes each. Split a slice further if review shows it exceeds M. These are
repository implementation tasks, not Tasks generated inside a handed-over RP.
The identifiers below subdivide the real child issues, not invented issues.

### Dependency DAG

```text
G0 + C0/G1 + G2 -> C1 -> C2 -> C3
C3 -> N1 -> N2 -> N3
C3 + N3 -> A1 -> A2
N2 + A2 -> P1 -> P2 -> P3
C3 + A2 -> B1
B1 + N3 + P2 -> B2 -> R1 -> R2
P3 + R2 -> D1 -> D2a -> D2b -> D3
P2 -> T1 -> human G4a -> T2 -> G4b -> D3
```

Both lanes join at D3 for full-request acceptance. Missing SF2-T human receiver
evidence does not block template-independent coding after its own approval/
readiness gates. D1–D2b work and D3 partial integration checks may progress and
record a delivered template-independent lane while SF2-T remains blocked.
That is **partial delivery**, not completion of this plan, all P1–P11 or the
requested 2.0 release. SF2-T implementation and actual validation are already
required; G4b must pass before D3 can finish or recommend the full release.
Only a real later human scope amendment, recorded in governing records and
reflected in the exact plan/approval, can change that release scope.

| Work package / tasks | Owner route where supported | Exclusive files / integration rule |
|---|---|---|
| [SF2-C #121](https://github.com/urruegg/frontier-envisioning/issues/121): C0–C3 | Parent contracts; frontier-builder after gates | Schema/contract files, renamed skill tree, installer registry, version carriers and current-path test ports |
| [SF2-N #124](https://github.com/urruegg/frontier-envisioning/issues/124): N1–N3 | frontier-builder; docs-agent for glossary | Naming profile/consumer/checker, identity and current canon sources; N3 alone edits canon/defaults |
| [SF2-A #120](https://github.com/urruegg/frontier-envisioning/issues/120): A1–A2 | frontier-builder | Requirements semantics, coverage and readiness; owns `requirements_model.py` serially after C3/N1 |
| [SF2-P #125](https://github.com/urruegg/frontier-envisioning/issues/125): P1–P3 | frontier-builder | Producer/projection/publication/migration; shared `factory_projection.py` serially with T2 |
| [SF2-B #122](https://github.com/urruegg/frontier-envisioning/issues/122): B1–B2 | frontier-builder | Baseline and board data model; B2 alone edits Blueprint builders, schema and both shared PRD copies |
| [SF2-R #123](https://github.com/urruegg/frontier-envisioning/issues/123): R1–R2 | frontier-renderer | `src/renderer/*`, focused DOM/browser cases; parent alone runs shared generation |
| [SF2-T #127](https://github.com/urruegg/frontier-envisioning/issues/127): T1–T2, required delivery; invocation optional | Parent plus frontier-builder | New receiving profile and bootstrap adapter, actual receiver acceptance required for full 2.0 completion; no receiver-repository edits delegated by this plan |
| [SF2-D #126](https://github.com/urruegg/frontier-envisioning/issues/126): D1–D3 | docs-agent prose; builder/checkers; parent integration | Current docs, demo/package/raster integration and final evidence; serial shared-tool ownership |

Use the requested subagent-driven mode only when the harness supports it;
otherwise ask for a supported hand-off, not sibling-agent/tool invention.
No workers concurrently edit `template.js`, installer/metadata registries,
builders, canon/defaults, schemas or shared PRD copies. Independent test research
may run in parallel after the relevant contracts freeze; integration is serial.
Each worker returns exact changed paths, RED and GREEN commands/results,
unresolved gaps and review findings. Parent checks scope and contract parity,
then integrates; advisory reviewers are not human approvers.

## 3. File and test notation

All commands below are **future execution instructions**, run from the approved
review/worktree root, never the older dirty checkout. Use the parent's isolated
environment: activate it or invoke its selected interpreter explicitly, verify
`python -B -c "import sys; print(sys.executable); print(sys.version)"`, and use
that same interpreter for every Python command. Keep user-specific environment
paths out of published receipts. Do not install into global/shared Python or
set repository imports to hide shadowing. PowerShell accepts forward-slash
Python paths shown here. No shell output redirection is needed.
Proposed new files/APIs/selectors are explicitly marked below, not claims about
existing code. C0 must freeze their exact wire representation before tests/code.

- `F` means the proposed `plugin/skills/frontier-software-factory` directory.
  Expand `F/...` to that exact path; it is not a new import alias.
- `BP` means `plugin/skills/frontier-blueprint`.
- Existing Factory helpers move from `frontier-agent-factory` with basenames
  retained: `factory_common.py`, `factory_archive.py`, `factory_contract.py`,
  `factory_projection.py`, `export_factory.py`, `zip_stream.py`.
- Existing shared PRD copies are `BP/scripts/prd_model.py` and
  `plugin/skills/frontier-solution-design/scripts/prd_model.py`; preserve byte
  parity. Never regenerate reviewed authored PRDs to fit a new package.
- New focused suites use `tests/unit/test_sf2_*.py`,
  `tests/dom/software-factory.test.mjs` and
  `tests/e2e/software-factory.spec.mjs`. Each named file below is proposed.
- `tests/sf2_fixture.py` is one small synthetic fixture module, not a generic
  harness. Reuse `tests.factory_fixture`, existing `_util.load`,
  `isolated_env` and actual archive/install helpers where their semantics fit.
  Do not import a test class and accidentally execute inherited suites twice.

Every code slice: add its specified behavioural assertion, run it to RED for
the expected reason, implement minimally, rerun GREEN, refactor without changing
behaviour, run named regressions, then parent reviews. Missing tools, import
shadowing and failing old fixtures are **not** acceptable feature RED evidence.

## 4. Numbered test-first work

Task0 remains open below pending C0 review. Later tasks remain unchecked until
actual approved execution and their evidence is recorded.

### Task 0 — SF2-C0: exact contract review, before code (S, parent/human)

**Files, prose only:** the proposed contract appendix in
`docs/specs/2026-12-11-software-factory-2-design.md`, its metadata/catalogue;
this plan; and SPRINT-018. Preserve the published 0.3 approval checkpoint. No
schema, fixture or production-code implementation belongs to this task.

- [x] Record the bounded choices below as C0 proposals. Human evidence approves
  plan 0.3, but not this later appendix.

| Contract area proposed for G1 | Proposed bounded representation |
|---|---|
| RP revision/scope identity | `schema`, `rp_id`, positive integer `revision`, qualified `supersedes`, scalar `domain`, explicit `handover_scope`, exact `naming_profile` ID/revision. Domain or scope change creates a new RP identity; never reinterpret an accepted revision. No auto-allocation from Feature order. |
| Qualified references | Preserve authored `id`, `source` and `source_version`; cross-package AC links also carry `rp_id`/`rp_revision`. Duplicate authored IDs are invalid inside the selected package/source namespace. Subsystem and split links are explicit typed references. Imported FR/NFR/AC/use-case IDs are not slugified or renumbered. |
| Feature/WP/coverage wire shape | Scalar Domain per Feature, scalar Subsystem per WP; optional Initiative; `coverage` edges with `role` enum `PRIMARY`/`CONTRIBUTOR`/`REFERENCE`. Selected/excluded applicability and dependency/supersession references are explicit. PRIMARY is exactly once per in-scope AC, not exclusive contribution. |
| Review and inventory binding | Absent sign-off means draft. Present sign-off has exactly `role,date,disposition,evidence,rp_id,rp_revision,scope,material_inventory_sha256`; non-empty strings, RFC3339 date-time, `approved`/`rejected` and lower-64 hash apply. Missing/malformed/mismatch is `SF2_SIGNOFF_INVALID`; approved permits signed-off output, rejected remains rejected. Inventory entry exact order is `path,role,classification,sha256,bytes,mode`. |
| Readiness and optional HTML | Applicability is `applicable`, `not-applicable` or `to-confirm`; role, gap and evidence are required, with named blocking unknowns. Optional mockup mapping references attachment path, element ID and qualified AC. HTML is UTF-8, at most 1 MiB/20,000 elements/depth 64, with unique IDs, no resource/active elements, data-only `id` and optionally selected text extraction, and no execution. |
| Capability Baseline | Exact top-level `schema,baseline_id,supersedes,records` and record order `id,rp_id,rp_revision,subsystem_id,wp_id,environment,phase,status,evidence,source,source_version,as_of`. IDs are lowercase identity tokens; `supersedes` is lower token or `null`; revision positive; `wp_id` required token or `null`; enums fixed. Evidence is ordered `{id,type,value,source,observed_at}`, with lower-token ID, five types, finite JSON-scalar value, source string and RFC3339 time. Completed/release and conflict rules remain exact as in C0. |
| Naming and exemptions | Exact profile order `schema,profile_id,revision,profile_language,display_name_terms,phases,roles,environments,terminology`; lower-token IDs, positive revision and exact `en`. Display-name object has the nine exact keys; phase entries `{id,label}`, role entries `{id,label,kind}`, environment `{name,postfix,production}` and terminology `{preferred,avoid,applies_to}`. Kind/applicability enums, non-empty types and no-extra-field rule are in C0. |
| Blueprint and identity compatibility | Retain root `frontier-blueprint/1.0` plus an optional, strictly validated `software_factory` block at `frontier-software-factory-view/1.0`; core absence keeps existing behaviour. Identity remains `frontier-agent-identity/1.0` through additive profile binding. Product version is 2.0.0. |
| Export/request surface | Sharing review has exact `{customer_scope,metadata_approved,artifact_approvals}`. Its approval map is one-to-one for every `package` plus attachment material path, keyed `<role>:<path>`; missing/extra/duplicate keys, rejection or malformed approval is `SF2_EXPORT_INVALID`. No boolean approval. All emitted copied/transformed artefacts require matching approved source lineage; unknown output paths fail. Portable POSIX paths are constrained exactly as in C0; local roots are omitted. Exact receipt ends `output_manifest_sha256,status`; no archive/self hash. |

The design's schema identifiers are `frontier-requirements-package/1.0`,
`frontier-capability-baseline/1.0` and `frontier-naming-profile/1.0`. Retain
them unless a separately reviewed amendment changes them; product 2.0.0 does
not make these schema versions 2.0.

Canonical C0 JSON is UTF-8/LF, two spaces, no trailing whitespace, final LF,
`ensure_ascii=false` deterministic Unicode and only JSON-required escaping.
Numbers are finite; canonical integers have no leading zeros. Known objects
retain exact schema field order and are never lexicographically reordered.
Only dynamic maps keyed by arbitrary IDs use UTF-8 key-byte ordering. Inventory
arrays sort by `path` UTF-8 bytes and reference arrays by
`namespace,source,source_version,id`; other arrays retain their stated semantic
order. The spec appendix is authoritative for the exact request, receipt,
inventory and sign-off type definitions.

- [ ] Human reviews the proposed choices against the approved
  design/P1–P11, including source lineage, original sharing restrictions and
  external-receipt ordering. Record any true contradiction rather than
  assuming none.
- [x] Write the exact proposed field table, enum/canonicalisation rules and
  small **prose** valid/invalid examples. No implied permission or copied
  synthetic sign-offs. Keep only Caldova Industrial AG examples.
- [ ] Parent computes the two full-file SHA256 values, in order, for
  `docs/specs/2026-12-11-software-factory-2-design.md` and
  `docs/plans/2026-12-11-software-factory-2-plan.md`. Human explicitly approves
  both values in the human approval comment **after computation**. No such
  comment or C0 approval exists yet. A later byte change to either reopens
  C0/G0/G1. Plan 0.3 evidence is historical only and cannot close the current
  amendment. Do not set
  a protected label or infer formal GitHub self-review.
- [x] Parent returned `python tools/dev.py docs --strict`: 0 errors. This local
  documentation result does not approve C0, verify the required file hashes or provide
  receiver availability/readiness-label evidence.

**Proposed API vocabulary for later samples, bounded by pending C0/G0/G1:** `requirements_model`
exposes `validate_package(package, *, package_set=(), profile) -> dict`
(detached validated copy), `validate_wbs(package, *, package_set=()) -> None`,
and `readiness_gaps(package) -> list`; invalid data raises the existing
`factory_common.FactoryError` with one exact category from the proposed C0 list.
`requirements_projection.markdown(package) -> str` and
`verify_projection(package, raw_markdown) -> None` own projection parity.
`capability_baseline.validate_baseline(baseline, *, package_set) -> dict` and
`project_board(package, baseline=None, *, package_set=()) -> dict` own
reported status. Naming library `validate_profile(profile) -> dict`,
`identity_settings(profile) -> dict`, and
`check_generated_text(document, profile) -> list` are specific, not a framework.
Spec 0.4 proposes the exact error-category names below. Exact return DTOs and the mapping
inside `FactoryError` are implementation details for Task3; samples below
express behaviour rather than a complete implementation or final schema.

### Task 1 — SF2-C1: first approved product edit is the 2.0 bump (S, builder)

**STOP:** Task1 is not authorised to start while C0/G0/G1 are open. Plan 0.3
approval is historical and does not release this current blocked C0 contract.

**Files:** tool-produced changes in
`plugin/.claude-plugin/plugin.json`, `plugin/package/manifest.json`, all eleven
source `SKILL.md` metadata versions, `BP/scripts/build_blueprint.py`,
`plugin/README.md` and `CHANGELOG.md`. No semantic FinOps change.
Use existing `tools/bump_version.py`, `tests/unit/test_tools_core.py`,
`tools/check_repo.py` and carrier/package checks unchanged; no new version test
or assertions that merely restate version constants/trivial accessors.

- [ ] After G0–G2, confirm the approved 2.0.0 target and recorded 1.13.0
  baseline. This is a standard version operation, not a behaviour change
  requiring an artificial RED for the old version.
- [ ] Run **`python tools/dev.py bump 2.0.0`** as the first approved plugin
  edit. Inspect every actual changed carrier and their consistency; expect only
  the standard version-carrier/changelog updates. No blanket version replacement.
- [ ] Run `python -B -m unittest tests.unit.test_tools_core -v`; expect the
  existing tool/carrier tests to pass. The bump is not a release or baseline fix.
- [ ] Parent reviews this isolated diff before C2. Package/install generation
  waits for C2's finite profile. After C2, run `python tools/check_repo.py`,
  package generation and C2's built-package registration checks; require
  consistent carriers and the correct installed profile. Retain the true
  behavioural profile/registration RED in C2, not a constant-only test here.
  No intermediate full-gate success is claimed.

### Task 2 — SF2-C2: canonical rename and finite registration (M, builder)

**Files:** rename the existing `plugin/skills/frontier-agent-factory/` tree to
`F/`; current routing in `plugin/skills/frontier-envisioning/SKILL.md`,
`plugin/skills/frontier-envisioning/references/method.md`,
`plugin/skills/frontier-solution-design/SKILL.md`, `plugin/README.md`;
`plugin/package/manifest.json`, `plugin/.claude-plugin/plugin.json` registration
where present; `plugin/install/prepare_install.py`, `tools/fe_lib.py`,
`tools/build_package.py`, `tools/check_repo.py`, `tools/build_release.py`;
`tests/factory_fixture.py`, current path constants in
`tests/unit/test_factory_contract.py`, `tests/unit/test_factory_shared_zip.py`,
`tests/unit/test_factory_package.py`, `tests/unit/test_skill_maturity.py`;
new `tests/unit/test_sf2_install.py`.

```python
def test_new_inventory_has_one_factory_identity(self):
    names = {row["name"] for row in self.installed_spec["skills"]}
    self.assertIn("frontier-software-factory", names)
    self.assertNotIn("frontier-agent-factory", names)
    self.assertNotIn("frontier-finops", names)
    self.assertEqual(len(names), 10)
```

- [ ] Add the actual built-inventory assertion and tests for eight GA/two
  Preview, optional Factory/Workspace, optional GA Process/UX and no financial
  acknowledgement gate on Factory. Add unknown-version/unexpected-omission
  refusals. Run `python -B -m unittest tests.unit.test_sf2_install -v`;
  RED: old registration/absent finite 2.0 profile.
- [ ] Move sources without altering legacy schema/profile bytes or attribution.
  Add an explicit **2.0.0-only** inventory/maturity profile in the existing
  registry; retain all earlier version mappings. Update current path imports,
  shared `zip_stream.py` parity and routing descriptions within 900 UTF-16 units.
  Keep old schema/model/archive/privacy unit fixtures as historical inputs.
  Current CLI tests requiring the retired full-repository default must later
  be ported with equivalent hardening assertions in P1/P2/D2a, not disabled.
- [ ] New skill description says explicit RP export by default, full repository
  bootstrap only on a separate explicit request. Retire current default calls
  to the old exporter; until T2, old bootstrap entry returns a static
  compatibility refusal **before reads/writes**, not old-repository fallback.
- [ ] `prepare_install.py` must report an old installed Factory as legacy/
  requires-human-removal, never schedule it as a new skill, silently uninstall
  it or claim saved/removed by listing. Test staged-copy and package-only paths,
  hash equality and missing sibling failures outside repository imports.
- [ ] Run `python tools/dev.py package`; inspect generated
  `plugin/install/plugin-install.json`, never edit it. Repeat the focused command
  GREEN and `python -B -m unittest tests.unit.test_candidate_1130 -v` to retain
  historical profile behaviour. Parent reviews old-name occurrences by context.

Historic releases, source pins, old schema IDs, old receiving URLs and quoted
approval records remain historical. Current links to the moved source must
resolve; use a precise current link or commit-qualified historical link, never
a blanket grep replacement. Later D1 completes reader/wiki/catalogue guidance.

### Task 3 — SF2-C3: strict RP contracts and projection (M, builder)

**Files:** new `F/references/requirements-package.schema.json`,
`F/references/requirements-export.schema.json`,
`F/references/requirements-package-contract.md`,
`F/scripts/requirements_model.py`, `F/scripts/requirements_projection.py`,
`F/examples/caldova-requirements-package.json`,
`tests/sf2_fixture.py`, `tests/unit/test_sf2_contracts.py`;
renamed `F/scripts/factory_common.py` only for proved subset compatibility.
The existing copied `intake.schema.json` stays byte-identical legacy evidence.

```python
def test_projection_and_ids_are_not_second_authorities(self):
    p = self.fixture.package()  # Synthetic complete draft, no sign-off.
    before = copy.deepcopy(p)
    checked = model.validate_package(p, profile=self.fixture.profile())
    self.assertEqual(p, before)
    self.assertEqual(checked["acceptance"][0]["id"], "AC-001")
    raw = projection.markdown(checked).encode("utf-8")
    projection.verify_projection(checked, raw)
    with self.assertRaisesRegex(FactoryError, "^SF2_PROJECTION_MISMATCH$"):
        projection.verify_projection(checked, raw + b"\nChanged scope\n")
```

- [ ] Add this test and table-driven strict JSON/field/schema cases. Run
  `python -B -m unittest tests.unit.test_sf2_contracts -v`;
  initial RED: missing RP model/projection, followed by real assertion RED once
  import scaffolding exists. Record both; scaffolding alone is not feature proof.
- [ ] Use existing bounded `decode`, `encoded`, `conforms`, date/path functions.
  Restrict schemas to the supported local vocabulary; do not add a generic JSON
  Schema engine, remote `$ref`, `jsonschema` dependency or automatic defaults.
- [ ] Validate `RP-YYYY-nnn`, scalar Domain/scope, immutable positive revision,
  source-qualified retained IDs, unique identities and exact profile revision.
  Explicit unknowns are allowed only at specified fields; present null/empty/
  wrong-type/unsupported schema is malformed, not absent.
- [ ] Produce Markdown from canonical JSON only; supplied mismatched Markdown
  fails. Stable LF/ordering and detached validation must reproduce bytes and
  preserve originals. Do not make unresolved semantics “valid” through warnings.
- [ ] Same command GREEN, plus
  `python -B -m unittest tests.unit.test_factory_contract -v`.
  Parent reviews the executable contract against G1 before any downstream use.

### Task 4 — SF2-N1: one naming profile and generated identity consumer (M, builder)

**Files:** new
`plugin/skills/frontier-agent-identity/kit/config/naming-profile.json`,
`plugin/skills/frontier-agent-identity/kit/config/naming-profile.schema.json`,
`plugin/skills/frontier-agent-identity/kit/scripts/naming_profile.py`;
existing identity `scripts/seed_identity.py`, `scripts/apply_identity.py`,
`kit/scripts/identity_lib.py`, `kit/scripts/validate_identity.py`,
`kit/config/agent-identity.schema.json`; new `tests/unit/test_sf2_naming.py`.

```python
def test_identity_consumes_profile_and_refuses_competing_settings(self):
    profile = self.fixture.profile()
    expected = naming.identity_settings(profile)
    cfg = self.seed_from_profile(profile)  # Test-local adapter to actual CLI.
    self.assertEqual(cfg["naming"], expected["naming"])
    self.assertEqual(cfg["environments"], expected["environments"])
    cfg["environments"][0]["name"] = "OTHER"
    with self.assertRaisesRegex(ValueError, "profile"):
        self.validate_identity_against_profile(cfg, profile)
```

- [ ] Add profile/consumer tests; run
  `python -B -m unittest tests.unit.test_sf2_naming -v`.
  RED: identity still independently derives naming/environment settings.
- [ ] Implement the frozen profile contract in one canonical file. Seed
  configuration records exact profile ID/revision and derives settings;
  explicit conflicting config/CLI flags fail, not “last writer wins”.
  Preserve old-profile inputs through explicit legacy compatibility/migration.
  Proposed selection is `seed_identity.py --naming-profile profile.json`,
  defaulting only to the bundled canonical profile when no explicit profile is
  selected. Existing explicit `--prefix`/`--envs` must agree with the selected
  profile; absence of those flags is not a competing default authority.
- [ ] Supply all thirteen exact phase labels from the design, not thirteen
  generated agents. Coding Agent is a per-WP assignment; read-only Checker is
  distinct from deterministic tests and human sign-off. Persona adds no role
  authority. Proposed environment names never prove DEV availability.
  Add positive/negative environment-postfix, maximum-length and machine-name
  exclusion assertions against the existing identity N1–N6 constraints.
- [ ] Reuse existing kit-module loading for the specific profile library.
  Installed/standalone kits carry the profile and validator. Consumers compare
  bindings/settings; no editable second profile, fallback download or new
  cross-plugin loader. Core work without SF2 data remains independent.
- [ ] Same command GREEN; run
  `python -B -m unittest tests.unit.test_cowork_identity tests.unit.test_identity_catalogue -v`.
  Record actual intended identity deltas for D2's later raster measurement.

### Task 5 — SF2-N2: scoped terminology refusals (S, builder)

**Files:** naming library from N1; `F/scripts/factory_projection.py`,
`F/references/requirements-package-contract.md`;
new `tests/unit/test_sf2_terminology.py`. B2 later wires Blueprint output checks.

```python
def test_machine_history_exemption_does_not_clear_new_prose(self):
    p = self.fixture.package()
    p["sources"][0]["legacy_id"] = self.fixture.prohibited_token()
    self.assertEqual(naming.check_generated_text(p, self.profile), [])
    p["goals"][0]["text"] = self.fixture.prohibited_token()
    self.assertTrue(naming.check_generated_text(p, self.profile))
```

`prohibited_token()` selects an actual reviewed G1 profile entry, not an invented
private vocabulary. Complete fixtures/paths must match that frozen schema.

- [ ] Add schema-path-specific cases for generated text, legitimate business/
  product uses, machine IDs, provenance, history, licences and attributed
  quotations. Run `python -B -m unittest tests.unit.test_sf2_terminology -v`;
  RED: prohibited generated prose is not detected.
- [ ] Implement the narrow text walk and exact profile-aware findings.
  Internal findings may name safe schema paths, not restricted payload values;
  customer export blocks violations with a static code.
- [ ] Test malformed exemptions, missing quote attribution, whole-document
  bypass attempts and exempt fields next to prohibited new prose. Exemptions
  do not override original sharing/classification checks.
- [ ] Run `python -B -m unittest tests.unit.test_sf2_terminology tests.unit.test_sf2_naming -v` GREEN.
  No global replacement, whole-file ignore list or general lint framework.

### Task 6 — SF2-N3: current canon is a method, not phase-agent authority (S, builder)

**Files:** `BP/templates/blueprint-defaults.json`, `BP/scripts/canon.py`,
`BP/scripts/seed_blueprint.py` only for explicit current-profile selection;
new `tests/unit/test_sf2_canon.py`. Current examples are adapted later in R2,
not wholesale rewritten here; historical source fixtures stay unchanged.

```python
def test_method_phases_do_not_create_coding_agents_or_business_domains(self):
    bp = self.fixture.core_blueprint()
    before = self.business_agent_ids(bp)
    seeded = self.seed_current_method(bp)  # Actual seed/canon entry points.
    self.assertEqual(self.business_agent_ids(seeded), before)
    labels = [p["label"] for p in self.method_phases(seeded)]
    self.assertEqual(labels, [p["label"] for p in self.profile["phases"]])
    self.assertEqual(len(labels), 13)
    self.assertEqual(self.generated_coding_assignments(seeded), [])
```

The inspection helpers are test-local and exclude the explicitly recognised
legacy method/reference lane; they must not hide a new business-agent mutation.

- [ ] Run `python -B -m unittest tests.unit.test_sf2_canon -v`;
  RED: canon still seeds the old method/phase-persona authority or competing
  phase labels. Confirm failure is the intended semantic assertion.
- [ ] Project current Software Factory method/roles from N1's profile instead
  of introducing another editable vocabulary. Treat the legacy `kind:factory`
  lane as explicit method/reference context, not a customer's RP Domain or
  automatically assigned Coding Agents. Preserve original IDs/links as history.
- [ ] Replace only relevant generated prose that contradicts P1/P2/P5/P11,
  including automatic-learning/delivery claims. Do not rename legitimate
  business/product names or recreate authored agents/PRDs. New phase records
  create no operational assignments; a proposed Coding Agent slot is per WP.
- [ ] Test absent optional SF2 leaves core work functional without importing
  Factory/Workspace/FinOps; supplied malformed profile fails only the requested
  method generation. Rerun the same command GREEN and
  `python -B -m unittest tests.unit.test_risks_prd -v`.
  Parent reviews current-versus-historical fixture scope before A1.

### Task 7 — SF2-A1: retained AC identities and accountable WBS (M, builder)

**Files:** `F/scripts/requirements_model.py`,
`F/references/requirements-package.schema.json`;
new `tests/unit/test_sf2_coverage.py`; synthetic fixture additions.

```python
def test_one_primary_allows_contributors(self):
    p = self.fixture.package()
    primary = p["work_packages"][0]["coverage"][0]
    contributor = copy.deepcopy(primary)
    contributor["role"] = "CONTRIBUTOR"
    p["work_packages"][1]["coverage"] = [contributor]
    model.validate_wbs(p)
    p["work_packages"][1]["coverage"][0]["role"] = "PRIMARY"
    with self.assertRaisesRegex(FactoryError, "^SF2_PRIMARY_COVERAGE$"):
        model.validate_wbs(p)
```

- [ ] Add this behavioural assertion, missing-PRIMARY and explicit out-of-scope
  cases. Run `python -B -m unittest tests.unit.test_sf2_coverage -v`;
  RED: coverage semantic check is absent or accepts two PRIMARYs.
- [ ] Resolve qualified references against the supplied exact package set.
  Reject duplicate IDs in their defined namespace, dangling AC/Feature/WP/
  Subsystem references, unqualified ambiguous source IDs, multi-Domain Feature
  and multi-Subsystem WP. Preserve explicit split/link reasons and dependencies.
- [ ] Add missing linked-package, dependency cycle and supersession cycle tests;
  deterministic graph walk is local to this model, not a graph framework.
  Contributor/reference edges never count as a second PRIMARY or replace one.
- [ ] Preserve authored FR/NFR/AC/use-case IDs and Feature/WP references across
  reordering/subset selection. Do not use shared PRD derived numbering as a
  licence to rederive/overwrite accepted source records.
- [ ] Run `python -B -m unittest tests.unit.test_sf2_coverage tests.unit.test_sf2_contracts -v` GREEN.
  Inspect output: optional Initiative → Feature → WP only, no generated
  implementation Tasks, issues, coding assignments or acceptance of work.

### Task 8 — SF2-A2: applicability, readiness and exact business review (M, builder)

**Files:** `F/scripts/requirements_model.py`,
`F/scripts/requirements_projection.py`, contract/schema from C3;
new `tests/unit/test_sf2_readiness.py`.

```python
def test_draft_unknown_is_not_signed_off_handover(self):
    p = self.fixture.package()
    self.assertTrue(model.readiness_gaps(p))
    model.validate_package(p, profile=self.profile)  # Structurally valid draft.
    p["business_signoff"] = self.fixture.signoff_for(p)
    with self.assertRaisesRegex(FactoryError, "^SF2_READINESS_BLOCKED$"):
        model.validate_package(p, profile=self.profile)
```

All fixture reviews are labelled synthetic and authenticate nobody.

- [ ] Test draft-versus-signed-off outcomes, absent/empty/malformed sign-off and
  changed revision/scope/material inventory. Run
  `python -B -m unittest tests.unit.test_sf2_readiness -v`;
  RED: blocking unknowns/sign-off revision mismatch currently pass.
- [ ] Require applicability, owner role, evidence and explicit gaps for
  integration truth, DEV per Tech Stack, service doubles, synthetic data,
  CI duration and Preview affordability. Missing stack/owner/budget stays
  to-confirm, not an invented environment, endpoint, price or zero.
- [ ] Validate actual supplied role/date/disposition/revision/inventory records.
  A copied reviewer/status does not carry review to a new revision. Hashes
  establish consistency, never authenticated sign-off or legal clearance.
- [ ] Keep business sign-off separate from receiver Triage, Gate Spec,
  implementation permission, Gate Go-Live and repository approvals. Optional
  Given/When/Then is labelled draft Specification input, not a test result.
- [ ] Run `python -B -m unittest tests.unit.test_sf2_readiness tests.unit.test_sf2_coverage -v` GREEN.
  Parent reviews one structurally valid gapped draft and one synthetic exact
  reviewed fixture; neither is actual customer approval.

### Task 9 — SF2-P1: template-independent RP producer (M, builder)

**Files:** new `F/scripts/export_requirements.py`;
`F/scripts/requirements_projection.py`, `F/scripts/factory_projection.py`,
`F/scripts/factory_archive.py` (RP-specific exclusive publication only);
new `tests/unit/test_sf2_export.py`; fixture additions. Preserve source-only
financial owner tests; D2a owns remaining retired-CLI test porting.

**Proposed CLI, freeze at G1:**

```text
python <installed-skill>/scripts/export_requirements.py --request request.json --source-root originals --baseline-root reviewed --out-dir Caldova-RP-r1 --receipt Caldova-RP-r1.receipt.json
```

`--receipt` is required and outside the export directory/archive and all input
roots. A caller supplies each RP ID/revision; there is no silent allocation,
template download or overwrite/force flag. Default export reports a valid draft
or exact recorded business-review disposition, never receiver acceptance.

```python
def test_default_exports_requirements_without_template_or_delivery(self):
    result = self.run_export(self.fixture.export_request())  # Actual CLI.
    self.assertEqual(result.returncode, 0, result.stdout)
    receipt = json.loads(result.stdout)
    self.assertEqual(receipt["export_validation"], "passed")
    self.assertEqual(receipt["receiver_validation"], "not-performed")
    self.assertEqual(receipt["delivery"], "not-recorded")
    self.assertFalse(any(p.name == "AGENTS.md" for p in self.out.rglob("*")))
    self.assertEqual(self.original_map(), self.before)
```

- [ ] Add actual CLI tests with no template file/tool/environment available.
  Run `python -B -m unittest tests.unit.test_sf2_export -v`;
  RED: template-independent producer/receipt absent.
- [ ] Implement `main(argv=None) -> int` using existing parser/error style:
  prevalidate request, safe-read originals/reviewed bytes under one bounded
  budget, validate exact package set/profile, coverage/readiness, original
  ancestry/privacy/sharing, projection parity and material inventory **before**
  output effects. No draft bypass for file/metadata sharing.
- [ ] Add a specific RP adapter to existing projection checks. Existing
  `check_sharing(request, records, baseline, original_blueprint)` is bound to
  old intake; do not pretend its signature accepts an RP. Reuse its proven
  ancestry/classification rules through explicit reviewed field mapping, with
  financial provenance unchanged. Do not copy a second financial calculator.
- [ ] Stage canonical JSON, Markdown and selected attachments; finalise first,
  compute each actual exported-file digest second, publish the external receipt
  last. It excludes itself; neither inventory nor archive asks for its own hash.
  Success stdout only follows final receipt publication; static errors contain
  no host-local paths, supplied private values or partial success object.
  Verify all completed data before the final atomic receipt publication; do
  not schedule fallible filesystem work after a success receipt is committed.
- [ ] Same command GREEN plus
  `python -B -m unittest tests.unit.test_factory_privacy tests.unit.test_factory_finops.Financial.test_core_does_not_import_or_run_finops_even_if_acknowledged tests.unit.test_factory_finops.Financial.test_unrequested_build_handover_cannot_bypass_strict_readiness -v`.
  This focused helper regression is not the full legacy CLI suite, whose
  current/historical execution boundary is deliberately ported in D2a.
  Parent checks no repository, Tasks, issues, application files, implicit
  delivery, sign-off or engineering status were generated.

### Task 10 — SF2-P2: attachment integrity and failure-safe publication (M, builder)

**Files:** RP producer/projection/archive from P1; existing
`tests/unit/test_factory_archive.py`, `tests/unit/test_factory_privacy.py`
only where needed for shared regressions; new
`tests/unit/test_sf2_export_safety.py`.

```python
def test_changed_bytes_and_late_failure_never_publish_success(self):
    self.fixture.change_attachment_after_review()
    result = self.run_export()
    self.assertNotEqual(result.returncode, 0)
    self.assertFalse(self.out.exists())
    self.assertFalse(self.receipt.exists())
    self.assertEqual(self.original_map(), self.before)

def test_late_receipt_io_failure_preserves_caller_files(self):
    with mock.patch.object(exporter, "_publish_receipt", side_effect=OSError):
        self.assertNotEqual(self.call_main(), 0)
    self.assertNotIn('"export_validation": "passed"', self.stdout())
    self.assertFalse(self.receipt.exists())
    self.assertEqual(self.prior_good.read_bytes(), self.prior_good_bytes)
```

`_publish_receipt` is a proposed small private injection seam, not a public
framework. Add a real subprocess/race case as well as deterministic I/O doubles.

- [ ] Run `python -B -m unittest tests.unit.test_sf2_export_safety -v`;
  expected RED is a missing integrity/refusal/exclusive-output assertion,
  not a fabricated failure or unrelated baseline.
- [ ] Exercise exact/over limits inherited from current hardening: 1 MiB JSON,
  16 MiB per ordinary file, shared 64 MiB source-plus-reviewed reads; bootstrap
  still retains 32 MiB compressed/64 MiB decoded/4,096 source members and
  128 MiB/4,096 final expanded entries. Freeze RP attachment/count limits at G1
  within these ceilings, not arbitrary increases.
- [ ] Keep safe relative paths, case/slash aliases, ancestor/descendant FILE
  collisions, symlink/reparse/hardlink refusals, bounded actual reads and
  original-byte/CRLF preservation. Test both path orders and every proposed
  output against all inputs, prior outputs and external receipt aliases.
- [ ] Require new destinations and exclusive publication. Reuse the proven
  stage/complete-bytes/exclusive-link/report-last method in
  `frontier-user-experience/scripts/seed_user_experience.py` as the safety
  reference; do not make RP depend on that optional sibling. RP-specific code
  belongs in the existing archive module, not a new general publish framework.
  Validation writes no deliverable. Late I/O reports any partial **new** target
  safely, leaves no success receipt and never deletes/rolls back caller files.
- [ ] Test absent optional HTML succeeds; selected HTML is reviewed/inventoried,
  safely parsed as data for element IDs, and missing/duplicate/dangling AC maps
  fail. No screenshot/hidden-text coverage inference or HTML execution.
  Supplied unsupported files fail, not rename/drop. Test original private
  parents, transformed metadata, history, filenames, restricted refs, secrets,
  opaque-file review and nested financial ancestry as well as safe controls.
- [ ] Same command GREEN; run
  `python -B -m unittest tests.unit.test_factory_archive tests.unit.test_factory_shared_zip tests.unit.test_factory_privacy -v`.
  Frozen inputs to two **new** destinations give identical relative file maps/
  receipt bytes; a second export to the same destination refuses unchanged.

### Task 11 — SF2-P3: explicit legacy migration, new draft outputs (M, builder)

**Files:** new `F/scripts/migrate_requirements.py`,
`F/references/migration.md`, `tests/unit/test_sf2_migration.py`;
`F/scripts/requirements_model.py` only for a proven migration invariant.
Legacy `factory_contract.py`, `intake.schema.json`, template profile and
attributed fixture bytes are read-only migration evidence.

**Proposed CLI:** `python <installed-skill>/scripts/migrate_requirements.py
--legacy legacy.json --mapping mapping.json --source-root originals
--out-dir Caldova-RP-migrated --receipt Caldova-RP-migrated.receipt.json`.
Mappings supply actual intended Domain/scope/RP identity and qualified IDs.
They cannot confer consent. No `--assume-approved`, automatic installed-copy
deletion or default old-source migration during normal export.

```python
def test_legacy_acceptance_and_operate_claim_are_not_inherited(self):
    old = self.fixture.legacy_accepted_with_operate_note()
    original = old.read_bytes()
    migrated = self.migrate_and_read(old)  # Actual migration CLI.
    self.assertNotIn("business_signoff", migrated)
    self.assertNotIn("capability_baseline", migrated)
    self.assertTrue(model.readiness_gaps(migrated))
    self.assertEqual(migrated["acceptance"][0]["id"], "AC-001")
    self.assertEqual(old.read_bytes(), original)
```

- [ ] Run `python -B -m unittest tests.unit.test_sf2_migration -v`;
  RED: explicit migration missing or copies authority from legacy records.
- [ ] Accept only supported, validated old shapes, with explicit source/version
  maps and split/unknown gaps. Ambiguous source IDs or missing Domain/Subsystem
  mapping must not yield a validated export. A migration worksheet may expose
  incompleteness but is distinctly not an RP success receipt.
- [ ] Preserve old paths, bytes, original identities/classification ancestry and
  actual hashes. Do not silently redact or rewrite old baseline/history JSON;
  approved transformations remain new outputs with lineage.
- [ ] Copy source facts/references only. Strip no private ancestry to clear
  sharing. Require new business review and separately supplied baseline
  evidence for new revisions; no sign-off, status or delivery inheritance.
- [ ] Run `python -B -m unittest tests.unit.test_sf2_migration tests.unit.test_sf2_export_safety -v` GREEN.
  Parent verifies unsupported/unknown old schema is an error, unavailable
  historical originals are unverified, and installed legacy handling is
  explicit user guidance rather than a false migration-complete claim.

### Task 12 — SF2-B1: exact evidence-bound Capability Baseline (M, builder)

**Files:** new `F/scripts/capability_baseline.py`,
`F/references/capability-baseline.schema.json`,
`F/references/capability-baseline-contract.md`,
`F/examples/caldova-capability-baseline.json`,
`tests/unit/test_sf2_baseline.py`.

```python
def test_absent_is_not_malformed_and_old_revision_is_not_current(self):
    p = self.fixture.package(revision=2)
    view = baseline.project_board(p)
    self.assertEqual(view["engineering"]["status"], "not-yet-reported")
    with self.assertRaisesRegex(FactoryError, "^SF2_BASELINE_SHAPE$"):
        baseline.project_board(p, {"schema": "frontier-capability-baseline/1.0"})
    old = self.fixture.baseline(rp_revision=p["revision"] - 1)
    view = baseline.project_board(p, old, package_set=self.fixture.history())
    self.assertEqual(view["engineering"]["status"], "not-yet-reported")
    self.assertTrue(view["historical_reports"])
```

Use revision 2/current and known revision 1 in this fixture; do not manufacture
an invalid revision 0 just to test historical treatment.

- [ ] Run `python -B -m unittest tests.unit.test_sf2_baseline -v`;
  RED: exact-revision validation/projection absent.
- [ ] Validate strict canonical JSON and Markdown parity, independent schema
  version `frontier-capability-baseline/1.0`, engineering metadata only. Every
  supplied claim needs the frozen exact scope, source/version, as-of,
  environment, applicability and evidence; missing required values are errors.
- [ ] Test unknown enum, malformed/null/empty baseline, conflicting same-key
  reports, dangling scope/evidence and unsupported version. Do not catch these
  and display “not reported”. A claim asserting an old report applies to a new
  revision/environment fails; known legitimate old scope is retained historical
  and cannot populate current status.
- [ ] Dated but otherwise exact reports remain displayed as-of with **freshness
  not assessed**. No TTL/expiry defaults. Explicit report supersession prevents
  last-writer/optimistic selection. Require matching build/release/production
  evidence type/scope before exposing those reported claims; structural
  validation does not authenticate authors or live-check operations.
- [ ] Run `python -B -m unittest tests.unit.test_sf2_baseline tests.unit.test_sf2_contracts -v` GREEN.
  Model review includes negative environment, Subsystem, RP revision and
  optional WP-scope mutations, not only happy-path status labels.

### Task 13 — SF2-B2: two-axis Blueprint input and safe projection (M, builder)

**Files:** `BP/scripts/build_blueprint.py`, `BP/scripts/build_with_identity.py`,
`BP/scripts/merge_feedback.py`, `BP/scripts/prd_model.py`,
`plugin/skills/frontier-solution-design/scripts/prd_model.py`,
`BP/references/blueprint-schema.md`; new
`tests/unit/test_sf2_board.py` and authored synthetic
`tests/fixtures/software-factory/caldova-view.json`;
`F/scripts/capability_baseline.py` projection
adjustments only after its owner hands over. Do not edit renderer JS here.

```python
def test_export_and_notes_cannot_advance_delivery_or_engineering(self):
    bp = self.fixture.blueprint_with_package()
    bp["software_factory"]["notes"] = "Released and in production"
    built = self.build_detached(bp)  # Actual Blueprint builder.
    card = built["software_factory"]["board"]["cards"][0]
    self.assertNotEqual(card["envisioning"], "handed-over")
    self.assertEqual(card["engineering"]["status"], "not-yet-reported")
    self.assertEqual(card["rp_revision"], self.fixture.package()["revision"])
```

- [ ] Run `python -B -m unittest tests.unit.test_sf2_board -v`;
  RED: old agent-stage derivation/notes can imply delivery or new block is
  unvalidated. Include actual standalone and wrapper CLI tests, not only DTOs.
- [ ] Implement only the G1-selected Blueprint schema approach. With the
  recommended additive model, document root **`frontier-blueprint/1.0` unchanged**
  and strict optional **`frontier-software-factory-view/1.0`**. Missing block is
  core absence; present null/unknown/malformed/conflicting sources fail before
  publication. Requested missing Factory/profile dependency fails explicitly;
  no optional import for ordinary core builds and no repository fallback.
- [ ] Build a detached, read-only board projection. Envisioning
  Hypothesis/Validated/Designed/Handed over requires its own scope/evidence.
  Handed over needs actual exact-revision delivery date/receiving role/
  destination evidence. Export/CSV download/reviewer/notes never supplies it.
  Regenerate the projection from supplied validated RP/baseline/delivery facts;
  a cached `board` DTO is derivative, not authoritative input. Test a forged
  cached board and a mismatched canonical source are explicitly refused.
- [ ] Engineering comes only from B1. Test localStorage feedback and
  `merge_feedback.py` cannot promote either authority axis. Legacy agent-stage
  notes stay historical workshop context, not imported engineering evidence.
  Preserve old core views without presenting a new SF2 completion claim.
- [ ] Validate original ancestry before customer projection, revalidate surviving
  scope/refs/profile afterwards and do not leak withheld IDs/counts/gaps through
  board summaries/CSV/downloads. Hook N2 into actual generated output checks.
  Shared PRD code may expose retained RP references, never overwrite their IDs.
  Keep both copies byte-identical.
- [ ] Same command GREEN; run
  `python -B -m unittest tests.unit.test_risks_prd tests.unit.test_sf2_baseline tests.unit.test_sf2_terminology -v`.
  No new network import, real Workspace action or FinOps install dependency.

### Task 14 — SF2-R1: evidence-bound board rendering (M, renderer)

**Files:** `src/renderer/template.js`, `src/renderer/template.css`,
`src/renderer/skeleton.html` only if a real accessibility need is demonstrated;
new `tests/dom/software-factory.test.mjs`. Parent generates
`BP/templates/frontier-blueprint-template.html` through tools only.

```javascript
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { openBlueprint, txt } from "./helpers.mjs";

const noReport = JSON.parse(fs.readFileSync(
  "tests/fixtures/software-factory/caldova-view.json", "utf8"));

test("a workshop note cannot populate reported engineering state", async () => {
  const bp = await openBlueprint(process.env.BLUEPRINT_HTML, {
    change(data) {
      data.software_factory = structuredClone(noReport);
      data.software_factory.notes = "Released and in production";
    }
  });
  try {
    await bp.go("#/plan");
    const engineering = bp.doc.querySelector('[data-sf2-axis="engineering"]');
    assert.ok(engineering);
    assert.match(txt(engineering), /Not yet reported/i);
    assert.equal(engineering.querySelectorAll("input,select,textarea").length, 0);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});
```

The `data-sf2-axis` selector is proposed. B2 validates the authored `noReport`
fixture against the actual projection; it contains a package and no current
report. R1 can test this against the ordinary built HTML before R2 adds the
separate end-to-end demo. Valid-report tests use exact revision/environment
fixtures. Deliberate invalid DOM inputs test safe display only, not validation.

- [ ] Add DOM cases first. After building the synthetic fixture via approved
  builders, run `node --test tests/dom/software-factory.test.mjs`;
  RED: board lacks separate axes/read-only evidence fields.
- [ ] Replace current SF2 board's authority logic, not the whole renderer.
  Reuse `renderPlan`, existing element builders/escaping, filtering, focus
  restoration, download and CSV formula-injection protection.
  Show RP/revision, Domain, Feature/WP/Subsystem, Tech Stack/to-confirm, gaps and
  independent envisioning/reported-engineering evidence.
- [ ] Source all thirteen SDLC phase labels from the validated naming profile.
  Phases are not agent cards/personas; coding assignments are proposals until
  actual receiver approval. Separate human gates, read-only Checker findings
  and deterministic check evidence; no clickable “approve” masquerade.
- [ ] Show source/as-of/environment and freshness not assessed. Absent report
  differs from explicitly supplied errors; malformed embedded data gets a
  safe explicit error panel and no confident status. Known historical reports
  are visibly historical. No default optimistic column/fallback to free text.
- [ ] Test delivery remains unchanged after export/download/note persistence,
  exact revision change, legacy storage poisoning, safe text and no HTML/script
  execution. Preserve focus/keyboard, semantic headings/status and horizontal
  board accessibility; no inline event attributes, eval or new network calls.
- [ ] Before the finite 2.0 raster profile exists, use a clearly labelled
  **SVG-only development fixture**, not full reproduction:
  `python tools/dev.py template`, then
  `python tools/build_demo.py --no-png --out build/demo-sf2-dom-source`.
  Point `BLUEPRINT_HTML` temporarily at
  `build/demo-sf2-dom-source/Frontier Company Blueprint - Template (Caldova sample).html`
  and rerun `node --test tests/dom/software-factory.test.mjs` GREEN; restore
  the previous environment value afterwards. Full `dev.py dom` waits for D2b/
  D3's full fixtures. Historical expectations are scoped, not blanket rewritten.

### Task 15 — SF2-R2: explicit Caldova demo and browser scenarios (M, renderer/builder serially)

**Files:** `tools/build_demo.py`, `tools/dev.py`, `tools/build_site.py`,
`playwright.config.mjs` only for the specific isolated route;
new `tests/unit/test_sf2_demo.py`, `tests/e2e/software-factory.spec.mjs`;
`tests/dom/software-factory.test.mjs`; new authored fixture
`tests/fixtures/software-factory/caldova-blueprint.json`.
No default change to core, FinOps or UX demo consent/scope.

**Proposed flag:** `python tools/build_demo.py --with-software-factory
--no-png --out build/demo-software-factory`. It selects the reviewed synthetic RP
examples and a new isolated output, not a customer's files or a remote receiver.
This early fixture is explicitly SVG-only, not reproduction. The baseline,
when selected by the tests, is explicitly synthetic.

```javascript
test("SF2 board reports absent status and preserves evidence boundaries", async ({ page }) => {
  await page.goto("/blueprint-software-factory.html#/plan");
  await expect(page.locator('[data-sf2-axis="engineering"]')).toContainText("Not yet reported");
  await expect(page.locator('[data-sf2-axis="engineering"] select')).toHaveCount(0);
  await expect(page.getByText("RP-2026-001", { exact: false }).first()).toBeVisible();
});
```

This is a proposed Playwright sample, with `test`/`expect` imported from the
existing `@playwright/test` dependency. R1 provides the node:test DOM sample.

- [ ] First add Python mode/isolation assertions:
  `python -B -m unittest tests.unit.test_sf2_demo -v`;
  RED: no explicit isolated SF2 fixture/route. Test reserved output collisions
  and absent/empty/malformed supplied model, not just flag parsing.
- [ ] Add the explicit demo mode using existing builders, the same canonical
  RP/baseline projection and G1 profile. Ordinary `python tools/dev.py demo`
  stays core-only. `dev.py` prepares a fresh SF2 fixture for DOM/L2 analogous
  to existing explicit UX fixtures, with `BLUEPRINT_SF2_HTML` and one
  `build_site.py --software-factory-demo` route; no general overlay framework.
- [ ] Add browser/DOM scenarios for absent, valid, conflicting, historical
  revision/environment and attempted notes/localStorage promotion.
  Baseline validation rejects bad inputs; deliberate corrupted HTML must show
  an error, never a successful reported status.
- [ ] Run `python tools/dev.py template` and
  `python tools/build_demo.py --with-software-factory --no-png --out build/demo-software-factory`.
  Same Python command and `node --test tests/dom/software-factory.test.mjs`
  GREEN. Before fixture wiring the browser sample is RED for missing route/
  board. For focused development browser proof, run
  `python tools/build_site.py --demo build/demo-sf2-dom-source --software-factory-demo build/demo-software-factory --out build/site-sf2-dev --auth none`,
  temporarily set `FRONTIER_SITE_DIR` to that built site, then run
  `node node_modules/@playwright/test/cli.js test tests/e2e/software-factory.spec.mjs`.
  Restore the previous environment value. Expected focused GREEN is not full
  L2; required `python tools/dev.py site e2e` follows D2b at final integration.
- [ ] Capture actual board views and inspect 320px layout, horizontal navigation,
  large text, focus restoration, keyboard-only use, contrast/axe, CSP/console
  errors and offline network requests. Physical devices, screen readers and
  Cowork remain explicitly unperformed unless actually tested.

### Task 16 — SF2-T1: required receiver coordination for user-optional bootstrap (S, parent/human)

**Files:** proposed `F/references/receiver-compatibility.md`, current design/
PRD A.13 and SPRINT-018 through the parent. No source/template repository edit,
new profile fingerprint or guessed receiver command yet.

- [ ] Ask the person to rename/configure the actual receiving repository and
  perform any template release. Approval of this plan does not delegate those
  actions. Record actual new canonical `urruegg/frontier-software-factory`
  identity, supported RP/schema/HTML capabilities and release state.
- [ ] Obtain actual available-host discovery/acquisition evidence and immutable
  release/tag/commit/bytes. Preserve minimal five-field discovery rows, complete
  pagination, chronology and automatic source hashes. A local ZIP, old pin or
  repository redirect is not latest/compatible acquisition evidence.
- [ ] Pin the exact new receiving validator CLI, schema bytes, validator bytes,
  runtime prerequisites, RP placement/intake adapter and attachment limitations.
  Inspect as passive source until a person permits the separate developer
  receiver-validation execution. The shipped producer executes none of it.
- [ ] Human contract-review gate: approve the concrete bootstrap adapter/profile
  supplement and any exact-plan amendment before T2. Existing receiver 1.0 and
  profile 0.1 are historical compatibility references, not this new contract.
  Missing/incompatible evidence blocks SF2-T and full requested 2.0 acceptance/
  release recommendation, not independently approved template-independent coding.
- [ ] Validate prose with `python tools/dev.py docs --strict`.
  Expect zero local errors, not actual receiver/host proof. No fictional
  failing code test is needed for human coordination.

### Task 17 — SF2-T2: required bootstrap adapter and real receiver validation (M, builder)

**Files after G4a:** proposed `F/scripts/bootstrap_factory.py`,
`F/references/software-factory-template-profile.json`,
`F/references/bootstrap.schema.json`,
`tests/unit/test_sf2_bootstrap.py`, `tests/pipeline/test_sf2_receiver.py`;
existing `F/scripts/export_factory.py` becomes an explicit new-bootstrap
compatibility notice/entry only if G4 approves it;
`factory_contract.py`, `factory_archive.py`, `factory_projection.py` as
specific adapter changes; **do not alter** old profile/schema fingerprint bytes.

**Proposed CLI shape:** `python <installed-skill>/scripts/bootstrap_factory.py
--request bootstrap.json --template template.zip --package-dir Caldova-RP-r1
--out Caldova-bootstrap.zip --receipt Caldova-bootstrap.receipt.json`.
G4 must pin the final request/wire/receiver contract; this sketch is not
permission to invent a working receiver format.

```python
def test_selected_unsupported_html_refuses_without_fallback(self):
    f = self.fixture.bootstrap_with_html(receiver_supports_html=False)
    result = self.bootstrap(f)  # Actual installed CLI, synthetic source case.
    self.assertNotEqual(result.returncode, 0)
    self.assertEqual(json.loads(result.stdout)["error"], "SF2_RECEIVER_ATTACHMENT")
    self.assertFalse(f["out"].exists())
    self.assertEqual(self.original_map(), self.before)
```

- [ ] With actual G4 contract approved, add unit cases and run
  `python -B -m unittest tests.unit.test_sf2_bootstrap -v`;
  RED: new identity/profile/compatibility adapter absent. Old-source/main/
  unknown/incomplete discovery, stale receipt and selected-tag failures must
  refuse, not select older compatible bytes.
- [ ] Preserve the full passive foundation, controls/licences/modes and frozen
  RP bytes. Reuse bounded raw ZIP, collision, hash, privacy, financial and
  failure-safety checks. Do not silently drop HTML or force it through the old
  extension list; explicit incompatibility remains a named gap.
- [ ] Same command GREEN. Verify default RP mode does not import/acquire/use the
  template. Bootstrap/export receipts still say receiver/Cowork not performed;
  actual receiver output is separate external evidence, never retroactive
  mutation of the frozen RP/ZIP or copied business approval.
- [ ] In the developer integration suite, require
  `FRONTIER_SOFTWARE_FACTORY_REFERENCE`,
  `FRONTIER_SOFTWARE_FACTORY_RECEIVER_PYTHON` and
  `FRONTIER_SOFTWARE_FACTORY_RECEIVER_REQUIRED=1` from actual approved local
  prerequisites. These are proposed new variables; retain legacy
  `FRONTIER_FACTORY_*` tests/pins unchanged, not retargeted to a new receiver.
  Missing partial/required inputs are errors. Full requested 2.0 acceptance
  requires this new receiver lane enabled; an opt-out skip is not acceptance.
- [ ] Run `python -B -m unittest tests.pipeline.test_sf2_receiver -v`.
  The suite invokes the **actual G4-pinned receiver command**, checks its exact
  source/runtime/fingerprints, validates the extracted bootstrap against actual
  original/reviewed bytes and checks a mutated revision/hash/reference refusal.
  Expected GREEN: all required new receiver cases execute with zero required
  skips. Mocks, local schema-only checks and retained old receiver success do
  not satisfy this step. Do not run downloaded code from the shipped exporter.
- [ ] Parent records source-qualified output and exact boundaries. Python
  producer compatibility is not receiver runtime/customer-stack certification;
  actual supported receiver Python/Node versions come from G4. Separate
  Cowork install/routing/acquisition/delivery remain not performed without
  actual host evidence.

### Task 18 — SF2-D1: current guidance, authority docs and local links (M, docs-agent)

**Files:** `README.md`, `AGENTS.md` current inventory only, `CHANGELOG.md`,
`plugin/README.md`, `F/SKILL.md`, its contract/migration/receiver references,
`plugin/skills/frontier-envisioning/references/method.md`,
`plugin/skills/frontier-agent-identity/references/identity-method.md`,
`BP/references/blueprint-schema.md`, `docs/prd.md`, `docs/solution-design.md`,
`docs/getting-started.md`, `docs/starter-prompts.md`, `docs/demo/README.md`,
`docs/wiki/skills/README.md`,
new `docs/wiki/skills/frontier-software-factory.md`,
existing `docs/wiki/skills/frontier-agent-factory.md` as a truthful historical
pointer, `docs/wiki/ux-identity.md`, `docs/brandkit/README.md`;
parent-owned idea/spec/plan/sprint catalogues and SPRINT-018.
Proposed new rationale `docs/adr/0033-package-first-software-factory.md` and ADR
catalogue **only after parent confirms 0033 is still free**; otherwise select
and record the next real unallocated number before editing.

- [ ] Document actual behaviour/CLIs after reviewed slices, not invented final
  fields. Show one generic Caldova Domain/scope RP, contributor coverage,
  owner/readiness gaps, optional HTML, explicit migration and missing-baseline
  board. Explain legacy installed-copy handling and optional bootstrap limits.
- [ ] PRD owns requirements/P1–P11, target **2.0.0**, A.12 superseding only the
  old prospective 2.0 roadmap and A.13 actual decisions. Historical Work IQ/
  telemetry roadmap remains dated context, not newly authorised scope.
  Solution design owns architecture/flows and B.9 actual verification.
- [ ] New rationale explains package-first/independent-state/profile choices
  with alternatives; leave it Proposed until a person accepts it. Preserve
  ADR-0025/0032 and their source-qualified old decisions. Repair **current**
  local links into moved files; old URL/identifier references remain history.
- [ ] Verify explicit/vague invocation examples route correctly, new installs
  name only Software Factory, old release guidance remains qualified, and
  identity/Workspace/UX/FinOps boundaries are unchanged. Display terms are
  English; no new branding claim or real engagement evidence is introduced.
- [ ] For prose, use proportional validation:
  `python tools/dev.py docs --strict`, then
  `python -B -m unittest tests.unit.test_docs_contract tests.unit.test_docs_validation tests.unit.test_docs_layout -v`.
  Expected: zero documentation errors and unchanged existing checker contracts.
  If a checker genuinely changes, add a failing checker fixture first; never
  relax historical metadata/link/approval checks merely to make prose pass.
- [ ] Parent reviews docs against actual code and exact acceptance, completes
  backlinks and records evidence. Do not claim tests were run by docs-agent,
  promote policy, alter protected routing or publish Wiki/remotes autonomously.

### Task 19 — SF2-D2a: installed-package isolation and integration (M, builder)

**Files:** new `tests/unit/test_sf2_package.py`,
`tests/pipeline/test_sf2_handover.py`; existing
`tests/unit/test_factory_export.py`, `tests/unit/test_factory_package.py`,
`tests/pipeline/test_factory_receiver.py`, `tests/unit/test_workspace.py` only
for current-versus-historical execution boundaries,
`tools/selftest.py`, `tools/skill_brandkit.py`,
`tests/unit/test_skill_brandkit.py`, `tools/build_release.py` current notice;
`F/SKILL.md` only for discovered invocation defects, not unreviewed features.
Parent-generated current reference output: `docs/brandkit/manifest.json` and
new `docs/brandkit/assets/frontier-software-factory.svg`/`.png`; existing
historical asset bytes are preserved, not renamed over or retouched.

```python
def test_extracted_cli_has_no_repository_or_network_fallback(self):
    installed, candidate = build_candidate(self.root)
    self.assertNotIn("skills/frontier-agent-factory/", self.member_text(candidate))
    result = self.run_installed_rp(installed, cwd=self.outside_repository)
    self.assertEqual(result.returncode, 0, result.stdout)
    self.assertFalse((installed / "skills/frontier-finops").exists())
    self.remove_required_profile(installed)
    fresh = self.fixture.new_export_destination()
    refused = self.run_installed_rp(installed, destination=fresh)
    self.assertNotEqual(refused.returncode, 0)
    self.assertEqual(json.loads(refused.stdout)["error"], "SF2_PROFILE_REQUIRED")
    self.assertFalse(fresh.exists())
```

All helper names except existing `build_candidate` are test-local proposed
adapters, not production APIs. Missing profile must fail before output.

- [ ] Run `python -B -m unittest tests.unit.test_sf2_package -v`;
  RED: new exact installed CLI/profile/link/self-test integration absent.
  Build two independent sanctioned candidate ZIPs, not repository CLI substitutes.
- [ ] Exercise the extracted ZIP and skill-only install from a temporary
  directory outside the repository, using `-S -B`, cleared `PYTHONPATH`/
  `PYTHONHOME`, actual bundled siblings and existing network/process audit traps.
  Hide repository paths; remove a requested sibling and verify refusal.
  Missing optional SF2 on a core-only build remains independent.
- [ ] Keep installed ten-skill/maturity/version/hash/copy-plan checks; FinOps
  not registered/copied, no financial execution workaround. Port current
  self-test/brandkit metadata to finite 2.0/new canonical name while retaining
  explicit old profiles, immutable assets and historical tests.
  Identity/reference images are documentation, not new runtime branding.
  Add a failing finite-2.0 reference assertion in
  `tests/unit/test_skill_brandkit.py` before changing the tool; parent generates
  output via `python tools/skill_brandkit.py`, then runs
  `python tools/skill_brandkit.py --check` and
  `python -B -m unittest tests.unit.test_skill_brandkit -v` GREEN.
- [ ] Port old **current-CLI** export expectations to RP/bootstrap boundaries
  with equivalent archive/path/privacy/financial/determinism negatives, plus
  explicit retired-entry/no-fallback refusal. Keep old schema/helper tests and
  historical accepted bytes. The opt-in legacy receiver proof must use an
  actual verified historical producer ZIP/reference, never today's renamed
  candidate pretending to be 1.13.0; require that extra approved offline input
  when the legacy proof is requested. Preserve its old pin/runtime evidence,
  report missing required prerequisites as errors and do not claim new receiver
  compatibility from it. G4 alone governs new receiver integration.
- [ ] Add a bounded pipeline case: actual RP CLI → validated RP bytes/projection
  → explicitly supplied synthetic baseline → actual Blueprint rebuild →
  asserted exact board revision/source/environment. Include absent/error/
  historical controls. While T2 is unavailable, record the receiver step as
  **not performed** and this as partial-lane evidence only, not a mock passing
  as real receiver or satisfaction of full requested 2.0 acceptance.
- [ ] Same command GREEN, then
  `python -B -m unittest tests.pipeline.test_sf2_handover -v` and
  `python tools/dev.py selftest`.
  Parent checks identical candidate bytes and entire relevant output maps,
  no exclusions/normalisation that hide differences, and real module isolation.

### Task 20 — SF2-D2b: measured finite 2.0 demo/raster profile (M, builder)

**Files:** `tools/demo_raster.py`, `tools/build_demo.py`,
`tools/build_docs_demo.py` only for measured current schema/source paths;
new `tests/unit/test_demo_raster_200.py`,
`tests/fixtures/caldova-raster-2.0.0-inputs.json`;
existing `tests/unit/test_demo_raster*.py` finite-set expectations only,
not old recorded hashes; `tests/unit/test_docs_demo.py` current profile cases.
Never edit `releases/**`, original raster fixtures or historical profile files.

```python
def test_two_zero_profile_refuses_unmeasured_input(self):
    kit = self.build_measured_kit()
    self.assert_verified_profile(kit, version="2.0.0")
    target = kit / self.measured_changed_input
    target.write_bytes(target.read_bytes() + b"\nmutation\n")
    with self.assertRaises(demo_raster.RasterProfileError):
        demo_raster.replay(kit, version="2.0.0")
```

The test receives real measured inputs from the approved builder, not a
placeholder digest; no test imports a TestCase merely to run its suite twice.

- [ ] Run `python -B -m unittest tests.unit.test_demo_raster_200 -v`;
  RED: 2.0.0 is unapproved/unmeasured, or mutations are not refused.
  Do not simply add 2.0.0 to an allowed-version set to manufacture GREEN.
- [ ] Generate identity products normally with `--no-png` into an isolated
  development destination and measure **all** non-raster inputs. Compare exact
  file sets/bytes, including N1's new profile/validator/settings, to the retained
  historical inputs. Preserve the old 205-input/223-raster expectations as
  historical evidence; do not assume future counts stay the same.
- [ ] Only if visual dependencies are demonstrably unchanged, add a finite
  2.0 profile with actual measured complete input inventory, exact approved
  deltas/additions and provenance. Do not loosen the historical two-path
  override rule for other versions. Where changed visual dependencies prevent
  replay, stop for an approved real raster-generation/preservation amendment;
  never replay old pixels over changed inputs or copy the golden ZIP.
- [ ] Test absent/malformed profile, added/removed/tampered input, wrong
  profile/asset hash, unexpected raster, unknown future version and unchanged
  historical versions. Reproduction remains enabled and fails on mismatch.
  Development SVG-only success is not a full-PNG/release proof.
- [ ] Same focused command GREEN and
  `python -B -m unittest discover -s tests/unit -t . -p "test_demo_raster*.py" -v`.
  Parent then runs `python tools/dev.py template package demo docs-demo`.
  Generated template/install/tracked demo/images come only from sanctioned
  commands. If docs-demo is stale, regenerate; do not hand-edit HTML/images.
- [ ] Repeat independent package and full demo builds; compare complete actual
  maps/ZIP bytes. A new measured digest belongs to the new finite fixture,
  never an amendment of released hashes or a fictitious 2.0 release record.

### Task 21 — SF2-D3: integrate, verify and hand back (M, parent)

**Files:** only reviewed integration corrections in the owning slices, actual
evidence in `docs/solution-design.md` B.9 and SPRINT-018, current catalogues and
draft PR through the parent. No protected workflow/settings/release changes.

- [ ] Confirm all eight required child issues, including SF2-T #127, have actual
  G0–G3 evidence and ordered specification/quality reviews cleared; consolidate
  findings rather than treating worker claims as approval. Missing SF2-T/G4b
  permits partial integration evidence, not completion of this task or the full
  request. Review source-qualified diffs for stray customer data, generic
  helpers, duplicate tests, authority leaks, shared-copy drift, generated-file
  edits and historical rewrites.
- [ ] Rerun focused Python and DOM suites against the integrated tree, using
  the isolated interpreter. Example focused command:
  `python -B -m unittest tests.unit.test_sf2_contracts tests.unit.test_sf2_naming tests.unit.test_sf2_coverage tests.unit.test_sf2_readiness tests.unit.test_sf2_export tests.unit.test_sf2_export_safety tests.unit.test_sf2_migration tests.unit.test_sf2_baseline tests.unit.test_sf2_board tests.unit.test_sf2_package tests.pipeline.test_sf2_handover -v`.
  All must pass; include terminology/install/demo suites in full L1.
- [ ] After generation, run `python tools/dev.py dom` and
  **`python tools/dev.py site e2e`**. Expect complete DOM and browser suite
  success with explicit skip/failure accounting, actual screenshots and no
  unhandled console/CSP failures. Earlier 1.13 or focused successes are not
  current-tree L1/L2 results.
- [ ] Run T2's **required** actual receiving-template integration separately:
  `python -B -m unittest tests.pipeline.test_sf2_receiver -v`, with T2's real
  prerequisites and `FRONTIER_SOFTWARE_FACTORY_RECEIVER_REQUIRED=1`.
  Demonstrate RP → **real receiver** → separately reported exact baseline →
  rebuilt board, using actual required-source checks and mutation negatives.
  Require delivered bootstrap and executed/passing receiver cases, not skips/
  mocks. Without that evidence, full requested 2.0 completion and release
  recommendation remain blocked unless a real later human scope amendment
  changes the governing scope. A synthetic release/production report remains
  display-test data, never actual release, delivery or Cowork acceptance.
- [ ] Check automatic exact-source CI when available. Create/update a draft PR
  with the repository template, #119/child links, agent disclosure, real command
  summaries, screenshots, outstanding human-only work and immutable-history
  assurance. Parent owns commits/pushes/remote operations, not this plan worker.
- [ ] Only after all selected P1–P11, SF2-T/G4b and G5's technical verification
  evidence are complete, request head-qualified maintainer sign-off to finish
  G5 for full-request completion/release recommendation against passing checks.
  Earlier lane sign-off is partial only.
  A person merges; only a person manages ready/approval labels, template
  settings/releases, release tags/publication and deployment. No formal
  self-approval, policy activation or actual host acceptance is inferred.

## 5. Acceptance coverage and expected failure categories

All P1–P11 below are selected release scope. Optional inputs or user operations
do not make their implementation/acceptance optional. Full-request completion
requires all eight work packages, including SF2-T delivery and actual receiver
validation; a passing template-independent lane alone is insufficient.

| Design acceptance | Primary tasks / proof |
|---|---|
| P1 canonical rename/Preview | C1–C2, D1–D2a; exact 2.0 installed inventory; required T1 actual template identity and T2 compatibility/receiver proof |
| P2 thirteen phases/roles/checkers | N1/N3, B2, R1–R2; phases do not allocate agents or permission |
| P3 orthogonal dimensions | C3, A1–A2; split/reference/mapping negatives |
| P4 package-first immutable review | C3, A2, P1–P3, required T2; default no-template/no-repository, new revision needs new review; explicit bootstrap embeds the same packages and passes actual receiver validation |
| P5 independent state/evidence | B1–B2, R1–R2; absent/error/history/environment/date/notes controls |
| P6 exactly-once PRIMARY | A1; missing/two PRIMARY refuse, contributor/reference accepted |
| P7 stable IDs/mockup links | C3, A1–A2, P2; qualified source IDs, dangling/duplicate element mapping refuses |
| P8 one profile/scoped terms | N1–N2, B2, D2a; identity conflict and schema-path exemption controls |
| P9 readiness/unknowns | A2, P1; applicable blocking gaps prevent signed-off hand-over |
| P10 optional HTML/projection/digests | C3, P1–P2, T2; absent HTML succeeds, mismatched selected bytes/Markdown fails, external receipt only |
| P11 gates/regulated guidance | A2, R1, D1; recorded business review is not Gate Spec/Go-Live or repository permission |

The proposed C0 error family for G1 approval must remain exact and distinct:
`SF2_PACKAGE_INVALID`, `SF2_REFERENCE_INVALID`, `SF2_PRIMARY_COVERAGE`,
`SF2_READINESS_BLOCKED`, `SF2_PROJECTION_MISMATCH`, `SF2_HTML_INVALID`,
`SF2_BASELINE_INVALID`, `SF2_BASELINE_CONFLICT`, `SF2_BASELINE_SHAPE`,
`SF2_PROFILE_REQUIRED`, `SF2_NAMING_INVALID`, `SF2_SIGNOFF_INVALID`,
`SF2_RECEIVER_ATTACHMENT` and
`SF2_EXPORT_INVALID`. Future samples may refer only to these.

| Input/effect | Required result |
|---|---|
| Absent optional baseline | Not yet reported; core/RP export remains usable |
| Unknown Tech Stack/readiness fact | To-confirm/gap where schema permits; blocks applicable signed-off hand-over, not invented data |
| Present malformed/unknown-schema/unknown-enum claim | Static validation error, no validated export or confident status fallback |
| Known historical revision report | Preserve as historical; cannot populate current revision/environment |
| Claimed mismatch/conflicting report/ambiguous ID | Refuse explicitly; never choose optimistic/last encountered value |
| Missing/duplicate PRIMARY or dangling/cyclic graph | Semantic refusal; contributor-only is not accountable coverage |
| Missing original sharing/financial authority | Preserve ancestry/refusal; no sanitising-away provenance or FinOps workaround |
| Unsupported bootstrap source/attachment | Named compatibility gap, no old/main/drop/rename fallback |
| Validation failure | Nonzero, no deliverable, unchanged inputs/prior good outputs |
| Late publication I/O/race | Nonzero, no success receipt; preserve caller files, report partial new target safely |
| Missing required tooling/receiver | Explicit environment/required-integration failure, not feature RED or passed mock |

## 6. Planning self-review and remaining blockers

- Coverage checked against all selected P1–P11 and all eight required child
  issues; user-optional bootstrap remains mandatory release implementation/
  acceptance. Partial-lane success cannot close the full request.
- Existing helper/CLI names are distinguished from proposed modules, fields,
  selectors and test-local adapters. C0/G1 and T1/G4 intentionally require
  human contract closure; no schema hashes, receiver pins or pass counts are
  invented. No implementation placeholders are offered as final code.
- Shared-file ownership and task order are serial at integration boundaries.
  No new generic helper/framework, cloud runtime or product dependency is
  assumed; prose work uses document checks, not fictional RED tests.
- Still blocked: C0/G0/G1 contract amendment approval and the exact spec/plan
  full-file SHA256 pair, current
  full-baseline result and parent traceability validation. Plan 0.3 itself is
  human-approved. Required
  SF2-T delivery/actual compatible new receiver validation additionally blocks
  full requested 2.0 completion/release recommendation, not independently
  approved template-independent coding.
  Finite 2.0 raster approval requires real measured inputs, not version bypass.
- #8 remains closed. Check harness-specific drift; the current host's protected
  legacy wording needs human reconciliation against that history, not an
  unconditional issue reopening or agent edit. Actual receiving-template
  operations, Cowork acceptance, merge/release and deployment remain human-owned.

This document is **not implemented**. This planning worker ran no validation
commands and claims no full-suite pass. The parent must compute the final C0
fingerprint after these edits, record exact validation results and ask the
person to approve that exact C0 revision/fingerprint before G1 closes or any
product worker starts.

Final mandatory commands, after all approved integration and generation.
Expect zero documentation errors and `ALL GATES PASSED` only after a real
successful run. Published-release reproduction not performed, skips or missing
strict tools must remain explicitly qualified; never relabel them a full pass.

```powershell
python tools/dev.py docs --strict
python tools/dev.py check
```
