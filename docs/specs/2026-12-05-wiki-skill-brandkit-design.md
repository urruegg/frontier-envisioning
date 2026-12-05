# Solution wiki and skill identity reference design

| Field | Value |
|---|---|
| Version | 0.5 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted formalisation of the human-approved written proposal |
| Status | Approved implementation verified at 9d36b1c; human hand-off; no host, release or deployment approval implied |
| Scope | Public customer-neutral repository wiki and separate current-source nine-skill identity reference; confirmed 1.12.2 preparation, not publication |
| References | [Catalogue](README.md), [Issue #108](https://github.com/urruegg/frontier-envisioning/issues/108), [Idea](../ideas/2026-12-05-wiki-skill-brandkit.md), [Plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md), [SPRINT-016](../sprints/SPRINT-016-wiki-skill-brandkit.md), [Draft PR #109](https://github.com/urruegg/frontier-envisioning/pull/109), [Actual design approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629), [PRD](../prd.md), [Solution design](../solution-design.md), [ADR catalogue](../adr/README.md) |

## 1. Goal, authority and actual approval

Give readers a detailed, navigable explanation of the delivered solution and
one recognisable, provenance-backed illustration per registered skill.
Formalise the approved recommendation; do not design a new corporate identity
or enlarge runtime scope. `@urruegg` is the accountable owner.

The human approved the written
[proposal](../ideas/2026-12-05-wiki-skill-brandkit.md) at
`4d9ae3e2b5e001056e7fea1b55d9351b1b19420d` at
**2026-12-05T07:52:42+01:00**:
**“I approve the design and you can proceed to implement it sub agent driven”.**
The [real issue comment](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629)
records design approval, subagent choice and the explicit **1.12.2** target.
This is genuine execution intent, not approval of the subsequently written
detailed plan. Present this formalisation and the exact plan to the human;
require explicit plan approval and readiness evidence before delegation.
Draft PR #109 and earlier pending-design text are dated intake evidence,
not approval. No Ready/approval label application is inferred.

The later human **explicit written-plan approval**, received at
**2026-12-05T09:09:53+01:00**, resolves that original planning blocker.
The [actual execution receipt](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7434701485)
references the formal specification and plan at
`714a20c46b23c799cf2ff321a1678a5ad1546f99`, plan SHA256
`effc9ea34471fb32be621062a498db431953fb92ae329600fa5f60c4193a2b74`.
Subagent-driven execution proceeds against that bounded plan; the receipt
is not a formal GitHub review, a label change or release/deployment approval.

Requirements, release position and decisions remain owned by
[PRD](../prd.md), [A.12](../prd.md#a12-release-plan) and
[A.13](../prd.md#a13-open-decisions). Architecture and verification remain in
[solution design](../solution-design.md) and
[B.9](../solution-design.md#b9-quality-and-testing).
[ADR-0017](../adr/0017-repository-layout.md),
[ADR-0018](../adr/0018-quality-gates-and-release-reproduction.md),
[ADR-0019](../adr/0019-versioning-and-releases.md),
[ADR-0031](../adr/0031-release-assets-as-evidence.md) and
[ADR-0032](../adr/0032-offline-agent-factory-handover.md) supply engineering
rationale; their Proposed statuses are not promoted by this work.

## 2. Baseline, alternatives and selected scope

Human-merged main `a1479f5792877ed06ebbe69d50797b026b69caa2` already contains
UX GA. Current source **1.12.1** registers exactly nine skills: eight GA,
including optional UX, and optional Preview Factory. Ten source skill folders
include unregistered/uninstalled FinOps. Latest published **1.12.0** retains
its original UX Preview metadata and immutable assets. Product designation,
source candidate, publication, provider availability and actual host acceptance
must be explained separately.

The parent's refreshed checkpoint reports
[CI 47490666421](https://github.com/urruegg/frontier-envisioning/actions/runs/47490666421)
**SUCCESS** on the proposal head: 1,267 tests / 4,520 subtests, 12 skips,
219 DOM and 78 browser tests. The parent-owned native
`wikikit-intake-baseline` has now completed **exit 0**; actual
`python tools/dev.py check` ended **ALL GATES PASSED**: 1,257 passed /
4,513 subtests, 22 skips and 219 DOM tests. No command remains running;
there is no baseline wait/restart prerequisite before a later approved bump.
Both results cover the unchanged product/proposal baseline, not new
wiki/brandkit acceptance or final verification of the revised planning tree.
Exact plan approval remains pending; the parent retains the run/log evidence.

| Approach | Trade-off | Decision |
|---|---|---|
| Repository-first `docs/wiki` plus separate reference brandkit | Versioned normal PR review, local navigation and source/licence checks; does not depend on the Wiki tab | Recommended and human-approved |
| Mirror reviewed source to GitHub Wiki | Familiar Wiki tab, but adds synchronisation and a human publication dependency | Optional future handoff only; no exporter or direct Wiki push in this slice |
| Wiki-only or historical-repack-only | Competing/unversioned authority or incomplete and older Identity source | Rejected |

The supplied Downloads folder is a historical **1.11.0 Identity Cowork
repack**, not a new Frontier brandkit: 21 incoming/current files,
18 byte-identical, no missing files. Only `SKILL.md`,
`kit/scripts/identity_docs.py` and `references/identity-method.md` differ.
Do not import those older files, execute `tools/repack_identity_skill.py`,
replace newer privacy/producer logic or treat the repack README's
licence/acceptance assertions as current permission or host acceptance.
Use only current trusted repository glyphs/metadata for illustrations.

### Non-goals

No new palette, font policy or corporate logo; no Microsoft product logos
representing Frontier; no Caldova palette relabelled corporate-approved.
No native custom-icon loader, SDK, MCP/React/SwiftUI app, provider/host GA,
Entra provisioning, live actions, deployment, tenant acceptance, publication,
wiki settings, permissions, hooks or workflow changes. No FinOps registration,
new finance engine, default UX/Factory invocation or renderer change.
Default core gallery/site remains core-only. No internal analysis, raw
transcript, real customer content or privately classified material enters
the public technical wiki; public repository visibility is not clearance.

## 3. Wiki behaviour and information architecture

Readers enter from root `README.md` and `docs/README.md` into
`docs/wiki/README.md`. Each page has six-field metadata immediately after H1,
an outcome-first introduction, back/catalogue links and source references.
The wiki organises procedures into actionable journeys, not copied READMEs
or duplicated policy/history. It distinguishes repository commands from
installed sibling-skill commands and actual authorised host tools.

| Page under `docs/wiki/` | Required useful content |
|---|---|
| `README.md` | Navigation to all guide pages, the nine-skill catalogue, separate brandkit and authoritative PRD/design/ADRs |
| `overview.md` | Who uses the solution, outcomes, core-first method, nine registered/eight GA inventory and current-source versus published version |
| `installation.md` | Immutable published 1.12.0 download versus future 1.12.2 candidate; exact-version package/staging preflight, all-skill saves and installed equality; sync and fresh-chat health remain real host checks |
| `method.md` | Frame → discovery → hypothesis → workshop → consolidation → design/identity → requested optional handover; concrete inputs, outputs, review seams, missing evidence and next action |
| `architecture-data.md` | Plugin versus repository tools/renderer/site; context/prompt/harness/agent boundaries, canonical data, evidence/visibility, detached audience projection, stable IDs and offline file flow |
| `ux-identity.md` | Synthetic Caldova identity review and explicitly requested UX walkthrough; one UX input source, fresh output destinations, withheld outcomes, local simulation confirmation/reset and separate sharing review |
| `engineering.md` | Existing Python/Node tooling, stdlib/offline plugin, generated outputs, RED/GREEN, L0/L1/L2, version bump and exact-package proof; human release/deployment handoffs, not instructions to bypass controls |
| `troubleshooting.md` | Symptom → evidence/check → bounded fix → stop/escalate: missing siblings, invalid inputs, withheld content, no glyph/licence proof, staging/hash/budget failures, unavailable FinOps, UX source conflicts and raster mismatch |
| `skills/README.md` | Exactly nine registered skills; routing, maturity/optionality, native metadata versus reference illustration; source-only FinOps excluded explicitly |
| `skills/frontier-envisioning.md` | End-to-end engagement/phase orchestration, existing artefacts and gaps, host-dependent retrieval, gates and next actions; single-step requests route elsewhere |
| `skills/frontier-context-discovery.md` | Explicit engagement scope, date window and authorised retrieval; transcript parsing, cited context validation/rendering; no generic Work IQ capture or access assumption |
| `skills/frontier-blueprint.md` | Seed/edit/build/merge/project; four parts and requested views; current Identity sibling, value and ontology inputs; customer projection and output inspection, not clearance |
| `skills/frontier-solution-design.md` | Validated blueprint to canonical-ID PRD/design/ADRs/readiness; exact scaffold flags, evidence completion and unresolved decisions; Markdown scaffold is not a full ZIP or live repo |
| `skills/frontier-agent-identity.md` | Customer-brand evidence → seed → actual naming/colour review → kit validation/stamping; dimensions and environment-neutral technical names; customer kit is not this skill reference brandkit or Entra |
| `skills/frontier-value-case.md` | Evidence/owned ranges, seed and calculate/apply/feedback; `cost_basis`, supported benefit-only output and unavailable net returns; missing costs never zero, no FinOps required |
| `skills/frontier-process.md` | Optional blueprint-based ontology/CDM/data-product design, exact seed/build flags, strict handoff refusal and local Turtle/Markdown outputs; proposed mappings/SAP gaps/Fabric Preview, no tenant creation |
| `skills/frontier-agent-factory.md` | Explicit full starter-ZIP request, verified acquisition/pin, reviewed originals and contract, offline export; bounded ZIP limits, unsupported-file errors and receiving review, no auto-scaffold/code/deploy |
| `skills/frontier-user-experience.md` | Optional GA offline UX1, exact persona/agent ancestry, draft/recommend/select/apply/build, retained/withheld reports, empty/denied/reset/confirmation; future apps and Teams host Preview stay separate |

Every dedicated skill page includes: purpose and routing/non-routing examples,
inputs with schema/path/source and required versus optional distinctions,
ordered commands or host steps and expected outputs, a meaningful synthetic
Caldova example, review decisions, actionable failure guidance and limits.
Do not fake a CLI for the orchestrator or host-only retrieval. Where a
command consumes authored inputs, show how the reader obtains/reviews them;
synthetic selected UX and Factory receipts are not actual approvals.
Inventory/catalogue/overview/value guidance must explicitly exclude
source-only FinOps. Other skill pages describe their own actual limits;
no blanket FinOps sentence or unrelated static wording test is required.

## 4. Separate skill reference and explicit glyph selection

Outputs live only under `docs/brandkit/`: `README.md`, `manifest.json`,
`fluent-license.txt`, `assets/README.md`, and
`assets/<registered-skill>.svg` / `.png` for each row below.
The catalogue shows each pair with the skill name and alt text, explains
its function, native icon and illustrative glyph, and links source/licence
evidence. Assets are reference illustrations, not a corporate brand system
or installation payload.

All selected glyphs have `source: "fluent"` and non-empty filled path data
in the current
[glyph library](../../plugin/skills/frontier-agent-identity/kit/scripts/glyphs/glyphs.json).
Use filled style on a **192 × 192 white reference tile with a black glyph**,
24-unit source grid centred at 48 px and scaled by four (96-unit glyph area).
Black/white are neutral reference presentation, not an approved palette.
Do not include a wordmark, customer defaults, logo, environment band or
Microsoft product-logo asset.

| Registered skill | Native `metadata.icon` (unchanged) | Documentation glyph key | Why / difference |
|---|---|---|---|
| `frontier-envisioning` | `Rocket` | `rocket` | Start/orchestrate; same concept |
| `frontier-context-discovery` | `DocumentSearch` | `database-search` | Cited information lookup; native key has no equivalent in this vendored subset |
| `frontier-blueprint` | `Organization` | `organization` | Organisation model; same concept |
| `frontier-solution-design` | `BranchFork` | `plug-connected` | Architecture/interface decisions; illustrative, not native BranchFork |
| `frontier-agent-identity` | `PaintBrush` | `contact-card` | Identity profile/card; illustrative, not native PaintBrush |
| `frontier-value-case` | `DataTrending` | `data-trending` | Value/trends; same concept |
| `frontier-process` | `DataUsage` | `task-list-ltr` | Process steps; illustrative, not native DataUsage |
| `frontier-agent-factory` | `Box` | `bot-add` | Agent starter handover; avoids the subset's Frontier-original `box` |
| `frontier-user-experience` | `DesignIdeas` | `person-chat` | Role/conversation experience; illustrative, not native DesignIdeas |

FinOps `Money` is **not shipped** and receives no asset/catalogue skill page.
Nine distinct keys and distinct actual SVG/PNG bytes are required. The
semantic mapping is explicit, never a generic unknown/missing-glyph fallback.
Exported illustrations do not demonstrate native custom runtime icon loading.

### Licence and render research

The current glyph JSON declares `agent-glyphs/1.0`, `viewBox: 24`,
Microsoft Fluent UI System Icons, **MIT**, and retrieval through Iconify
on **28 October 2026**. It separately declares Frontier-original glyphs;
this selection uses none of those. Current
[third-party notices](../../plugin/THIRD-PARTY-NOTICES.md#fluent-ui-system-icons)
and the
[Identity method](../../plugin/skills/frontier-agent-identity/references/identity-method.md#5-icons)
corroborate the Fluent attribution. The upstream
[actual licence](https://github.com/microsoft/fluentui-system-icons/blob/main/LICENSE)
was read on 5 December 2026 from its
[raw text](https://raw.githubusercontent.com/microsoft/fluentui-system-icons/refs/heads/main/LICENSE):
MIT License, **Copyright (c) 2020 Microsoft Corporation**, copyright and
permission notice retention required. Retain that complete notice in the
reference output; a URL/SPDX label alone is not the notice.
No new online glyph acquisition or execution is needed.

Current
[identity_lib.py](../../plugin/skills/frontier-agent-identity/kit/scripts/identity_lib.py)
`glyph()` raises `KeyError` on missing keys; `glyph_svg()` uses filled/regular
Fluent path arrays, and `glyph_coverage()` delegates to stdlib
[raster.py](../../plugin/skills/frontier-agent-identity/kit/scripts/raster.py)
`flatten`, `fill_coverage`, `Canvas.blend` and `Canvas.png`.
Use the unchanged raster helpers for new reference PNGs. Do not route through
`identity_visuals.Doc.logo()` (customer palette/logo/wordmark logic) or replace
the existing customer-kit producer. Existing Node/Playwright can inspect
images; no new runtime/converter dependency or plugin file is needed.

## 5. Data, provenance and failure contract

Blueprint remains **`frontier-blueprint/1.0`**. UX remains
**`frontier-user-experience/1.0`**; existing context/identity/value/process/
Factory schemas and producer defaults are unchanged.
The repository-only manifest uses **`frontier-skill-brandkit/1.0`** with:

- `version`: exact current source product version, ultimately `1.12.2`;
  source baseline revision and dated licence observation are evidence,
  not claims of publication/acceptance.
- `sources`: repository-relative glyph library, unchanged renderer helper,
  shared `tools/fe_lib.py` metadata/hash/module helper,
  native skill files and retained licence with SHA256 over actual bytes;
  upstream source/licence URLs, copyright and retrieval date.
- `skills`: exactly nine records with `name`, `native_icon`, `glyph`,
  `maturity`, typed `optional`, `requires_preview_ack`, source-file paths
  and SVG/PNG `path`/`sha256`/`bytes`.
- Fixed style/dimensions/grid/fill/background and renderer method;
  documentation illustration versus native metadata explicitly separate.

Producer/checker validate before output: exact registered names, unique glyphs,
typed metadata, known Fluent source and retained MIT notice, exact style/grid,
non-empty legal numeric SVG path data and all required files.
Reuse `tools/fe_lib.py` for frontmatter, raw quote checks, typed maturity
fields/validation, SHA256 and module loading. Only native `metadata.icon`
needs one explicitly validated extraction because the shared parser omits it.
Guard invalid data with contextual `ValueError`; expected CLI failures have
safe diagnostics. Do not catch `KeyError`/`TypeError` to hide code defects.
Allow only the generated root/title/rect/group/path SVG structure; no script,
event attribute, external link/image, stylesheet, URL or entity/doctype.
PNG must be the actual safe 192 × 192 render, not a renamed or header-only
file. Check bounded file size, full decoded pixels via browser proof,
distinct pixels and exact trusted reproduction/hashes.
Manifest rejects unknown/extra/missing skill, source, licence or asset;
traversal, symlinks/reparse entries and stale/tampered hashes fail.
Build into a new output directory after all inputs validate. On any error,
return nonzero and retain existing outputs and all source bytes. No success
receipt or substitute icon. The checker never rewrites files to force a pass.

## 6. Version, affected files and preserved boundaries

**Plugin version bump is required in the approved implementation**, because
the human requested candidate **1.12.2** and the finite installer/version
boundary changes. Do not bump during planning. After explicit plan approval,
run `python tools/dev.py bump 1.12.2` **before any plugin edits**.
Do not add a release date, change archive dates unnecessarily or create tags.

| Area | Exact affected paths / permitted change |
|---|---|
| Planning only now | This spec, linked plan/idea, their three catalogues and SPRINT-016/sprint catalogue |
| Wiki/reference implementation | Named `docs/wiki` and `docs/brandkit` files; root/docs entry points; `tools/skill_brandkit.py`, `tests/unit/test_skill_brandkit.py`, `tests/unit/test_wiki_108.py`, `tests/e2e/brandkit.spec.mjs` |
| Candidate finite boundary | `tools/fe_lib.py`, `tools/check_repo.py`, `tools/build_package.py`, `tools/build_release.py` notice mapping, `plugin/install/prepare_install.py`; named `tests/unit/test_candidate_1122.py` and existing synthetic fixture/current finite-version selectors named in the plan |
| Raster proof | New `tests/fixtures/caldova-raster-1.12.2-inputs.json` only via complete measured PowerShell/stdin Python recipe; explicit manual `tools/demo_raster.py` patches after proof; new `tests/unit/test_demo_raster_1122.py` subclass inherits existing mutation/future-version tests; retain every old fixture and pin |
| Sanctioned bump/generated inventory | `plugin/.claude-plugin/plugin.json`, `plugin/package/manifest.json`, all ten `plugin/skills/*/SKILL.md` version lines, `plugin/skills/frontier-blueprint/scripts/build_blueprint.py` version constant, `plugin/README.md`, `CHANGELOG.md`, generated `plugin/install/plugin-install.json` |
| Current authority/guidance | Add dated #108 candidate requirements/A.12/A.13 and architecture/B.9 checkpoints in `docs/prd.md`, `docs/solution-design.md`; accurate root/docs/plugin candidate links, no history rewrite |
| Generated core documentation, only when version drift requires it | `docs/demo/caldova-blueprint.html`, `docs/demo/manifest.json`, `docs/images/caldova/*.png` via existing `docs-demo`; optional UX existing evidence stays version-qualified |

Do not modify `src/renderer`, site source, customer identity producer/defaults,
rates, package logos, `releases/**`, licence/control files, workflows or hooks.
The builder handles checkers/version/reference generation; docs-agent handles
wiki prose; parent owns integration/authority prose, gates and human review.
These are proposed disjoint future workers, not agents launched by planning.

Add only exact **1.12.2** GA/install/quoted-metadata/recursive-budget profiles:
nine names, UX optional GA/no acknowledgement, Factory optional Preview/no
cost gate, FinOps unregistered/source-only. No broad `>=1.12.1`, future-version
GA inheritance or budget exception. Historical 1.12.0 remains UX Preview.
Only after measuring all **205 generated Identity inputs** against 1.12.1
and verifying all **223 old raster assets**, add a separate explicitly named
1.12.2 replay profile. Its two existing override paths stay
`catalog.html` / `scripts/identity_docs.py`; unchanged inputs are not new
producer work. A mismatch blocks, never changes historical pins.
The old profile SHA256 is
`22fb96f0120a64314075b75ebc94cef871422a6ad0c0988f6d6360814ddbb9bb`;
the parent's read-only version-field calculation yields prospective digest
`baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea`.
That calculation is **not parity evidence**. Runtime recipes must verify
every actual input/old asset before writing only the new JSON fixture or
adding a literal pin. No new source-rewriting utility is needed.
Existing selftest/Factory package tests plus parent repeat-build/all-source/
extracted preflight recipes prove preserved behaviour; do not add an
expensive duplicate generic package/customer-repeat test.

## 7. Customer-neutral examples and documentation

Use the existing synthetic **Caldova Industrial AG** blueprint, identity
config/palette, ordinary value, ontology and selected UX fixture. Examples
must say fictitious/proposal/simulation as applicable. Use role titles,
synthetic evidence IDs and `caldova.example`; no real customer names or
private paths in the plan/wiki/manifests. Caldova colours remain fictitious
customer examples, not approved Frontier corporate colours.

Update wiki/brandkit catalogues, root/docs entry points, candidate plugin
guide/changelog and dated PRD/design references. Preserve old releases,
historical approvals/results and local links. Link current authorities rather
than copying their full histories, internal analysis or Proposed policy.
The parent's live `gh` check verifies
[#8](https://github.com/urruegg/frontier-envisioning/issues/8) **CLOSED at
2026-11-28T09:46:48Z**. Protected instructions still name legacy session-start
routing; closure does not prove migration. Human verification/reconciliation
remains separate and protected; no hook changes belong to this slice.

## 8. Acceptance and verification

| Acceptance | Testable outcome | Verification in linked plan |
|---|---|---|
| AC-W108-01 | Nine dedicated registered-skill pages, seven guide pages and two wiki catalogues; all reachable from both entry points | Wiki inventory/source/section tests and strict docs |
| AC-W108-02 | Each skill has actionable inputs, outputs, steps/commands, Caldova example, review/failure guidance and maturity/limits; no duplicated README or invented CLI | Source/command checks and parent page-by-page review |
| AC-W108-03 | Public technical/neutral content only; PRD/design/ADRs retain authority; no internal/real engagement copy or runtime/permission claim | Neutrality, prose/source review, strict docs and final L1 |
| AC-W108-04 | Nine distinct safe 192px SVG/PNG pairs, exact native/documentation mapping, catalogue and complete licence/provenance manifest | Producer/checker mutation tests; image test written/run before generation for genuine missing-output RED, then decode/pixel GREEN and repeat output equality |
| AC-W108-05 | Customer Identity producer/defaults, glyph/helper inputs, privacy and native icon metadata intact; brandkit outside plugin and unchanged 20-extra-file budget | Baseline byte proof (version-only exceptions), source hashes and package inventory/budget mutation tests |
| AC-W108-06 | Confirmed 1.12.2 exact finite candidate keeps eight GA/UX optional, Factory Preview, FinOps absent; old 1.12.0 Preview retained | Candidate/installer/maturity/raw-quote/budget RED/GREEN and extracted-package preflight |
| AC-W108-07 | Measured 205-input/223-asset parity precedes named raster profile; all old pins/releases intact; unknown future replay refused | Measurement, raster mutation/release-authority tests and old-record diff proof |
| AC-W108-08 | Final actual L1/L2/docs/diff, source/licence/image proof, repeated exact packages and extracted current-source equality recorded against reviewed head | Parent final integration tasks; human approval/install/publication remain separate |

## 9. Risks and stop conditions

Stale current/published wording can imply an unavailable download; distinguish
all versions. Semantic illustration mappings can be mistaken for runtime
icons; label both explicitly. Unknown licence/path data or provenance fails
closed. A metadata parser shortcut must not relax typed booleans or source
budget controls. Full output equality must not normalise away privacy or
source differences. Documentation assets must not enter plugin ZIPs.
Browser captures prove pixels/interaction, not human accessibility or tenant
acceptance. Native #102 parity requires isolated **Python 3.11**, not global
3.14; no bytecode writes into source.

No unresolved new product/brand decision is required for this approved
bounded reference design. Exact plan approval is recorded in the execution
receipt above; measurement and final verification remain real gates. If a requested different logo/palette, missing
Those gates are now recorded against the frozen implementation in the
[sprint closeout](../sprints/SPRINT-016-wiki-skill-brandkit.md#implementation-and-verification-closeout):
all eight work-item acceptance criteria are met. This does not publish the
candidate or approve its actual Cowork installation. If a requested different logo/palette, missing
licence or failed input parity appears, stop the affected slice and ask the
human rather than widen scope. Planning is not implementation, release or
permission to alter protected controls.
