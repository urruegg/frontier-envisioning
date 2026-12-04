# UX1 User Experience Foundation Implementation Plan


| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-03 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted planning from approved written specifications |
| Status | Plan and Task 0 baseline amendment approved in conversation; scoped execution authorised |
| Scope | UX1 #100 only; 1.12.0/P1 planning target; UX2-UX4 generators excluded |
| References | [Catalogue](README.md), [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [Epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [Idea](../ideas/2026-12-03-user-experience.md), [Approved UX1 specification](../specs/2026-12-03-user-experience-foundation-design.md), [Umbrella design](../specs/2026-12-03-user-experience-design.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md), [Draft PR #101](https://github.com/urruegg/frontier-envisioning/pull/101) |

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Scoped builder/renderer handoffs are available in this harness. Preserve the actual approval and amended baseline evidence below; no protected permission or independent human review is implied.

**Goal:** Add the optional evidence-linked UX model and a complete offline User Experience page for the four agreed experience families.

**Architecture:** Keep UX data in one optional, versioned model owned by the new skill. Validate and project it through the existing Blueprint build boundary; render specialised offline simulations through the existing renderer. Preserve the old core demo and generate a separate, explicitly selected UX test fixture.

**Tech Stack:** Python 3.11+ standard library, existing unittest/pytest runners, plain renderer JavaScript/CSS, node:test/happy-dom and Playwright. No React, Swift, MCP SDK, server or runtime dependency is introduced in UX1.

## Approval, current blocker and stop rule

The human approved the umbrella specification at `106912e` and the written
UX1 specification at `93b552d8d4b76691638c97396e27058f7930042b`.
The latter decision was `approve-ux1-and-plan`: **draft the implementation
plan; do not implement**. They selected 1.12.0, P1 and UX-owned role IDs.
That statement describes the original planning checkpoint. On 3 December at
18:09 +01:00, the human stated **"pr is approved you can proceed"**.
PR #101 was human-merged at `b6358605b47227dbfeb7a0aa2db00f96081d49c1`;
the plan content is unchanged from the reviewed `12a45ae` version. This is
actual conversational plan/execution approval, not a formal self-approval,
protected-label change or authority for the later generator slices.

Accountable owner: `@urruegg`. The approved plan's initial product designation
is **optional Preview**, without a financial acknowledgement gate. Teams
provider Preview remains separately visible.

The existing identity-kit preservation test fails before any UX product edit:

```powershell
python -m pytest -q tests\unit\test_cowork_identity.py::CoworkIdentity::test_original_and_consolidated_complete_kits_have_only_approved_script_delta -x
```

Actual result: `1 failed in 36.80s`;
`RasterProfileError: raster profile input catalog.html hash differs`.
The earlier shared-Python import collision was removed with isolated local
dependencies, but this mismatch remains. The second full gate was stopped
after reporting that failure; it is not a completed passing run.

**Do not bypass Task 0.** Its measured environment correction and explicit
human baseline amendment are recorded below. Do not change expected hashes, immutable
release records, version or test coverage to bypass the mismatch. A repair
outside UX1 needs separately agreed scope. Closed #8 and historical prose
do not themselves prove or disprove current governance readiness.

### Current Task 0 evidence and approved amendment

The original-kit comparison passes unchanged on Python 3.11.9, while the
earlier Python 3.14 run fails. Use the supported 3.11 environment, not a
modified hash/profile. The required local target passed 14 tests and 23
subtests. An actual full local attempt then passed 1,198 tests and 4,117
subtests, with 21 explicit skips, all 87 self-tests, package/demo/documentation
drift; its DOM stage failed seven existing UTF-8 parity checks. Explicit
process-local `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` fixed the Windows
stdin mismatch: all 28 cases in the affected DOM file pass unchanged.
That initial full attempt remains failed, not retrospectively green.

The human selected **`use-exact-tree-ci-baseline`**: accept #101's successful
complete L1/L2/IaC/CodeQL CI and the passing local target as the execution
baseline rather than duplicate the complete local baseline again. CI head
`7556dfd4efa5ba8217d58de867d962fd0f23218c` and merged main `b635860` have
the identical source tree `8e99b97a0e3da80bc7019bcc99040ffb71a0edc7`.
The observed local DOM mismatch and its passing environment-only correction
remain explicit additional evidence. Final full local L1 and browser gates
after implementation are still mandatory; this amendment does not waive them.

Main is protected with pull-request and required-status rules. #100's protected
readiness/approval labels are absent and have not been applied or inferred.
The owner's execution instruction, linked work package and amended measured
baseline govern this scope, not a fictitious label-field change.

For every command, use the isolated Python 3.11 environment, remove inherited
`PYTHONHOME` in that process, root `PYTHONPATH` at this worktree, and set
`PYTHONDONTWRITEBYTECODE=1`, `PYTHONNOUSERSITE=1`, `PYTHONUTF8=1`,
`PYTHONIOENCODING=utf-8`. No global environment configuration changes.

## File responsibilities and boundaries

Create these seven files in the new shipped skill: six extras besides
`SKILL.md`, comfortably below the real limit of twenty.

| File under `plugin/skills/frontier-user-experience/` | Responsibility |
|---|---|
| `SKILL.md` | Evidence, recommendation/selection, authoring, validation, build and truthful output procedure |
| `scripts/user_experience_lib.py` | Strict model validation, reference indexes, normalisation and deterministic draft seeding |
| `scripts/user_experience_projection.py` | Original-ancestry customer projection; no file writes |
| `scripts/seed_user_experience.py` | Read blueprint, write a new draft and report; never merge authored data implicitly |
| `scripts/apply_user_experience.py` | Validate/project a detached model into a detached blueprint and publish JSON/report safely |
| `references/user-experience-method.md` | Full field contract, host guidance, examples and limits |
| `examples/caldova-user-experience.json` | Synthetic, explicitly selected UX fixture tied to actual curated blueprint IDs |

No separate HTML template or second blueprint renderer. No generic UI
interpreter, code-export switch, SDK installation or hidden template archive.

Existing product integration:

- `plugin/skills/frontier-blueprint/scripts/build_blueprint.py`:
  validate present UX before normalisation; project its original ancestry
  before generic scrubbing; expose truthful counts/report results.
- `plugin/skills/frontier-blueprint/scripts/build_with_identity.py`:
  explicit `--user-experience` input, source/destination preflight, private
  staging, projection and final-file checks. Account for all output paths.
- `src/renderer/template.js`, `template.css`: conditional route, state and
  specialised previews. Use existing `h`, `icon`, evidence/drawer and
  focus-management mechanisms.
- `plugin/install/prepare_install.py`, `tools/fe_lib.py`,
  `tools/check_repo.py`, `tools/build_package.py`: bounded 1.12.0 inventory,
  proposed UX maturity and actual quote/cache/budget enforcement.
- `tools/selftest.py`, `tools/build_demo.py`, `tools/dev.py`,
  `tools/build_site.py`: explicit UX fixture and real gate wiring.
- Current user/engineering documentation and package descriptions; generated
  template/install inventory only through the sanctioned commands.

Tests:

- Create `tests/unit/test_user_experience.py`.
- Create `tests/pipeline/test_user_experience.py`.
- Create `tests/dom/user-experience.test.mjs`.
- Create `tests/e2e/user-experience.spec.mjs`.
- Extend existing distribution, installer, site and raster-profile tests only
  where their behaviour changes. Do not rewrite historical expectations.

## Task 0: establish an executable baseline

**Files:** no product edits. Record approved readiness in the linked sprint.

- [x] **0.1:** Obtain actual human approval of this completed plan, its
  optional Preview proposal and the chosen execution method. Verify readiness
  separately; never apply `status:ready` or `approved:*`.
- [x] **0.2:** Read current `AGENTS.md` and applicable plugin, renderer,
  Python-tools, documentation and any affected hosting instructions.
  Start a new `feat/100-user-experience` worktree from the agreed integration
  base; preserve this documentation branch and unrelated user changes.
- [x] **0.3:** Reproduce the named identity-kit failure under an isolated,
  pinned environment. Compare actual generated catalogue bytes with the
  recorded input profile and source provenance; do not assume the cause is
  line endings, Python version or a stale fixture. Stop for separate repair
  scope if necessary.
- [x] **0.4 — Actual human amendment:** Use the verified identical-tree
  complete CI and passing required local target as the execution baseline,
  with the environment-only DOM correction recorded above. The original
  full local baseline attempt remains failed, not reclassified. Do not
  repeat it as a new start gate; Task 8 still requires fresh complete local
  L1 and browser gates after implementation.
- [x] **0.5:** Check actual main, #100 and release/tag state read-only:

  ```powershell
  git --no-pager status --short
  gh issue view 100 --repo urruegg/frontier-envisioning --json state,labels
  gh release list --repo urruegg/frontier-envisioning --limit 20 --json tagName,isDraft,isPrerelease
  git ls-remote --tags origin refs/tags/v1.12.0
  ```

  Verify complete version-conflict discovery before a bump; paginate release
  metadata if needed. If 1.12.0 is occupied, stop for a reviewed target
  amendment, not an automatic different version.

## Task 1: model tests, then first plugin edit and model implementation

**Files:** new unit test; new skill scripts/reference/example; sanctioned
version changes; finite inventory/maturity consumers named above.

- [ ] **1.1:** In `tests/unit/test_user_experience.py`, use
  `tests.unit._util.load` to load the new script by path. Add a paired minimal
  synthetic blueprint/model fixture with `D1`, `AG1`, `UC1`, `E1` and role
  `UXR-1`; declare all of those records in the fixture, not as references to
  the curated demo. Include both public and internal parent evidence.
- [ ] **1.2:** Add these actual behavioural test cases before implementation:
  `test_binding_is_exact_unique_and_never_positional`,
  `test_selected_surfaces_and_actions_are_validated_without_input_mutation`,
  `test_seed_is_new_deterministic_draft_not_implicit_merge`.
  Exercise a renamed persona, duplicate persona, wrong blueprint, duplicate
  UX ID, cross-journey use case, unknown agent/evidence, invalid decision,
  change without confirmation and three primary chat actions as subtests.

  The core assertion pattern is:

  ```python
  original = copy.deepcopy(model)
  result = ux.normalise(model, blueprint, publish=True)
  self.assertEqual(model, original)
  self.assertEqual(result["roles"][0]["id"], "UXR-1")
  changed = copy.deepcopy(blueprint)
  changed["domains"][0]["personas"][0]["role"] = "Renamed role"
  with self.assertRaisesRegex(ux.UXError, "persona binding"):
      ux.normalise(model, changed, publish=True)
  ```

- [ ] **1.3:** Run:

  ```powershell
  python -m pytest -q tests\unit\test_user_experience.py -x
  ```

  Expected RED: missing new module/API, then genuine assertion failures for
  unimplemented validation. Record the failure; do not weaken the fixture.
- [ ] **1.4:** Before the first plugin edit, run the approved bump:

  ```powershell
  python tools\dev.py bump 1.12.0
  ```

  Preserve every historical release record. Do not hand-edit manifest
  versions or generated files. No product file is changed during planning.
- [ ] **1.5:** Implement these module APIs, keeping their responsibilities
  separate; all reject malformed typed data through `UXError(ValueError)`.
  The following declares the API contract, not working implementation stubs:

  ```python
  def normalise(model: dict, blueprint: dict, *, publish: bool) -> dict:
      """Return a detached canonical model; raise UXError on invalid input."""

  def seed_draft(blueprint: dict) -> dict:
      """Return a deterministic new draft; never assert actual user selection."""
  ```

  Follow UX1 specification section 3 exactly. Index journeys and use cases by
  their actual IDs and personas by exact `(journey_id, role)` pairs. Index
  agents from the existing normalised blueprint, including orchestrators.
  Reject ambiguous indexes rather than selecting the first match.
  Require real booleans, not truthy strings or integers. Validate complete
  record shape, enums, dates, source IDs, selection pairs and action counts.
  `publish=False` permits an explicitly incomplete seed with named gaps;
  `publish=True` requires at least one valid selected scenario.
- [ ] **1.6:** Seed from sourced persona goals/pains/help and existing
  references. Do not invent actions, permissions or selection decisions.
  Generate deterministic opaque UX IDs for new drafts; authored IDs remain
  the source of identity on subsequent validation. Do not add persona IDs
  to the core schema.
- [ ] **1.7:** Author the Caldova example against the actual normalised
  curated data. Include two scenarios, selected entries for all four surfaces,
  one sourced recommendation and an explicitly labelled hypothesis/gap.
  Fictional example selection is not evidence of a real person's approval.
- [ ] **1.8:** Add the new finite inventory entry without changing old sets:

  ```python
  RELEASE_SKILLS_1120 = RELEASE_SKILLS_1111 | frozenset({
      "skills/frontier-user-experience",
  })
  RETAINED_SOURCE_1120 = RETAINED_SOURCE_1111
  ```

  Add only `"1.12.0"` to `FINITE_SKILLS` with those two sets. Extend the
  existing quoted-metadata/cache/budget checks explicitly to
  `{"1.11.1", "1.12.0"}`; no wildcard future-version policy. If the proposed
  maturity is approved, add UX explicitly to the Preview/optional checks in
  `maturity_errors`, with `requires_preview_ack=False`. Never register FinOps.
- [ ] **1.9:** Run the model tests again: expected GREEN for every new case.
  Keep the code/model checkpoint and normal hooks; commit with a conventional
  message, `Refs #100` and the required Copilot co-author trailer. Do not
  claim final package/release reproduction at this intermediate checkpoint.

## Task 2: ancestry projection and safe model CLI

**Files:** `user_experience_projection.py`, the two new CLIs, the model unit
test and new pipeline test.

- [ ] **2.1:** Write
  `test_public_child_cannot_recover_private_role_or_persona_ancestry` and
  `test_projection_prunes_orphans_and_reports_all_withheld_without_ids`.
  Include unresolved citations and a public-looking child linked to an
  internal parent. Confirm surviving roles/scenarios/actions/selections have
  only surviving references, and original data is byte-identical.

  ```python
  projected = projection.project_customer(model, original_bp, public_bp)
  self.assertIsNone(projected)
  self.assertEqual(model, original_model)
  ```

  Here `original_model` is a deep copy made before the call; the fixture makes
  every selected scenario effectively restricted, so `None` is required.
- [ ] **2.2:** Run the combined file selector from Task 1; expected RED on
  missing projection API or ancestry assertions.
- [ ] **2.3:** Implement:

  ```python
  def project_customer(
      model: dict, original_blueprint: dict, projected_blueprint: dict
  ) -> dict | None:
      """Return detached surviving UX, or None when all selected UX is withheld."""
  ```

  Compute effective ancestry before deleting source metadata. Follow role
  bindings, scenario/business references and action/recommendation sources.
  Remove restricted/unresolved required entities, then prune the reference
  graph to a fixed point. Do not trust public child flags. Keep absence,
  malformed input and valid all-withheld results distinct.
- [ ] **2.4:** Write real CLI tests for invalid JSON, unavailable input,
  input/output overlap, existing-output preservation, deterministic output,
  fresh seed refusing overwrite and customer report privacy. Use temporary
  directories and call each CLI's `main(argv)` with captured output.
  A sentinel in the old output must survive every rejected build:

  ```python
  before = {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()}
  code = apply_cli.main([
      "--blueprint", str(blueprint_path),
      "--model", str(invalid_model_path),
      "--out-dir", str(output),
      "--audience", "internal",
  ])
  self.assertNotEqual(code, 0)
  self.assertEqual(
      {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()}, before
  )
  ```

- [ ] **2.5:** Implement these fixed CLI contracts; do not add force,
  execute, consent, live-mode or code-generator flags:

  ```powershell
  python plugin\skills\frontier-user-experience\scripts\seed_user_experience.py --blueprint blueprint.normalized.json --out user-experience.json
  python plugin\skills\frontier-user-experience\scripts\apply_user_experience.py --blueprint blueprint.normalized.json --model user-experience.json --out-dir ux-output --audience internal
  ```

  Seed writes a new authored draft. Apply writes `blueprint.json`,
  `user-experience.normalized.json` when retained, and `report.json`.
  Customer reports exclude withheld identifiers/private paths; successful
  all-withheld application reports `status=ok`, `ux_status=withheld`.
  Expected filesystem/JSON/validation exceptions report explicit JSON/stderr
  errors and a non-zero result. Unexpected programming errors propagate.
  Stage privately and reuse the existing safe-publication approach; validate
  all inputs/destinations before replacing prior good output.
- [ ] **2.6:** Run:

  ```powershell
  python -m pytest -q tests\unit\test_user_experience.py tests\pipeline\test_user_experience.py
  ```

  Expected GREEN. Commit the bounded model/CLI/privacy change with #100.

## Task 3: integrate with the existing Blueprint build boundary

**Files:** the two existing Blueprint build scripts; UX pipeline tests.

- [ ] **3.1:** Add actual-build regressions for absent UX, malformed embedded
  UX, requested-but-missing sibling skill, explicit UX application alongside
  identity/process/ordinary value, customer private-parent content and
  all-withheld customer UX. Test emitted HTML/data/report bytes and input
  immutability, not just a helper return.
- [ ] **3.2:** Run the unit/pipeline selector from Task 2: expected RED.
- [ ] **3.3:** Add one explicit wrapper input:

  ```python
  ap.add_argument(
      "--user-experience",
      help="explicit frontier-user-experience/1.0 model for the offline UX page",
  )
  ```

  Use the sibling-library loading convention already used for process.
  Requested/embedded UX with no installed validator raises a useful error;
  absence without a request preserves existing behaviour.
- [ ] **3.4:** Preserve the original UX block before normalisation or
  generic scrubbing can change it. Normalise a detached base blueprint
  without that block first, establishing its canonical journey/agent IDs;
  validate the complete UX model against that original normalised base.
  Never validate raw agent names as though they were canonical IDs.
  Before generic customer scrubbing, resolve original UX ancestry, then
  validate surviving bindings against the projected blueprint and reattach
  only a retained safe block. Keep process, finance and identity
  original-source handling intact.
- [ ] **3.5:** Account for `--user-experience` in the wrapper's input list,
  overlap checks, private staging and final customer-file validation.
  Do not copy the raw model into the outgoing directory. Include projected
  normalised UX/report paths in the final allowlisted output inventory.
  An error must abort the requested build, not add a note and continue.
- [ ] **3.6:** Run the same selectors: expected GREEN, then commit with #100.

## Task 4: conditional page and specialised previews

**Files:** renderer JS/CSS; `tests/dom/user-experience.test.mjs`.

- [ ] **4.1:** Add a DOM test loading actual built UX HTML through
  `openBlueprint(process.env.BLUEPRINT_UX_HTML)`. Assert route order,
  simulation/Preview notices, four selected surfaces, actual role/scenario
  changes and distinct phone/tablet layouts. Separately load the unchanged
  core fixture and assert no UX route.
- [ ] **4.2:** Build the explicit fixture using the new wrapper input:

  ```powershell
  python plugin\skills\frontier-blueprint\scripts\build_blueprint.py --data plugin\skills\frontier-blueprint\examples\caldova-blueprint.json --out build\ux-base.html --save-normalized build\ux-base.normalized.json
  python plugin\skills\frontier-blueprint\scripts\build_with_identity.py --data build\ux-base.normalized.json --user-experience plugin\skills\frontier-user-experience\examples\caldova-user-experience.json --out-dir build\demo-user-experience --html "Frontier Company Blueprint - Template (Caldova sample).html" --no-png
  $env:BLUEPRINT_UX_HTML = Join-Path (Get-Location) 'build\demo-user-experience\Frontier Company Blueprint - Template (Caldova sample).html'
  node --test tests\dom\user-experience.test.mjs
  ```

  Expected RED before renderer changes. The explicit `--no-png` fixture is
  development-only, not final PNG or release-reproduction acceptance.
- [ ] **4.3:** Add the route immediately after `identity`:

  ```javascript
  {id:"user-experience", label:"User Experience", part:"Design",
    need:function(){ return !!BP.user_experience; }},
  ```

  Present malformed data must already have failed Python validation.
  Add the corresponding `RENDER` entry and UX state fields; no new
  localStorage/approval store or external resources.
- [ ] **4.4:** Implement separate task-focused preview renderers for
  Copilot, Teams Preview, the role work queue and iPhone/iPad modes. Reuse
  `h` and existing evidence/drawer controls. Surface controls belong outside
  widgets; neither chat widget gets tabs, global navigation or its own prompt
  input. Long reviews expand contextually rather than overflowing inline.
- [ ] **4.5:** Make selectors keyboard-reachable and labelled; retain
  focus on the initiating selector after rerender. Use existing CSS tokens,
  light/dark patterns and locally scrollable layouts only where intended.
  Clear invalid selections rather than showing another role's content.
- [ ] **4.6:** Assemble and rerun:

  ```powershell
  python tools\dev.py template
  node --test tests\dom\user-experience.test.mjs
  ```

  Keep `BLUEPRINT_UX_HTML` set to Task 4.2's actual explicit wrapper output.
  Task 6 replaces this manual test preparation with runner wiring.
  Expected GREEN for the new route/previews and absence case. Commit source
  and generated template together.

## Task 5: simulated review states and interaction accessibility

**Files:** same renderer and DOM file; new browser test.

- [ ] **5.1:** Write the interaction test before handlers. Its core path:

  ```javascript
  await bp.go("#/user-experience");
  await bp.click(bp.doc.getElementById("ux-action-review"));
  assert.equal(bp.doc.getElementById("ux-simulated-outcome"), null);
  await bp.click(bp.doc.getElementById("ux-confirm-action"));
  assert.match(txt(bp.doc.getElementById("ux-simulated-outcome")), /simulated/i);
  await bp.click(bp.doc.getElementById("ux-reset"));
  assert.equal(bp.doc.getElementById("ux-simulated-outcome"), null);
  ```

  Define those DOM IDs in this task as the sole active action's controls.
  Add cancel, double activation, role/scenario/surface switch reset, and
  normal/loading/empty/error/denied cases. Assert no new approval storage and
  no tool/network invocation; inspect the actual rendered state.
- [ ] **5.2:** Run the new DOM file: expected RED.
- [ ] **5.3:** Implement a bounded local state transition for inspect,
  review, cancel, confirm and reset. Confirm is only available after review;
  non-normal demo states disable changes. A successful transition renders
  "Simulated outcome", never "Action completed" without that qualification.
  Error recovery returns to the normal simulation without retrying a service.
- [ ] **5.4:** Add Playwright checks against the real served UX fixture:
  keyboard traversal, confirmation focus/return, reset/switch, empty role,
  two primary chat actions, responsive phone/tablet and light/dark themes.
  Use axe as the existing accessibility tests do; do not bypass CSP.
  Assert primary content reflows at 320px with document width at most 321px.
  Attach actual screenshots at 1440px and 320px.
- [ ] **5.5:** Run the DOM selector again: expected GREEN. Run the new
  browser selector after Task 6's fixture/hosting wiring, then commit its
  actual passing interaction evidence. Do not claim browser success early.

## Task 6: explicit test fixtures and real quality-gate wiring

**Files:** `tools/build_demo.py`, `tools/dev.py`, `tools/build_site.py`,
`tools/selftest.py`, DOM helpers, new pipeline/browser tests and existing
site tests.

- [ ] **6.1:** Add a failing pipeline test building a distinct UX example
  directory while checking the core demo remains unchanged. Add a site test
  requiring a UX page's own actual script hashes and rejecting a missing UX
  fixture before replacing a good existing site.
- [ ] **6.2:** Add explicit `--user-experience <model>` to the demo builder,
  forwarding it to the existing wrapper. The default core demo stays UX-free.
  New fixture directory: `build/demo-user-experience`.
- [ ] **6.3:** In `tools/dev.py`, add `prepare_user_experience_fixture()`
  using that explicit model input. Pass its actual HTML as
  `BLUEPRINT_UX_HTML` to DOM/browser runners. In the DOM helper, expose
  `UX_HTML` using that environment variable with the new fixture path fallback;
  existing default/Preview/baseline helpers remain unchanged.
- [ ] **6.4:** Add optional `--ux-demo`/`ux_demo` to the site builder,
  following its explicit existing preview/baseline fixture pattern.
  It adds `blueprint-user-experience.html` only when supplied, with
  `csp_for(actual_html)`, not a copied hash or relaxed policy.
  `cmd_e2e` supplies it to the isolated test site; ordinary hosted site output
  is not silently expanded.
- [ ] **6.5:** Add installed-source self-tests that seed and validate UX,
  apply it to a copied blueprint, build HTML and check report/data/route.
  Repeat on the actual staged/installed skill tree without importing
  repository-only modules. Do not start a server inside Cowork.
- [ ] **6.6:** Run targeted pipeline, site, DOM and browser tests:

  ```powershell
  python -m pytest -q tests\unit\test_user_experience.py tests\pipeline\test_user_experience.py tests\unit\test_site.py
  python tools\dev.py template demo dom
  python tools\dev.py site e2e
  ```

  The final command runs the complete browser suite under the existing runner.
  For a bounded retry after a genuine failure, select only
  `tests/e2e/user-experience.spec.mjs` using the existing Playwright setup;
  record the first failure and never waive the final whole suite.

## Task 7: procedure, registration and directly dependent documentation

**Files:** new SKILL/method; existing Blueprint/orchestrator procedures;
package registration/descriptions, current READMEs/PRD/design/changelog;
distribution/installer tests.

- [ ] **7.1:** Write distribution regressions for exactly nine shipped
  1.12.0 skills, retained source-only FinOps, optional Preview UX metadata,
  actual source budget/cache refusal and installed-source equality.
  Preserve older version profiles and their immutable expectations.
- [ ] **7.2:** Run:

  ```powershell
  python -m pytest -q tests\unit\test_distribution.py tests\unit\test_cowork_install.py
  ```

  Expected RED for the new 1.12.0 contract before registration is complete.
- [ ] **7.3:** If the proposed designation was approved, use explicit quoted
  metadata for UX:

  ```yaml
  name: frontier-user-experience
  license: MIT
  metadata:
    category: productivity
    icon: Apps
    version: "1.12.0"
    plugin: frontier-envisioning
    maturity: preview
    optional: "true"
    requires_preview_ack: "false"
  ```

  Add a description below 900 UTF-16 units with positive UX requests and
  explicit negative routing to context, blueprint, identity, design, value
  and Factory. Describe the unavailable UX2-UX4 source projects honestly.
  Do not turn a quoted metadata field into business consent.
- [ ] **7.4:** Number the procedure: locate normalised context; seed;
  propose/confirm surfaces; author model/gaps; validate/apply; call the existing
  Blueprint wrapper with `--user-experience`; inspect outputs/customer
  projection; share only after actual review. Name every emitted file and
  error path. Link the schema and dated Microsoft sources in the method.
- [ ] **7.5:** Register `skills/frontier-user-experience` once, after existing
  siblings, and update product descriptions/current guidance. Explain the
  optional page and its simulations, not runnable app availability. Update
  the PRD requirements/development release decision, solution-design flow/B.9
  and CHANGELOG under 1.12.0; preserve historical release tables/evidence.
  Any necessary protected instruction/routing change is a human handoff,
  not part of this implementation.
- [ ] **7.6:** Run the targeted distribution/installer tests and:

  ```powershell
  python tools\dev.py package
  python tools\dev.py docs --strict
  ```

  Expected GREEN. Commit the sanctioned install inventory, not hand edits.

## Task 8: reproduce, review and hand off without release/deployment

- [ ] **8.1:** Demonstrate actual unchanged Identity inputs/output under the
  new version before considering any bounded new raster-profile mapping.
  If inputs legitimately differ, stop for a reviewed new profile with actual
  source/output proof. Never alias 1.12.0 to an old profile just to pass.
  Leave every existing fixture/digest and release record intact.
- [ ] **8.2:** Run two sequential clean UX builds with identical arguments
  and actual input/output paths. After the first, move only that test's
  declared generated output directory to a separate snapshot, making the
  original output path free for the second build. Compare every relative
  output path and byte, including reports; hash original inputs before/after.
  Repeat customer projection and all-withheld cases on the actual
  built/staged package. Do not compare different destination arguments and
  then normalise away differences or exclude arbitrary files.
- [ ] **8.3:** Run final commands on the frozen implementation head:

  ```powershell
  python tools\dev.py check
  python tools\dev.py site e2e
  python tools\dev.py docs --strict
  git --no-pager diff --check
  ```

  Required outcomes: complete `ALL GATES PASSED`, whole browser success,
  zero document errors and whitespace errors. Keep actual warnings/skips
  visible; a named required case cannot be replaced by a skip.
- [ ] **8.4:** Use the available Superpowers review skill for an actual
  bounded review. Fix confirmed findings test-first and rerun affected gates;
  do not call review metadata a formal GitHub approval.
- [ ] **8.5:** Open the implementation draft PR from its feature branch,
  preserve the repository PR template, link #100/idea/spec/plan/sprint and
  paste exact commands/results/full gate summary and actual screenshots.
  Keep #99's later generator slices open and distinct.
- [ ] **8.6:** Request maintainer sign-off against the reviewed head and
  passing checks. Actual Cowork discovery/save/routing acceptance is separate
  from local generation. No Copilot/Teams tenant, React build or SwiftUI
  acceptance is claimed by UX1. A person alone merges, approves, tags,
  releases, changes protected labels/settings or deploys.

## Coverage and execution handoff

| Specification acceptance | Tasks |
|---|---|
| UX1-01-03 model, bindings, selection and deterministic seed | 1-3, 6 |
| UX1-04 conditional route and old-data compatibility | 3-4 |
| UX1-05-08 selection, confirmation and four specialised simulations | 4-6 |
| UX1-09 source ancestry and all-withheld customer result | 2-3, 6, 8 |
| UX1-10 deterministic/preserved outputs | 1-3, 8 |
| UX1-11 offline, escaped data and no persisted approvals | 2-6 |
| UX1-12 keyboard, theme and measured reflow | 4-6 |
| UX1-13 installed source, budget and unavailable generator disclosure | 6-7 |
| UX1-14 actual RED/GREEN and final whole gates | 0-8 |

Self-review must check the specification coverage above, consistent field/API
names and complete file/command references before this plan is approved.
All checkboxes are deliberately unchecked; snippets and expected results are
instructions, not claims that code/tests exist or passed.

The actual plan approval and amended Task 0 baseline are recorded above.
Proceed through the scoped tasks with the available builder/renderer handoffs
and ordered reviews; this is a harness choice, not independent human approval
or new permission. Do not extend execution to UX2-UX4 or any human-only action.
