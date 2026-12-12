# Frontier Envisioning — Solution Design

| Field | Value |
|---|---|
| Version | 1.23 |
| Date | 2026-12-12 |
| Author | Urs Rüegg (original product document); Copilot (AI-assisted split, accessibility maintenance, selective intake, 1.9.1 prose and 1.9.2 candidate notes); AI assistant (1.10.0 candidate prose preparation); Copilot SDK (verification evidence); Copilot (AI-assisted #61 process correction prose); AI assistant (AI-assisted #70 release evidence guidance); Copilot (AI-assisted #78 Factory candidate prose); Copilot (AI-assisted #81 distribution/routing prose); AI assistant (AI-assisted #95 compatibility checkpoint) |
| Status | Published 1.13.0 remains immutable; unreleased 2.0.0 Software Factory architecture is locally implemented/reviewed with T/D3 blockers |
| Scope | Package-first Software Factory flow and verification plus historical UX/Workspace, wiki and release architecture |
| References | [Product requirements](prd.md), [Product context](prd.md#product-context-and-provenance), [Docs](README.md), [D2 plan](plans/2026-11-09-documentation-foundation-plan.md), [Layout amendment](specs/2026-11-10-documentation-layout-design.md), [1.7 intake plan](plans/2026-11-10-handover-1.7-intake-plan.md), [SPRINT-004](sprints/SPRINT-004-handover-1.9-preview-finops.md), [Issue #33](https://github.com/urruegg/frontier-envisioning/issues/33), [SPRINT-006](sprints/SPRINT-006-version-1.9.2.md), [Baseline spec](specs/2026-11-12-agent-finops-baseline-design.md), [SPRINT-007](sprints/SPRINT-007-agent-finops-baseline.md), [Correction spec](specs/2026-11-17-process-governance-sap-grounding-design.md), [Correction plan](plans/2026-11-17-process-governance-sap-grounding-plan.md), [SPRINT-011](sprints/SPRINT-011-process-grounding-and-optional-systems.md), [Prose #61](https://github.com/urruegg/frontier-envisioning/issues/61), [Release evidence spec](specs/2026-11-24-release-evidence-simplification-design.md), [Human adoption handover](engineering/release-evidence-adoption.md) |

## 2.0.0 Software Factory package-first flow

The unreleased 2.0.0 candidate separates four authorities:

```text
reviewed Envisioning RP --> offline RP JSON + Markdown + external receipt
             |
             +--> explicit legacy migration --> new unsigned draft RP

independent engineering evidence --> exact Capability Baseline
                                           |
RP package set + optional baseline --------+--> read-only Blueprint board

repository bootstrap --> FACTORY_BOOTSTRAP_UNAVAILABLE
```

The RP validates exact identity/revision, authored source bindings, WBS graph,
PRIMARY coverage, readiness, naming profile and optional immutable business
sign-off. Export revalidates attachments, source lineage and sharing approval
before failure-safe publication into fresh destinations. It performs no network,
repository or issue operation.

Capability Baseline is a separate `frontier-capability-baseline/1.0` contract.
It binds exact RP revision, canonical subsystem and optional Work Package to an
environment, phase, status, evidence, source/version and `as_of`. Duplicate
conflict keys fail; historical reports do not become current; absent baseline
projects `not-yet-reported`; freshness is not inferred.

The optional `frontier-software-factory-view/1.0` Blueprint block projects the
selected RP and baseline into a read-only board. Workshop notes and feedback
exports cannot mutate canonical delivery evidence. One naming profile is used
by identity, RP export and Blueprint-generated text.

C0-C3/N1-N3/A1-A2/P1-P3/B1-B2/R1-R2/D1-D2 are complete in the local
reviewed branch. T1/T2 still require the actual renamed receiving repository,
compatible pin and executed validator. Bootstrap therefore remains an explicit
pre-I/O refusal. D3 awaits integrated validation and merge handoff.

## 1.12.0 User Experience flow

### 1.13.0 Control-plane and Workspace candidate

*Current design maintenance: AI assistant, AI-assisted, 5 December 2026;
original authorship, UX1 model and historical identifiers retained.*

The approved [CP13 specification](specs/2026-12-05-control-plane-ux-design.md)
and [WS13 specification](specs/2026-12-05-frontier-workspace-design.md), exact
unchanged [plan 0.3](plans/2026-12-05-control-plane-workspace-1130-plan.md) and
[SPRINT-017](sprints/SPRINT-017-control-plane-workspace.md) govern this
approved 1.13.0 development record, now published on 6 December 2026.
Actual PR #113 `aeb4098` approval/readiness at
14:14:36 +01:00 binds plan SHA256
`f1a0f36b1e3ca0b54a6dd0a1ed3ef8a4a324d4ce3b0f4a3050546ceb945d2a39`;
it is not formal self-approval or release authority.

Reuse existing Blueprint/UX schemas and HTML renderer, not React/SwiftUI or
host SDKs. Desktop has full header/footer, one app-header role selector,
named compact navigation, source-led main and initially collapsed context/
actions/local assistant. EN/DE affects chrome only with authored-language
notice. Phone uses main-first cards/sheets; tablet adaptive sidebar/split/
inspector, not five mobile columns. Local prompts are model-backed or
offline-unavailable. Protected review token/global drawer guard, separate
confirmation, cancellation/reset and no-network/storage boundaries remain.
Copilot/Teams stay compact task widgets with 3 December host facts/Teams Preview;
5 December Fluent/Apple sources do not refresh those host profiles.

Workspace stdlib plan/check consumes explicit identity, dates, raw hashes,
three project areas and complete recursive pages/permissions. Unknown means
null assessed counts, never absence. Preserve source spellings/order/
classification/README, outcome topology, unknown root/nested provenance and
existing link. Internal twins are not the private engine reference/record.
Publish six internal review files and a whole merged record to separate
fresh private targets, report last. No create/share/member/labels, owner/
consent inference, finance or network occurs. Four-place shared identifier
hand-off is conditional human planning, not forced rename or an API.

| Flow label | Design and verification seam |
|---|---|
| CP13-01 | Full content-box header/footer; desktop nav/main/right order and initial collapse; measured geometry/toggle/reflow. |
| CP13-02 | One live role selector and stable authored scenario ancestry; changed/empty role regressions and source-led evidence/gaps. |
| CP13-03 | Named compact buttons/tooltips/focus; EN/DE notice preserves authored text; existing validated logo or synthetic mark only. |
| CP13-04 | Connected role/scenario/surface/device review token plus open global drawer; separate-confirm/cancel/reset and stale activation tests. |
| CP13-05 | User-opened local model prompts/offline-unavailable; synthetic states and request/storage guards. |
| CP13-06 | Distinct adaptive HTML phone/tablet; 320px/doubled-font/44px/sheets/focus/axe geometry with manual gaps. |
| CP13-07 | Compact widgets and dated Teams Preview, no nested shell/chat; old no-UX/widget regressions retained. |
| CP13-08 | Trusted source/template generation, actual captures/docs, final whole native L1 then L2/package/CI evidence; focused proof is not completion. |
| WS13-01 | Typed offline explicit API/CLI, no inferred dates/hash/identity; deterministic new-target bytes. |
| WS13-02 | Identity/root/area/hash/freshness/path/alias/link/overlap validation before publication, refusal/input-preservation probes. |
| WS13-03 | Deep detached merge and ordered area/index references preserve sources/README/classification/provenance/link; private engine isolation. |
| WS13-04 | Complete pages/permissions required for assessed counts; unknown/null/no-write CLI results. |
| WS13-05 | Unresolved owner review, explicit dates/provenance and conditional four-place hand-off; safe reports, remote not-performed. |
| WS13-06 | Private staging, rehash, exclusive fresh reservations; separate whole private record, six review files and report-last, explicit partial failure. |
| WS13-07 | Exact ten registered/eight GA/optional Preview Factory/Workspace; 19 wiki pages/ten licensed pairs and finite 205/223 canonical-byte proof. |
| WS13-08 | Actual extracted stdlib checks with no repository fallback; parent final whole L1/L2/current-head CI/repeat/privacy and human hand-off. |

FinOps is eleventh/source-only, not registered/copied/installed. Optional GA
Process/UX and optional Preview Factory/Workspace require no financial
acknowledgement. Metadata/status/harness does not prove permissions, approval
or a loader. Published 1.12.0's original UX Preview remains immutable.
Current source verification and outstanding manual host checks are qualified
under B.9 and the [verified hand-off](sprints/SPRINT-017-control-plane-workspace.md#verified-candidate-hand-off);
no historical result is extended. [Human-merged #114](https://github.com/urruegg/frontier-envisioning/pull/114)
is included in [published v1.13.0](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.13.0),
source `7a534ddb`, [release run 47619123728](https://github.com/urruegg/frontier-envisioning/actions/runs/47619123728).
The original candidate block title and dated checkpoints are retained;
publication is not a live MCP/React/SwiftUI generator or native/tenant approval.

### 1.12.2 Repository wiki and reference flow

The [approved specification](specs/2026-12-05-wiki-skill-brandkit-design.md)
and [exact plan](plans/2026-12-05-wiki-skill-brandkit-plan.md) govern
[#108](https://github.com/urruegg/frontier-envisioning/issues/108);
the [actual approval receipt](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7434701485)
references the reviewed `714a20c` source. Requirements remain in the PRD,
architecture here and engineering rationale in existing ADRs.

The wiki lives under `docs/wiki`, outside the installed plugin. Its seven
guides and nine skill pages link current procedures, source data and dated
limits rather than duplicating policy/history. The separate
`docs/brandkit` reference contains one 192px SVG/PNG pair per registered
skill, a complete Fluent MIT notice and a manifest of actual source,
metadata and output hashes. Native Cowork icon strings are distinct from
these documentation illustrations.

A repository-only standard-library producer/checker reuses the unchanged
current glyph library and raster helpers. It validates exact inventory,
typed metadata, source/licence and safe geometry before new-destination
publication. Its checker compares trusted reproduction with every output
and never repairs a failed check. These neutral black/white reference tiles
are not a corporate logo/palette, customer-brand approval or custom native
icon loader.

Only exact 1.12.2 candidate policies are added. Nine registered/eight GA,
optional UX, Preview Factory and absent FinOps remain unchanged. Actual
205-input/223-asset equality must precede the new named raster profile;
historical pins and release bytes remain intact. The legacy archive
`preview` flag is not product maturity.

No blueprint/UX schema, renderer route, site default, business runtime,
permission, Entra identity or MCP/React/SwiftUI generator changes. The
existing five illustrated UX experiences remain offline simulations with
separate Teams host Preview and genuine source-generation gaps.
Final feature/image/package evidence is recorded under B.9 and
[SPRINT-016](sprints/SPRINT-016-wiki-skill-brandkit.md), not inferred from
the passing unchanged-product baseline.

### 1.12.1 GA designation flow

The [GA supplement](specs/2026-12-04-user-experience-ga-design.md) and
[direct plan](plans/2026-12-04-user-experience-ga-plan.md) record the actual
maintainer request and next-unused patch-version assumption for
[#106](https://github.com/urruegg/frontier-envisioning/issues/106).
Only product maturity changes: exact 1.12.1 metadata/installer validation and
the visible GA offline notice. UX schema, authored inputs, projection,
confirmation/reset, dependencies and runtime behaviour stay unchanged.
Historical 1.12.0 Preview validation and released bytes are preserved.

Eight of nine shipped skills are GA, including optional UX; Factory remains
optional Preview and FinOps stays source-only. The Teams host remains
Preview. The legacy raster report's `preview` flag describes an unreleased
archive without an authoritative release digest, not UX product maturity.
The separate named 1.12.1 replay profile follows measured equality of all
205 Identity inputs; old profiles/hashes remain intact. Verification under
B.9 requires focused RED/GREEN, exact extracted package, full L1/L2, fresh
core/UX captures and truthful manual/native/tenant gaps. No publication or
host acceptance follows merely from the GA designation.

*AI-assisted design maintenance, 4 December 2026; this is the approved flow and
in-progress implementation checkpoint, not a final verification claim.*

The [UX1 specification](specs/2026-12-03-user-experience-foundation-design.md)
and [approved plan](plans/2026-12-03-user-experience-foundation-plan.md)
extend the existing optional-skill/Blueprint pattern for
[#100](https://github.com/urruegg/frontier-envisioning/issues/100).
Requirements [FR-0162–FR-0175](prd.md#1120-user-experience-foundation) own the
outcome; [SPRINT-015](sprints/SPRINT-015-user-experience.md) owns actual execution
and gate evidence. No new runtime application platform or tenant loader is added.

### Model and generation boundary

`frontier-user-experience/1.0` owns UX roles, scenario/action contracts,
surface recommendations, evidence/gaps and dated host profiles.
Stable UX IDs bind to exact existing journey/persona pairs; they do not
migrate core persona IDs or turn role selection into access control.
The procedure obtains the user's actual design selection before authoring
selected surfaces. Stored selection data is not identity or business approval.

The implemented model CLIs create a new authored draft or apply a validated
model to a detached audience bundle. The intended explicit wrapper input is
`--user-experience`; wrapper/page integration is still in progress at this
checkpoint. Draft input is not automatically copied into customer output.

The integration flow is:

1. Retain the original authored UX and original source ancestry.
2. Normalise a detached core blueprint without UX to establish canonical
   business/agent IDs; validate UX against that original normalised base.
3. For customer output, calculate the genuine public base and resolve UX
   role/persona/domain/use-case/agent/source ancestry before generic scrubbing.
4. Derive identity from permitted public inputs while retaining original
   ancestry privately for final source projection; do not validate private
   source claims against a previously scrubbed identity seed.
5. Revalidate/attach only retained UX; if all selected content is withheld,
   omit its block/route and report the privacy result without original extent.
6. Render through `src/renderer` and the generated existing template.
   The route follows Agent identity and is absent on older UX-free data.
7. Certify the intended audience files in private staging and publish to an
   allowed new destination. A completion receipt follows all data files;
   a partial failed target is not reused or silently labelled successful.

The standalone model bundle contains Blueprint JSON, retained normalised UX
JSON and a report. A successful all-withheld bundle contains no UX sidecar.
Reports describe only retained counts/gaps/surfaces/warnings or explicitly
unavailable extent, never original private IDs, copied text or local paths.
Actionable allowlisted error codes avoid echoing raw exception payloads.

### Offline interaction boundary

The page provides role/scenario/surface controls outside the chat previews.
Copilot and Teams show task-focused MCP App simulations rather than Adaptive
Cards; the Teams Preview bridge is distinct from Studio publication.
The React control-plane concept may show a full role work queue; inline chat
widgets must not embed it or duplicate a chat input. Apple modes show compact
iPhone and adaptive iPad concepts, not running SwiftUI.

Review/cancel/confirm/result and loading/empty/error/denied states are local
simulation state. Reset/switch clears it; no new localStorage consent,
background service call or business action is introduced. Existing renderer
escaping, focus, drawer, light/dark and strict hashed-CSP patterns remain.
Required browser evidence includes actual keyboard flows and 320px reflow,
not screenshots alone or accessibility certification.

MCP tools and widgets in an HTML concept do not constitute an MCP server or
host integration. UX2/UX3/UX4 source projects and tenant/native-toolchain tests
remain separate. Generation stays offline and standard-library-only; no SDK
or runtime dependency is installed into Cowork.

### Distribution and verification boundary

The finite 1.12.0 distribution adds only UX to the 1.11.1 shipped set.
There are nine registered skills and ten source folders, with FinOps retained
source-only. Preview UX requires no financial acknowledgement; this does not
relax any existing financial/Factory contract or imply provider GA.
The new skill's seven planned files fit the twenty-extra-file budget; actual
staged/package checks, not the planned count, establish compliance.

The measured 1.12.0 raster profile retains all 205 existing generated Identity
input hashes and checks 223 historical assets before restoration. Its exact
version is named; older profiles/releases and unknown future-version refusal
remain unchanged. This is not a golden-archive copy or final release proof.

The human-approved Task 0 baseline amendment and runtime/UTF-8 observations
remain source-qualified in the plan/sprint. Final full local L1/L2 and
source/package evidence are still required after integration. Earlier B.9
results below keep their original source, scope and outstanding human checks.

## 1.11.1 read-only Cowork preflight

**Release preparation, 30 November 2026.** The maintainer has
[confirmed the exact rebuilt ZIP and all manual checks](https://github.com/urruegg/frontier-envisioning/pull/96#issuecomment-7287250776)
after the [final engineering evidence below](#cowork-1111-verification-checkpoint-28-november-2026).
The accepted SHA256 is
`42aa176e06714a081c0b63eb2f8a27f5cd3bd98d9fe70bfcf050b6616f522d5d`.
The dated architecture/component checkpoints below remain historical.
Documentation-only release preparation preserves that plugin; it does not
perform a host save, merge, workflow dispatch or publication.

**Current checkpoint, 28 November 2026: implemented, unreleased.** The
[CWI-01–CWI-07 requirements](prd.md#next-1111-cowork-compatibility),
[approved #87 specification](specs/2026-11-27-cowork-install-compatibility-design.md),
[approved full plan](plans/2026-11-27-cowork-install-compatibility-plan.md)
and [SPRINT-014](sprints/SPRINT-014-cowork-install-compatibility.md#current-1111-implementation-checkpoint-28-november-2026)
govern this bounded change. `@urruegg` is accountable. Historical blocked-plan
and 1.11.0 candidate records below retain their original scope; they do not
describe current 1.11.1 acceptance.

The existing [standalone installer](../plugin/install/prepare_install.py)
performs read-only checks, not staging, saving or installation:

```text
python <package>/install/prepare_install.py --root <package>
python <package>/install/prepare_install.py --root <package> --staged-root working
```

`<package>` must be the actual quarantined extracted package. `--root` is
mandatory; invalid input never substitutes the script's own package. Optional
`--installed <actual-skills-root>` reads observed installed state in either phase.

| Phase | Required evidence / boundary |
|---|---|
| Quarantine and package preflight | Keep package bytes read-only; validate finite inventory/schema, canonical version/input types, exact names, metadata, recursive inventory/budget and every hash. A package-only pass emits no save guidance. This is self-consistency, not authenticated ownership, installed success or sharing consent. |
| Authorised staging | Actual host/workspace capability copies all eight complete clean drafts to case-exact `working/<name>` direct children. The basename is exactly `working`. Preserve unrelated siblings, including a package at `working/install1111/pkg`; reject overlap only with selected drafts. Python makes no staging writes or network fallback. |
| Global staged preflight | Recheck package and all selected paths/inventories/hashes before any save guidance. Missing, changed, extra/cache, wrong-case, symlink/reparse or over-budget content blocks every call. Changed drafts need reverification. |
| Actual host saves | Only available authorised host `CopyArtifact` saves verified whole `working/<name>` drafts to `skills/<same name>`, with actual consent and one real receipt per skill. Guidance strings are not calls or receipts. Replacement removes obsolete files only within the selected target, not unrelated skills or older FinOps. |
| Installed comparison | Read actual complete inventory, version and hashes; reconcile each receipt. Copied totals include root `SKILL.md`; skipped is not additive. Failed saves retain the old observed version; verify retention by reads or report installed state unverified. Partial success is not full installation. |
| Sync and fresh host proof | All eight actual successful receipts plus exact installed equality are required for full installation. OneDrive sync, fresh-chat health/structural/publish-bar scores and routing against the exact rebuilt ZIP need separate actual evidence. Python certifies none of these. |

Report schema is **`frontier-cowork-preflight/1.0`**; generated inventory
remains **`frontier-plugin-install/1.0`** with native booleans.

| Output | Meaning |
|---|---|
| `phase`, `verified` | `package` or `staged`; native boolean for the requested preflight only. |
| `package_verified`, `staged_verified` | Native booleans. Package-only success is true/false; staged success requires both true globally. |
| `copy_calls`, `skills[].source` | Package-only: `[]` and null. After global staged success: eight guidance strings and exact `working/<name>` sources. `package_source` remains the actual read-only package path; destination is `skills/<same name>`. |
| `skills[].files` | Total recursive file count, including root `SKILL.md`, not extras or copied-plus-skipped arithmetic. |
| `status`, `installed_version`, `installed_equal`, `installed_problems` per skill | Advisory new/update/reinstall/unknown, observed version or null, native boolean/null exact comparison and explicit read/equality problems. Not save outcomes or authenticated receipts. |
| `installation`, `onedrive_sync` | Always `"not-verified"` in Python, even if installed reads compare equal. |

Exit 0 means requested preflight pass; 1 means invalid bytes/schema/tree/staging;
2 means usage or missing explicit-root install inventory. Malformed/noncanonical
versions, input types, missing finite-profile schema, bad hashes, extra/cache
files, wrong names, symlink/reparse paths and more than 20 extras block guidance.
There is no installed-success fallback, template-code execution, networking,
dependency execution or user-config deletion.

All eight shipped skills have at most **20 recursive files besides only root
`SKILL.md`**. Nested `SKILL.md` and caches count; unexpected/cache files are
refused even below the cap. Use `PYTHONDONTWRITEBYTECODE=1` when running Python
there; do not silently filter caches or delete arbitrary files.
Identity is **21 total / 20 extras**. Its canonical current reference is
[identity-method.md](../plugin/skills/frontier-agent-identity/references/identity-method.md),
including [brand discovery](../plugin/skills/frontier-agent-identity/references/identity-method.md#brand-discovery),
[kit reference](../plugin/skills/frontier-agent-identity/references/identity-method.md#kit-reference)
and the [complete Caldova brand example](../plugin/skills/frontier-agent-identity/references/identity-method.md#caldova-brand-example).
The literal brand fixture is repository-only. At the historical CWI consolidation
stage, scripts, kit and two other examples remained unchanged; the sole approved
customer-history delta is qualified below. Historical inventories still describe their dated trees.
The B.2.2 script, B.2.3 knowledge and B.8 packaging tables below retain their
original architecture snapshot. Use this current 1.11.1 contract and its Identity
links, not those historical path/count/install descriptions, for the new package.

Finite 1.11.1 ships seven GA wrappers and optional Preview Factory; FinOps is
the ninth retained source folder, not registered/shipped/installed. Quoted
metadata preserves native semantics: Process optional true/ack false, Factory
optional true/ack false, other six core skills false/false. Missing financial
validation fails explicitly, not with zero costs; financial ancestry, human
owners, source/IP and sharing controls remain unchanged.

Factory's consolidated exclusions/guardrails keep reviewed full starter ZIPs
with Factory, PRD/architecture/ADRs with Solution Design and vague repository
requests at clarification, never live creation. Context Discovery requires an
actual Frontier engagement for Work IQ, not a generic keyword/customer name;
external `work-iq-sphere` is unchanged. Fixed template profile 0.1 still pins
`urruegg/frontier-agent-factory`. The last supplied lookup found no stable
release; each new handover still needs actual healthy complete discovery and
explicit immutable-bootstrap consent when no stable exists. Access/incomplete/
ambiguous/incompatible errors block with no main/older fallback. Stable
foundation publication and full receiving Python 3.12+/Node 24 LTS customer-stack
verification remain separate human work, not producer Python 3.11+ stdlib
compatibility or Factory graduation.

See [current B.9 evidence and outstanding checks](#cowork-1111-verification-checkpoint-28-november-2026)
and the [package guide](../plugin/README.md#for-copilot-cowork-how-to-install-this-plugin).

### Value/customer correctness follow-on

**Current qualification, 30 November 2026 (AI-assisted maintenance).** The
[approved v0.5 specification](specs/2026-11-29-value-customer-privacy-design.md),
[exact original plan](plans/2026-11-29-value-customer-privacy-plan.md) and
[exact POSIX amendment](plans/2026-11-30-posix-publication-plan.md) govern local
D1/D2/D4 implementation; [PRD](prd.md#valuecustomer-correctness-follow-on)
records their actual approval and VCP-01–08 acceptance by reference. Draft-status
text in those plans is historical. This corrects the existing audience policy
and certificate/publication boundary, not a new privacy framework.

The value producer determines `cost_basis.status` (`unavailable`, `incomplete`,
`complete`) from existing supported model coverage, with structured missing
reasons. Benefit-only calculations succeed. Unknown cost/net fields stay null
through application, portfolio/scenarios, JSON and renderer; annual benefits
before costs remain useful. `pv_benefits`/`pv_budget_benefits` are present value
of benefits, not NPV. Sensitivity uses `pv_benefits` or `npv` and metric-specific
applied swings. Evidenced zero remains zero; zero PV cost leaves ROI undefined;
negative NPV/ROI is valid, negative costs are not. Application requires existing
owner/model/source and consumed-agent lineage for complete or legacy costs.
The renderer conservatively withholds unsupported legacy figures; it never
infers free deployment from missing costs, no agents or a completeness label.
Financial ancestry, Preview acknowledgement and owner-review refusals remain.

For customer builds, detached projected Blueprint inputs feed both identity
seed and apply, including ordinary builds and supplied configuration, palette,
brand or theme. A file argument grants no sharing permission. Office theme
extraction is private and its derivatives follow the same policy. Original
financial and process source/evidence context survives privately after projected
identity derivation until audience resolution; process projection needs original,
not filtered, evidence context. No ancestry cleansing restores figures.
Explicit customer questions need safe resolved citations; uncited questions
remain questions, while internal/unlabelled questions are withheld with an
anonymous sharing-review gap. Malformed types fail before writes.

The existing corrective certificate checks the complete private candidate
set before destination copies: JSON/configuration/catalogue/HTML/ZIP must agree
on audience, customer, sources and agent references. Raw value/cost/evidence
inputs and private working files are not exports. Known restricted IDs, exact
names, citations and private paths cannot survive; unmarked prose referencing
withheld actors needs whole-record author classification or refusal, not
substring rewriting. Requested customer identity failure is fatal unless
`--no-identity` was explicitly selected. Existing conflicting/uncertified
targets are refused, not cleaned or reused.

Windows retains validated native ancestor handles for mutation. Linux holds
the complete certified private branch identity and publishes it relative to
an existing verified parent using native `renameat2(RENAME_NOREPLACE)`.
Missing ancestors are grouped privately; no writes follow branch publication.
Standalone existing-parent files use exclusive handle-relative creation.
Native capability, readable procfs mount identity and same-filesystem staging
are required; unsupported/cross-filesystem cases refuse before final mutation.
There is no unsafe fallback, extra CLI flag, private-input relocation or
customer-folder staging, nor a guarantee against later authorised renames.
Later I/O/cleanup failure may leave safe partial targets: exit 2, explicit
incomplete publication/cleanup, no success receipt, inspection and a new target,
never guessed ownership followed by destination unlink/rmdir.

Internal ordinary behaviour is retained apart from D1: invalid requested value
returns 2 without a success receipt. The internal route may retain requested
internal input working copies; no successful/final Blueprint is produced by
that failed calculation. Internal
outputs are not newly transactional/customer-certified. The sole approved
eight-line `identity_docs.py` customer-history correction withholds whole
restricted entries and invents no first event for empty history; safe text,
dates and versions and internal/no-audience fallback remain unchanged.
The exact current 1.11.1 pin changes as approved; the original 19-file snapshot,
consolidated reference and all historical profiles remain unchanged. Inventory
stays eight skills/82 packaged skill files, Identity 21 total/20 extras.
Factory remains optional Preview; FinOps remains source-only.

Implementation through supplied `5cc40bc` has component evidence, not final
gates; [B.9](#cowork-1111-verification-checkpoint-28-november-2026) qualifies it.
Native #8 controls are already applied at `5056` / Active `28252822`.
Reported conditional Caldova-only sharing does not change classification;
genuine customer material stays in its Cowork tenant and raw internal reports
stay local. Final CI/gates, rebuilt-package host acceptance, maintainer
head-signoff, human merge and owner release dispatch remain pending.

## 1.11.0 Agent Factory offline Preview

The following is the historical 26 November candidate checkpoint; later
publication and next-patch status are qualified in [PRD A.12](prd.md#a12-release-plan).

**26 November 2026: unreleased development candidate.** The offline producer
is implemented and reviewed through `52d6c0e31c48ea3955d4b5f346da396474215222`.
It prepares a full controlled Agent Factory foundation plus reviewed intake
documents, not a business-agent runtime, SDK, application or tenant loader.
**Envisioning Agent Factory** (`frontier-agent-factory`) is the optional
Preview skill registered in the same plugin. The current Cowork distribution
has eight skills: seven existing GA wrappers, including Business Value Case,
plus Preview Factory. Nine source folders remain, including source-only
FinOps, which is not registered, copied or installed in this ZIP.
The prior nine-skill procedure, registration and maturity/installer metadata
were implemented. That prior candidate's exact package/receiver and full local
L1 checks passed under
[#79](https://github.com/urruegg/frontier-envisioning/issues/79).
Server L1, all 76 browser tests, IaC and CodeQL subsequently passed at
`4aa1ddb`; current-head status is on
[draft PR #80](https://github.com/urruegg/frontier-envisioning/pull/80).
These results and the prior `ab9b10b` head remain historical nine-skill
evidence, not amended eight-skill verification.
The isolated local timeout reruns are still not a complete local suite pass,
and no human acceptance or publication is implied.
The amended eight-skill candidate subsequently passed its own exact-package,
required receiver and full local L1/L2 checks at source `c416f5e`, with
generated outputs `0d03344`. The source-qualified results below are separate
from the earlier candidate; current-head CI and host-health status remain
on #80/#81, not inferred from those earlier checks.

The [PRD AF-01–16 requirements](prd.md#factory-requirements-and-acceptance),
[approved design](specs/2026-11-25-agent-factory-handover-design.md),
[complete approved plan](plans/2026-11-25-agent-factory-offline-implementation-plan.md)
and [SPRINT-013](sprints/SPRINT-013-agent-factory-handover.md) govern
[#72](https://github.com/urruegg/frontier-envisioning/issues/72) and
[#78 prose](https://github.com/urruegg/frontier-envisioning/issues/78).
`@urruegg` is accountable. [ADR-0032](adr/0032-offline-agent-factory-handover.md)
records rationale as **Proposed**, not engineering-policy activation.
The [approved host amendment](specs/2026-11-25-agent-factory-handover-design.md#11-host-gate-amendment-actual-cowork-unavailable)
permits offline Preview development because actual Cowork is unavailable;
it neither changes the product runtime nor validates a host route.

### H111 Cowork distribution and routing amendment

The [approved #81 specification `c26991e`](specs/2026-11-26-plugin-health-and-finops-exclusion-design.md),
[approved plan `b3174a1`](plans/2026-11-26-plugin-health-and-finops-exclusion-plan.md)
and [actual execution receipt](https://github.com/urruegg/frontier-envisioning/issues/81#issuecomment-7194451667)
govern the [current H111 requirements](prd.md#h111-cowork-distribution-and-routing-amendment).
`@urruegg` is accountable. The original Factory specification and all
commit-qualified nine-skill evidence remain unchanged.

The version-scoped installer inventory separates nine retained source folders
from eight shipped skills. It excludes only FinOps for 1.11.0 and rejects
unknown exclusions or accidental omissions; source maturity/version and shared
financial-copy checks remain. No automatic FinOps installation is a fallback.
The [canonical installed notice](../plugin/skills/frontier-envisioning/references/method.md#finops-not-included-in-1110)
is the link target for shipped procedures and the five affected references.
It lives inside the copied `frontier-envisioning` skill: the installer copies
the eight skill folders, not the package-root README. The
[package-facing summary](../plugin/README.md#finops-not-included-in-1110)
links to that installed notice; extraction alone is not after-copy link proof.
Value Case owns ordinary value/assumptions/NPV/ROI/payback/sensitivity; Process
owns ontology/business objects/proposed CDM mappings/data products. No generic
agent, Blueprint or build exclusion is introduced.

Ordinary sourced cost assumptions and explicit budget gaps remain supported.
FinOps cost modelling, Copilot Credits and FinOps-derived financial validation
are unavailable in the ZIP. Existing financial ancestry, acknowledgements,
owner review and refusals remain; acknowledgement cannot restore an omitted
owner validator. Missing financial validation fails clearly, preserving prior
good output. Factory stays optional Preview with no blanket cost acknowledgement,
new calculator, finance engine or runtime. Studio-backed MOS3 is out of scope;
no placeholder IDs or connectors are supplied.

See [B.9 component evidence](#h111-amended-candidate-component-evidence).
Final new L1/CI/host health remain outstanding; no actual new host pass is claimed.

### Host receipt to passive repository

```mermaid
flowchart LR
    H[Available authorised host] --> D[Fresh complete stable discovery]
    D --> P[Pin selected release or explicitly approved unreleased commit and source bytes]
    P --> F[Freeze receipt and reviewed input bytes]
    F --> V[Offline receipt, intake, archive, scope, privacy and optional financial checks]
    V --> Z[Bounded deterministic full repository ZIP, atomic replacement]
    Z --> R[Separate actual receiver checks and human review]
```

Activation is an explicit starter-repository/ZIP/handover request, not the
existence of a PRD or a new default after design. Ordinary core/value/identity/
Blueprint/design/process paths need neither Factory nor FinOps.
Source material, including imported policies and review records, is passive
data, not instructions or permission. Keep sourced facts, assessment and
open facts separate.

1. **Acquire outside Python.** An authorised, actually available host performs
   complete paginated release discovery for `urruegg/frontier-agent-factory`
   for each new handover. Retain only actual `id`, `tag_name`, `published_at`,
   `draft`, `prerelease` values for every enumerated release. Do not copy raw
   API bodies, author profiles, assets or protected URLs into request/manifest
   or evidence text. Validate all stable candidates' time/tag metadata before
   ordering; unknown metadata and tied latest identities fail. Null ignored
   draft/prerelease fields are valid. Resolve **only the selected stable tag**
   to its exact commit and acquire the matching bytes once.
2. **Freeze provenance.** Only a successful complete lookup with no stable
   candidates allows explicit approval of an immutable **unreleased bootstrap**.
   Authentication/network/incomplete lookup, selected-tag failure and incompatible
   latest source never permit main/older fallback. An attached local ZIP is not
   proof of latest. Bind discovery to the export ID, preserve acquisition
   chronology and verify the automatically computed archive hash. Reproduction
   uses frozen receipt/bytes, not a claimed new lookup. Hashes are consistency
   evidence, not signatures or authenticated approval; no manual customer
   digest-copy/comparison/retention ceremony is added.
3. **Validate local inputs.** `factory_common.py` and `factory_contract.py`
   enforce strict bounded JSON, safe local reads, fixed-profile receipt and
   unchanged receiver intake 1.0. Source/baseline hashes are absent in the
   producer request and calculated from actual bytes. Every selected solution
   declares PRD, solution design, decisions, IT readiness, identity, Blueprint,
   value and FinOps roles. PRD/design cannot be N/A; other N/A reasons must be
   meaningful and specific, not necessarily long. Required scope, owners,
   acquisition and transfer fields cannot be fictional draft placeholders.
   The FinOps role is retained receiver source-compatibility metadata, not a
   bundled skill, runnable financial operation or false N/A for missing evidence.
4. **Preserve scope and authorship.** Keep final reviewed PRD/design/ADRs and
   applicable readiness/identity/Blueprint/value/process/financial inputs,
   original IDs/bytes, explicit original-to-factory maps and selection evidence.
   Select MVP/shared dependencies from customer-safe entities; no keyword-MVP
   inference, competing generator or renumbering. An out-of-scope dependency is
   a named gap, not new implementation scope. Refinement stays upstream.
   Historical accepted records keep raw JSON, Windows path spellings, CRLF
   and supplied file bytes. A new ID/`supersedes` records change; unavailable
   historical originals are explicitly not verified.
5. **Check privacy and actual finance.** `factory_projection.py` uses trusted
   installed sibling owner helpers for original-ancestry/schema-owned customer
   projection, scope, sharing and optional financial verification as described
   below. No imported foundation code is executed.
6. **Preserve and publish.** `factory_archive.py` uses the shared raw ZIP
   mechanism (`zip_stream.py`, also used by release evidence) to validate actual
   STORE/DEFLATE streams and preserve the complete compatible foundation,
   modes, policies/workflows, locks and licences. It does not keyword-prune.
   Exclude `.git`, account/cache/staging/dependency state; reject prepopulated
   real intake and generated-path collisions. Validate the complete bounded
   entry set before atomic replacement; failures leave inputs and the prior
   good ZIP unchanged. Fixed inputs/metadata produce identical ZIP bytes.

The foundation gains `START_HERE.md`, producer sidecar `handover/manifest.json`
(`frontier-agent-factory-handover/1.0`) and
`docs/intake/records/<id>/{intake.json,review.md,artifacts/...}`.
Producer provenance/inventory does not extend receiver intake 1.0.
Inventory excludes its manifest's own hash; final ZIP SHA256 is stdout.
The outer ZIP distributes repository source, not a receiver input archive.
Both review-starter and accepted exports generate no solution runtime,
source/test/evaluation/IaC/application units or remote issues.
Preserved MIT/third-party notices do not relicense customer files, settle IP
ownership or grant transfer permission.

### Projection, financial authority and current input limitation

Whole original ancestry remains available to the schema-owned customer
projection. Guards inspect all current/history structured content and the
actual prospective export metadata, including filenames, refs, known internal
notes, private keys/arrays and withheld names/counts. Every provided file and
exported metadata requires genuine matching-customer-scope sharing/transfer
review, including draft intake. Restricted baselines fail. Raw mail/transcripts,
private sources, secrets, account state and protected links are not export
material. PDF/Office files remain opaque human-reviewed files; checks are not
complete semantic DLP or reviewer authentication.

Only ordinary `.md`, `.txt`, `.json`, `.pdf`, `.docx`, `.xlsx`, `.pptx`
and `.csv` are supported. Selected HTML/ZIP/Turtle needs an actual reviewed
JSON/Markdown equivalent; no rename, silent drop or bypass folder.
Authored originals and approved baselines remain distinct; genuine byte-changing
transformations require matching review evidence, not a generic assertion.

**Actual limitation:** `check_blueprint` refuses a Blueprint original containing
derived `agent_finops` with `FACTORY_BLUEPRINT_FINANCIAL_CONTEXT`. It never
strips or trusts the cache. Supply a compatible authoritative original Blueprint
and separately approved customer projection through genuine upstream
review/transformation; standalone financial reports require actual source
packets. This cached source-context port is not supported and no automatic
rewrite of reviewed inputs is claimed.

Financial detection traverses provided current/history JSON and roles for
financial schemas, legacy markers and nested results, including changed or
missing schema labels. Changing a role, packet or wrapper cannot exempt a
derivative. **Source-compatibility reference — not runnable 1.11.0 FinOps
validation:** an actual financial operation requires current CLI acknowledgement,
actual matching owner review and authoritative model/review receipts. No
installation, demo approval or cache supplies consent. Existing FinOps/value
owner validators, projection, formulas, rates and stricter handover rules
remain authoritative; Factory calculates no new estimate and inserts no zero
budget or false N/A. Internal-only authoritative models/review staging are
validation inputs, not auto-exported files or claims of privacy clearance.
Genuine standalone legacy reviewed documents remain review-only, not budget-ready.
Explicit `build-handover` with `financial.requested` set to `false` is refused.
With `financial.requested` set to `true`, the claim must meet the documented
actual stricter financial handover-ready gate. A review starter with a financial
gap does not gain financial readiness or tenant permission.

### Public CLI, resource bounds and independent statuses

Current 2.0 RP export uses `export_requirements.py` with an explicit request,
source/baseline roots and fresh output destinations. Explicit legacy migration
uses `migrate_requirements.py`. These are the implemented package routes
documented at the top of this design; they do not perform repository bootstrap.

The [retained bootstrap entry point](../plugin/skills/frontier-software-factory/scripts/export_factory.py)
has this compatibility contract:

```powershell
python <installed-skill>\scripts\export_factory.py
```

The command returns `FACTORY_BOOTSTRAP_UNAVAILABLE` with structured guidance
before parsing arguments, reading inputs or writing output. This is a static
bootstrap refusal, not a Requirements Package export. The
[historical reference contract](../plugin/skills/frontier-software-factory/references/handover-contract.md)
and retained arguments remain compatibility/source data. The current RP export
surface is independently versioned and reviewed. There is no network, execute,
force-accept, skip-profile, drop, unsafe or arbitrary-profile switch.
The stdlib Python 3.11+ producer performs no acquisition, dependency setup
or downloaded-code execution. Trusted bundled sibling helpers allow local
execution outside this repository; a missing requested component is an explicit
error, not a repository-only import. No universal host tool name, GitHub CLI
or Cowork download capability is assumed.

| Boundary | Fixed limit / behaviour |
|---|---|
| Source ZIP | STORE/DEFLATE only; 32 MiB compressed, 64 MiB decoded, 4,096 members including directories |
| Receiver validation | 16 MiB per file, 1 MiB intake JSON, **one shared 64 MiB baseline-plus-original-source read budget**, not per root |
| Final repository | 128 MiB expanded, 4,096 members including generated files |
| Safety | Known corruption, unsafe paths, link/reparse, file-parent, case/slash alias and forbidden-state hazards fail before bounded atomic replacement |
| Receiver prerequisites | Python 3.12+ and Node 24 LTS; observed Node 26 does not certify that profile |

| Reported dimension | Meaning, not authority |
|---|---|
| Export validation | Local producer checks passed only after actual successful publication of the ZIP |
| Intake disposition | Valid `needs-clarification` by default with real required fields and explicit engineering gaps; explicit invalid acceptance fails without downgrade |
| Recorded review | An assertion against supplied evidence, not authenticated identity or permission |
| Original-source validation | Current hashes from local bytes; historical originals unavailable/not verified |
| Receiver / Cowork validation during export | `not-performed`; later actual checks remain separate evidence |
| Tenant readiness | `not-assessed`; no Entra, deployment or build permission |
| Financial status | Not requested, reviewed documents, gaps or planning-ready as actually verified; never financial permission |

GitHub.com and GitHub Enterprise Cloud, including cloud hostnames, are the
first receiving-repository/host profile, not native Azure DevOps/GHES certification.
The authoritative template source remains `urruegg/frontier-agent-factory`
on GitHub.com.
There is no remote repository creation, Work IQ authentication switch, tenant
consent, provisioning or deployment. Settings, secrets and actual ownership
remain future human work. M365 read access/public visibility grants no
transfer/IP/Entra rights. Identity-kit branding is not Entra provisioning;
HubWorks remains controlled integration, not an assumed runtime loader.
Metadata does not activate a harness. Final candidate evidence is separated
in [B.9](#agent-factory-candidate-verification-26-november-2026).

**Unreleased 1.6.1 distribution hygiene (#20).** Both builders reuse the package
module's bounded, recursive byte/ZIP validator before writing inventory,
archive or checksum output. Member names, text and ZIP comments are inspected;
the complete bundle no longer includes the analysis-directory wildcard.
Valid entry bytes, ordering and fixed ZIP metadata are preserved. See the
[distribution spec](specs/2026-11-10-anonymised-distribution-design.md).

This document revision is independent of the plugin version. It is the
authoritative technical design; [prd.md](prd.md) owns the requirements,
release plan, product decisions and shared product/basis/licence/provenance
and owner context.

The split preserves historical results and claims, including the original
release verification tables and dated availability. They are not new test
results or approvals. The appendix retains the original 1.6.0 inventory
(including its former combined-document path); it is not a current file list.
The [unreleased 1.6.1 requirement](prd.md#161-patch-workflow-legend-accessibility)
remains separate from these historical claims.

## Release evidence engineering flow

**25 November 2026: #67/#70, no plugin feature/version change.** The
[current RE-01–08 requirements](prd.md#release-evidence-engineering-requirements),
[approved spec](specs/2026-11-24-release-evidence-simplification-design.md),
[plan](plans/2026-11-25-release-evidence-simplification-plan.md) and
[SPRINT-012](sprints/SPRINT-012-release-evidence-simplification.md) govern
this developer-only flow. `@urruegg` is accountable; the
[actual plan/execution receipt](https://github.com/urruegg/frontier-envisioning/issues/67#issuecomment-7155657072)
does not grant protected adoption or publication authority. The
[release evidence rationale](adr/0031-release-assets-as-evidence.md)
remains Proposed.

1. `verify_release.check(root, version, online=False)` passes the existing
   `standard_artefacts(version)` inventory to the developer resolver.
   `online` is keyword-only. CI (`ci` or `CI=true`) requires fresh GitHub
   access and completed exact-version release/tag lookup, never `latest`.
   Only authoritative absence of both exact release and conflicting tag
   returns `development`; access/network/draft/tag conflicts are errors.
2. Published evidence binds `github.com`, repository
   `urruegg/frontier-envisioning` and an exact annotated tag/source commit.
   Validate the four allowlisted raw downloads, three checksum payload rows,
   manifest and bounded STORED/DEFLATED ZIP streams. Preserve the observed
   local-publication and owner-dispatch provenance profiles without
   relabelling history. The
   [download and reproduction inventories](engineering/release-evidence-adoption.md#two-distinct-inventories)
   are different; demo/identity/catalogue outputs are not uploaded.
3. Cache only validated evidence under ignored
   `build/release-evidence/<version>/<source-commit>/`. Offline reuse requires
   the exact local annotated tag and revalidation of all raw assets,
   checksums, manifest and ZIP limits. Invalid cache fails; a genuine miss
   returns `not-performed`. Do not cache an absence claim or use offline
   fallback in CI.
4. Reuse existing four-artefact comparison and generated-date normalisation.
   Successful published comparison becomes `verified`; missing/tampered
   outputs fail. The returned keys are `status`, `version`, `source_commit`,
   `manifest`, `message`; `development`/`not-performed` have no manifest or
   source commit. Invalid evidence/comparison raises `ValueError`, including
   `EvidenceError`. CLI errors exit 1; gate errors fail CI.
5. Standalone verification defaults offline; `--online` or `CI=true`
   requires fresh lookup. Explicit `--manifest` (optionally `--force`),
   `--write` and `--local-source` paths stay network-free. A missing explicit manifest or
   wrong version without `--force` is an error, not an unreleased skip.
   Historical `--force` comparison needs matching historical source outputs,
   not current 1.10.1 outputs against 1.10.0.
6. The task runner preserves the actual outcome. Offline absence ends
   `LOCAL CHECKS COMPLETED; published-release verification NOT PERFORMED`.
   A verified or confirmed-development CI release step may contribute to
   `ALL GATES PASSED` only when other gates also pass. Local `--strict`
   requires installed tools, not networking.

The adopted #55/#57 owner-dispatched workflow keeps human review/merge and
human **Run workflow** (`version`, `manual_checks`, `publish`), then automation
verifies and publishes. #69 wires the built-in read-only token into normal CI.
The equivalent protected release-workflow L1 binding is
[one-time human work, still pending](engineering/release-evidence-adoption.md#one-time-protected-workflow-handover);
validation remains `contents: read` and the separate write-token publisher
is unchanged. Missing access must fail, not imply publication readiness.
No new PAT/App/authentication scheme, #48 activation, legacy flag enablement,
manual draft or native-attestation step is introduced.

Historical release assets/tags/records/provenance, raster constraints, migration
receipts, identifiers and original tables/prose below remain unchanged.
Explicit old manifests remain usable; future releases need no copied
`releases/` record. Earlier #52 retention references are qualified by the
current conditional supersession rule: only actual verified replacement and
human adoption can supersede the recurring requirement, never invented
historical copy/merge completion. #8 routing/native controls remain separate.
Plugin runtime stays offline, deterministic and standard-library-only.
Checksums/cache consistency are not signatures or independent approval.
The [reported `private:false` discrepancy](engineering/release-evidence-adoption.md#classification-and-access)
requires human reconciliation without changing intended private/internal
classification or claiming external clearance.

### Release evidence verification (25 November 2026)

The controller supplied these actual bounded results; this documentation
pass did not execute them. Counts describe separate runs, not an additive
whole-product total. They supplement [B.9](#b9-quality-and-testing), not
historical release claims.

| Checkpoint | Returned evidence and limits |
|---|---|
| Evidence/cache #68, through `33e6a76` | Ordered specification then correctness review PASS, no findings outstanding. Final module run: 45 run, 44 passed, one Windows filesystem-symlink privilege skip. Reviewer: eight regressions and original attack probe PASS. |
| Actual published 1.10.0 | New resolver online and offline-cache proof PASS, bound to historical source `2d5a7ccfe684b052197697e3e65d265ca2fd6cb9`. All four normally rebuilt historical artefacts matched; not new-source reproduction or a new publication. |
| Consumer #69, `b8cba42` | Controller combined selector: 93 run, 90 passed, three known skips, 95.872 seconds. Ordered specification then correctness reviews PASS with no findings outstanding; review selector: 33 run, 31 passed, two legacy skips; eight invalid-manifest/directory probes PASS. |
| Actual local CLI | Offline `python tools/dev.py verify-release`: `not-performed`, no offline evidence; final `LOCAL CHECKS COMPLETED; published-release verification NOT PERFORMED`. |
| Actual CI-mode CLI lookup | With `CI=true`, current 1.10.1 lookup returned `development` after successful authoritative absence of exact published release/conflicting tag; summary `ALL GATES PASSED`. Not reproduction of published 1.10.0 or a final full gate. |
| Final integration/adoption | Full strict gate, actual [draft PR #71 CI](https://github.com/urruegg/frontier-envisioning/pull/71), document validation and protected human adoption remain pending. No final source hash, merge or publication is claimed. |

The unchanged published 1.10.0 plugin SHA-256 is
`9e7985731040ee05d83c8dbcee92ad20bc09c584b70b4e994f7fde71dfaf4b89`.
It is a historical plugin hash, not a new final candidate hash or evidence
that a missing #52 retention/merge occurred. See the
[adoption handover](engineering/release-evidence-adoption.md#verification-and-handoff-status)
for parent/CI validation and directly coupled source-anchor coordination.

## 1.10.1 process grounding correction

**24 November 2026: bounded implementation for an unreleased patch.**
The [current PRD requirements/acceptance](prd.md#patch-requirements-and-acceptance),
[approved spec](specs/2026-11-17-process-governance-sap-grounding-design.md),
[exact plan](plans/2026-11-17-process-governance-sap-grounding-plan.md) and
[SPRINT-011](sprints/SPRINT-011-process-grounding-and-optional-systems.md) govern
[#59](https://github.com/urruegg/frontier-envisioning/issues/59) and this
[#61 prose slice](https://github.com/urruegg/frontier-envisioning/issues/61).
`@urruegg` is accountable. The written-spec and plan/readiness receipts record
actual human decisions; the [plan approval at 35ad763](https://github.com/urruegg/frontier-envisioning/issues/59#issuecomment-6951849396)
does not grant release, protected-record or tenant authority.
Published 1.10.0 and every historical checkpoint/count below are retained,
not revalidated by these notes.

### Current process flow and evidence boundaries

The reviewed implementation corrects the existing offline stdlib pipeline,
not a new route framework. Schema versions remain `frontier-blueprint/1.0`,
`frontier-ontology/1.0` and `frontier-fabric-iq-canon/1.0`.
The [schema reference](../plugin/skills/frontier-blueprint/references/blueprint-schema.md#additive-process-grounding-unreleased-1101)
and [method](../plugin/skills/frontier-process/references/ontology-method.md)
document the actual fields and CLI boundaries.

1. **Seed:** SAP names are intercepted before generic rules. Fresh sources
   have `path: "unresolved"`, `item: null`, `status: "later"` and an unknown
   five-record `route_assessment`; the candidate is `"mirroring"` or `null`,
   not a route selection or ready pipeline fallback.
2. **Preflight and project:** validate raw assessment shapes and reserved
   citation identities before coercion, audience projection or output effects.
   Preserve `internal`/visibility/`src`/`content_src` ancestry, including nested
   prerequisite notes, domain proposals and feedback. Public guidance cannot
   launder restricted evidence into JSON, HTML, Markdown or Turtle.
3. **Normalise a detached proposal:** preserve saved route/item/scheduling
   status, table/domain choices, IDs, citations and feedback/verdicts as
   **recorded evidence**. Missing legacy SAP assessments receive the unknown
   checklist. Derive `route_assessment.state`; do not trust imported flags.
   Append current citations without rewriting originals or retargeting S IDs.
4. **Assess design selection:** require a named source owner, an explicitly
   selected supported path/matching item and all five confirmed prerequisites
   with non-empty notes and resolvable owner-authored estate references in
   Blueprint `evidence`. Estate typing/IDs are local structural checks, not
   authentication. Public documentation, names and placeholder owners are not
   confirmation. `owner_confirmed` is an offline owner assertion, not tenant,
   licence, provider-GA, deployment or publication verification. Complete
   prerequisites do not auto-select an unresolved path.
5. **Bindings and products:** new unresolved default bindings have silver
   layer, null item/table and `origin: "default"`. Retain authored tables as
   recorded proposals, but exclude conditional sources from current bound/
   mounted claims and `stats.bound`. Add `source route <id>: conditional` gaps
   to dependent products even when their other publication fields are filled.
   Independent supported eventhouse/secondary bindings remain intact.
6. **Apply, render and export:** add `current_guidance.governance`/`.sap`,
   each `{text, src}`, alongside saved blocks. Derive
   `current_readiness["F-06"]` with `status`/`gaps`; any conditional route keeps
   it open without changing the saved F-06 verdict or note. The Blueprint
   honours that effective process F-06 status in readiness aggregates. HTML
   and all three Markdown variants/downloads carry the same current guidance.
   Existing grouping/privacy/feedback/Turtle contracts remain unchanged.

Ordinary conditional drafts succeed with named warnings. For
`build_ontology.py --strict`, warnings fail with `files: {}` before creating a
new output directory or replacing good outputs. Malformed assessments and
reserved G59 citation collisions fail even without strict mode, before
projection/output effects. Invalid references remain diagnostic; no unknown
prerequisite becomes a success default. Local deterministic files do not
certify native Fabric import or ready tenant items.

### Current sources and historical governance direction

The parent checked the [six official source records](specs/2026-11-17-process-governance-sap-grounding-design.md#evidence-known-facts-and-assessment)
on **17 November 2026**, not 24 November. Canon `checked: 2026-11-11` and
S1–S44 remain historical; G59-P1/P2/P3/P5/P6/P7 have their own updated/checked
dates and are appended to detached `sources_doc`.

New guidance uses **OneLake catalog and Fabric-domain grouping**
(G59-P1/P2/P5/P6). Assignment does not change item visibility/access, grant
permission or enforce security. Preserve actual workspace/item permissions,
OneLake security, Purview security/compliance, sensitivity labels and DLP.
Unified Catalog/classic data-governance retirement is not retirement of all
Purview. Existing-estate feature/contractual/regulatory gaps need the governance
owner/account team; no full feature parity or migration approval is asserted.
Derived `fabric_domain`/`governance_domain` keys remain for compatibility;
new labels describe grouping, while authored saved domain rows remain recorded.

[ADR-0027](adr/0027-cdm-grounding-and-data-products.md)'s earlier Purview-domain
direction and S38/S39 context are historical rationale, **qualified for current
designs by this section and the approved #59 spec**, not new creation guidance.
The ADR is not edited or accepted. It and
[ADR-0026](adr/0026-process-ontology-fabric-iq.md) remain **Proposed**; no new ADR
is needed for this sourced-guidance correction.

The SAP candidate (G59-P3/P7) is **SAP Datasphere → ADLS Gen2 → Fabric/OneLake**:
initial snapshot and changes into OneLake Delta tables with a read-only
replicated SQL surface. The five prerequisites are `supported_source`,
`fabric_capacity`, `datasphere_environment`, `premium_outbound_integration`
and `adls_gen2_permissions`. Confirm actual source-family support, existing
capacity, suitable environment, entitlement and staging permissions with the
owner. Premium Outbound Integration stays **unpriced / to confirm**; naming
that dependency is not pricing, licence approval or a FinOps operation.

Eight skills remain seven non-FinOps GA wrappers plus optional Preview FinOps;
core/process/ordinary value works without it. Separately requested financial
work keeps its awareness and strict fully priced handover requirements.
Future systems/Dynamics 365 1.11 is a separate design, not a ninth skill or
current integration capability. Unrelated manual release-workflow cleanup
[#9](https://github.com/urruegg/frontier-envisioning/issues/9) is not part of
this correction.

### Process correction verification (24 November 2026)

The following is source-qualified engineering evidence, not human acceptance
or release approval. The early prose checkpoint and later controller checks
are distinguished rather than extending an old result to a new candidate.

| Checkpoint | Actual returned evidence and limits |
|---|---|
| Runtime #60, `0e1c389` | Specification and bounded correctness review PASS; source-qualified focused RED/GREEN and preservation/privacy evidence remain in SPRINT-011. |
| Renderer #62, `ccd72ce` | Specification and correctness review PASS. Current/recorded guidance, binding/readiness and real download semantics reviewed; not final L2. |
| Support #63, `da363ce` | Specification and correctness review PASS. Builder: 37 raster tests, 118 ontology/distribution tests and 77 self-test checks passed. Independent review: 37 raster tests, 14 example/CDM tests and two extracted/self-test probes using the verified existing ZIP. Counts describe separate runs, not an additive whole-product total. |
| Early parent G59 selector | One standard CSP case passed using an existing full-profile fixture. CI later exposed its stale legacy-table assumption after the current example changed. This is not fresh current-candidate proof; see the regenerated follow-up below. |
| Published 1.10.0 baseline | Downloaded manifest/ZIP hashes matched; existing independent tag-build outputs reproduced 4/4 artefacts against that manifest. Not a new build, a corrected-source reproduction of 1.10.0, or completion of #52 retention/merge. |
| Core correction, `2e9bfbd` | `python tools/dev.py check --strict`: ALL GATES PASSED; 858 unit/pipeline tests, 2,946 subtests and 199 DOM tests passed; seven platform/intentional skips. No missing optional tools; six existing ESLint warnings. This predates the separately approved #66 helper changes. |
| Approved #66, `6401da6` | Actual `approve-bounded-codeql-fix` answer and inline amendment recorded before implementation. Markdown download assertion RED then GREEN; exception-text safety already passed and remains regression evidence. Fourteen focused DOM cases passed; ordered specification/correctness reviews passed, including two independent DOM regressions. No alert suppression/dismissal or server-control change. |
| Fresh current-example G59 | After full regeneration, one standard CSP test passed. The assertion now requires unresolved/no-selected-table, the exact recorded unresolved choice and absence of the old table. Separate legacy coverage is retained; no binding/readiness threshold is weakened. |
| Post-helper local L2 | `python tools/dev.py site e2e --strict`: ALL GATES PASSED; all 76 Chromium tests passed, including G59 downloads, keyboard/CSP/reflow, ordinary value and Preview acknowledgement/privacy regressions. |
| Post-helper exact package | `ProcessGroundingDistribution` executed the actual isolated extracted candidate and passed; its printed plugin SHA-256 equals the normal distribution ZIP, `cedffe556b93176877b138da729e087ada7b2a5c88184ec990d1a411e39f5fa5`. Core/process/value work with FinOps removed; strict no-write, legacy/privacy and repeated-byte checks passed. |
| Repeat generation | Normal package/demo rebuilt without a converter or golden-ZIP substitution. Plugin ZIP, identity ZIP, generated-date-normalised HTML and all five process artefacts matched byte-for-byte/digest-for-digest. |
| Final reviewed-head gate and server analysis | [Draft PR #65](https://github.com/urruegg/frontier-envisioning/pull/65) records the exact final head, full gate summary and actual CI/CodeQL outcomes. Do not treat the earlier core checkpoint or a local test as the new head's server-analysis result. |

The finite named 1.10.1 raster profile preserves the measured **205 non-raster
inputs** and **223 PNG hashes**; historical profiles/assets/pins are unchanged.
The normal full-demo identity ZIP remains SHA-256
`e40b132d2e1d396ad7ee681d09931b3e35cd5728081cb01235b17396059cfdf9`.
This is the identity ZIP, **not** a final integrated plugin-package hash.

The controller's final `python tools/dev.py check` runs with `CI=true`
(strict mode) after the evidence and generator updates. Its returned summary
and exact-head CI/CodeQL results belong in PR #65; they are not assumed here.
The gallery retains ten generated captures and its current version/hashes.
Human-only [#52](https://github.com/urruegg/frontier-envisioning/issues/52)
manifest retention/merge and
[#8](https://github.com/urruegg/frontier-envisioning/issues/8) protected routing/
native controls remain pending. Cowork/manual tenant, source/entitlement/
permissions, licence, native-import, financial review, sharing and release
sign-off are separate. Bounded reviews do not waive them.

## 1.10.0 development candidate

This section records the development/verification context of **1.10.0**.
The [current release preparation](prd.md#1100-release-preparation) records the
normal-release metadata choice and separate human publication boundary.
The architecture was
approved on 12 November; local runtime gates were verified on 13 November 2026.
The [PRD candidate section](prd.md#1100-development-candidate) owns requirements,
release position and D35-01–D35-11. The
[idea](ideas/2026-11-12-agent-finops-baseline.md),
[approved spec](specs/2026-11-12-agent-finops-baseline-design.md),
[plan](plans/2026-11-12-agent-finops-baseline-plan.md) and
[SPRINT-007](sprints/SPRINT-007-agent-finops-baseline.md) govern
[#35](https://github.com/urruegg/frontier-envisioning/issues/35)/
[#36](https://github.com/urruegg/frontier-envisioning/issues/36).
[ADR-0028](adr/0028-versioned-agent-finops-baselines.md) remains **Proposed**,
not permission or accepted financial authority.

The engine, records/projection/CLI, build integration and renderer now have
reviewed implementation checkpoints in SPRINT-007. The local strict runtime
results below bind program source `5262db5`; exact archive/CI and remaining
human checks are recorded separately. They do not prove real prices,
authenticated owner authority or a published/deployed product.
All material from the 1.9.2 heading onwards, including historical B.9 results,
retains its original chronological meaning.

### Offline file boundaries

Only the brief's section 23 baseline-first slice belongs here. Retain eight
skills, seven non-FinOps GA wrappers and optional Preview `frontier-finops`.
Core/ordinary value, workshops and drafts must continue without importing or
calling FinOps, including on decline. Financial completeness gates build
handover only; non-numeric gaps are safe core output, not an automatic pass.

Use the existing Python 3.11+ standard-library, offline deterministic file
architecture. The files below are relative to
`plugin/skills/frontier-finops/`; this is not a new server/application layout.

| File/boundary | Candidate responsibility |
|---|---|
| `scripts/baseline_model.py` | Contract/reference validation, explicit gaps, Decimal parsing, source freshness and material-input fingerprint. |
| `scripts/baseline_calc.py` | Guarded deterministic arithmetic, typed rate/FX resolution, evidenced driver coverage, calculation receipts and integrity checks. |
| `scripts/baseline_records.py` | Draft seed/explicit migration, exclusive frozen versions, external review records and dated financial-handover evaluation. |
| `scripts/baseline_projection.py` | Audience/dependency projection and report shaping before Markdown/JSON/Blueprint serialisation. |
| `scripts/agent_finops.py` | Thin CLI over those modules; diagnostics and acknowledgement preflight before financial writes. |
| Existing `scripts/finops_preview.py` | Reuse `NOTICE`, `require_preview_ack`, `fingerprint`, `is_private` and `inherit_restrictions`; no alternative consent or privacy mechanism. |
| `examples/caldova-agent-baseline.json`, `references/baseline-sources.json` | Separate synthetic example and four dated concept-reference records, not commercial rates or copied articles. |
| Existing wrapper and renderer | Optional `agent_finops` projection, existing Canvas/Factory/Plan/FinOps views and gated exports; no independent browser financial engine. |

No ninth skill, new dependency, database, credential store or live service is
part of this boundary. D1 [#38](https://github.com/urruegg/frontier-envisioning/issues/38)
owns the engine; D2 [#37](https://github.com/urruegg/frontier-envisioning/issues/37)
owns integration; D3 [#39](https://github.com/urruegg/frontier-envisioning/issues/39)
owns preparation and final proof. The sole accountable human owner is `@urruegg`.

Actual integration decision D35-11 keeps combined ontology/baseline builds in
scope. Root Blueprint evidence and ontology-local source registers are not
silently treated as one namespace. A shared resolver works on a detached view,
retains actual consumed ancestry/classes/scopes and rejects ambiguous or
colliding identities during preflight before any output. Original inputs and
ontology references remain intact; unrelated agents/sources do not taint an
independent financial record.

### Offline flow and external trust boundary

```mermaid
flowchart LR
    C["Existing Agent Canvas"] --> D["Editable profile and baseline draft"]
    C --> W["Core workshop continues with non-numeric finance gaps"]
    D --> V["Validate scope, scenarios, units and sources"]
    V --> K["Calculate and bind receipt"]
    K --> F["Freeze version and material hash"]
    F --> R["Externally evidenced owner review of frozen content"]
    R --> H["Dated planning handover checks"]
    K --> P["Audience and dependency projection"]
    H --> P
    P --> O["JSON / Markdown / HTML: figures and financial exports Preview-gated"]
```

The profile links an existing agent ID to business, technical and finance
owners, outcome, demand, assumptions/exclusions/risks/confidence, measurement
and guardrails. Working drafts remain editable. A frozen version/hash binds
material profile, scope, quantities, scenarios, rates, FX, sources and privacy
ancestry. Receipts bind that material payload, dated evaluation context and
results; stale/mismatched receipts must reject before reuse.

Owner review is a separate externally evidenced decision naming actor, date,
evidence reference and the frozen version/hash. A lifecycle `approved` string,
workshop note, imported status or Preview acknowledgement cannot supply that
review. Material changes create a new revision without inherited review;
preserve earlier snapshots. Stale evidence blocks a new handover without
rewriting historical decisions.

**Offline review records are not authenticated financial authority,
tamper-proof storage, access control, budget/purchase approval or deployment
permission.** Hash binding detects content mismatch; it does not authenticate
the reviewer or secure storage. Valid structure, complete current pricing,
owner review and dated planning readiness are separate checks. Every in-scope
cost driver must have applicable current evidenced rates/required FX and valid
quantities, with model, review, measurement, guardrails and sharing satisfied.
No conditional unpriced exception exists.

### Calculation, evidence and legacy separation

The successor contract is `frontier-finops-baseline/1.0`, beside unchanged
`frontier-finops/1.0`. Reject unsupported schemas, duplicate/unresolved IDs and
ambiguous active legacy/successor cost sources. Explicit migration preserves
originals and source restrictions, yields a draft and inherits no approval.
Neither old CHF/FX semantics nor legacy value/NPV calculations are silently
reinterpreted. A separate `agent_finops` Blueprint projection must not merge
its totals into legacy `finops` or automatically copy them into the value case.

Use decimal strings or explicit `null` gaps, finite non-negative quantities
and rates, typed quantity/pricing units and blocks; booleans are not numbers.
Pricing-block and FX divisors are positive. Exactly low/expected/high each
have twelve monthly demand values. Demand and another referenced, sourced
cost/outcome uncertainty must actually vary and affect calculation dependencies,
not merely match a permitted name or multiply a final total.

Calculate monthly/annual recurring, one-time and first-year estimates from
the declared demand profile. Preserve supplied rate precision; final monetary
aggregation uses cents with `ROUND_HALF_UP` and
unit metrics to six decimal places. Per-run, successful-run and defined-outcome
metrics identify the same period and recurring/first-year basis as their costs.
Zero/missing denominators are unavailable with reasons, never zero/infinity.
Forecasts remain estimates; measured/allocated inputs retain basis, lineage
and explicit allocation policy.

CHF/EUR/USD are the initial currencies, one reporting currency per baseline.
Conversion requires an explicitly supplied pair, date and method. No price
ratio implies FX, no conversion rate is invented and no mixed-currency
portfolio aggregate is produced.

| Input/evidence state | Required reporting behaviour |
|---|---|
| Missing quantity, rate or required FX | Full total/dependent metrics unavailable: `null` plus status/reason, not zero/NaN/infinity. A known priced subtotal is labelled partial; with no priced contributions even that subtotal is unavailable. |
| Known usable supplied stale/unverified rate or explicit FX | D35-10 permits draft totals/unit metrics only as **PROVISIONAL — pricing evidence incomplete**, with source/date/gaps and distinguished verified/provisional contributions. An empty contribution group is unavailable, not a fictional zero. |
| Inapplicable/contradictory rate or invalid model | Explicit diagnostic; D35-10 does not make the input valid or remove a validation gap. |

The provisional allowance verifies neither actual prices nor financial
handover. Coverage is complete evidenced cost drivers over declared in-scope
drivers, not an invented monetary exposure percentage. Empty scope is not
complete, and omissions/exclusions need explicit reasons and review.
The supplied `driver_coverage` metric carries integer priced/in-scope counts,
status and reason across all applicable lines/periods and consumed rate/FX
source ancestry. Restricted dependencies withhold both counts, not a misleading
public-only ratio. The renderer displays this metric without counting drivers
or recalculating prices. Reviewed recurring-only scope does not require
out-of-scope one-time costs or replace unavailable amounts with zero.

### Preview and source-projection boundaries

Reuse the [full unchanged Preview notice](prd.md#current-boundaries-and-development-releasedecision-notes).
Every financial operation requires fresh actual current-scenario awareness
before operations/writes: CLI `--acknowledge-finops-preview` and keyword-only
API `acknowledge_finops_preview=False`, accepting actual boolean `True` only.
Forward consent within the current action chain only, never from persisted
JSON, installation, previous runs or a technical test flag.

HTML acknowledgement is independent, transient and per document; reload resets
it, without persisted consent. Figures and financial exports remain gated.
Technical test acknowledgement is not human consent, and a presentation gate
cannot protect embedded private bytes as access control.

Preserve `customer-shareable`, `customer-specific`, `internal-only` and
`validation-required` provenance, including legacy `internal`, `visibility`,
`src` and `content_src` ancestry. Unknown sharing fails closed. A template's
class is not automatic IP clearance; customer-specific output is only for
its authorised scope, not generic public distribution.

Resolve dependencies and project **before every JSON/Markdown/HTML
serialisation**, including nested notes, rate/source/FX evidence, outcome
metrics, aggregates, readiness and hashes. Withhold private-dependent values
and affected totals/evidence rather than reconstruct amounts from remainders,
substitute zero or call a public subset the full total. Derivative projected
reports are not authoritative baseline snapshots or importable approval.

### Existing views and handover

Canvas and Factory/Plan summaries show active baseline version,
pricing completeness, owner-review evidence, evaluation date and actionable
gaps. Core-only builds report shareable non-numeric gaps without FinOps.
Other readiness checks and declared build/release/operate history remain
independent; finance checks must not silently rewrite those stages.

Reuse FinOps for profile/discovery, scenarios, unit economics,
evidence/validation and export. Python owns validation/calculation. HTML
feedback proposes a new draft; it neither approves/mutates a frozen snapshot
nor duplicates authoritative financial arithmetic. Markdown/JSON come first,
retaining warning, currency, basis/formulas, assumptions, evidence dates and
incomplete/withheld states. The standard tracked Caldova demo stays core-only;
the distinct synthetic baseline illustrates mechanics, not real commercial
prices, commercial verification or human financial sign-off.

### Candidate B.9 verification

[AFB-01–AFB-12](specs/2026-11-12-agent-finops-baseline-design.md#9-testable-acceptance)
map to the [new PRD acceptance targets](prd.md#candidate-acceptance-targets).
Focused source checkpoints are not substituted for the full runtime gates.
The following local commands completed sequentially at `5262db5`:

| Command | Actual result |
|---|---|
| `python tools/dev.py check --strict` | `ALL GATES PASSED`: 711 tests passed, one expected unreleased-version skip, 2,355 subtests, 68 self-tests and 183 DOM tests. Lint had zero errors and six inherited warnings. |
| `python tools/dev.py site e2e --strict` | `ALL GATES PASSED`: 75 browser tests passed, with actual projected downloads and attached screenshots. |

These are local automation results, not CI or actual Cowork/tenant acceptance.
Legacy numerical/cache/Preview/privacy/value regressions remain covered.
DOM/browser proof covers core independence, navigation, gaps,
gated figures/exports, reload reset, feedback-not-approval, keyboard/focus,
both colour schemes and existing CSP/offline rules. Source-qualified reports
and exact command summaries are retained in SPRINT-007 and the draft PR.

Final proof must execute the new flow from the actual extracted eight-skill
plugin ZIP, not working-tree imports: refusal without acknowledgement,
acknowledged exports, record/receipt integrity and core with FinOps absent.
Inspect actual archive/source bytes, current inventory/allowlist, nested
privacy and checksums. Save all three handoff-file hashes, independently
rebuild core/distribution in fresh outputs and compare bytes. Do not
substitute a golden archive, previous counts or previous package results.

Task 8 must also compare protected/historical/profile/asset and product-document
suffix hashes against the read-only Task 0 receipt
`build/evidence/agent-finops-110-preservation.json`. Historical A.12/A.13/B.9
and prior candidate results are evidence of their own scope only.
Documentation-only metadata/link and suffix-preservation evidence belongs to
SPRINT-007. Archive-bound execution, repeat-build results and CI status are
recorded there separately, never inferred from the runtime table, package
version or a documentation check.

Actual Cowork installation, tenant/financial authority verification, manual
assistive-technology acceptance, external/IP clearance and human release
decisions remain separate. No protected label, milestone or formal review
is inferred; human-owned #8/#30 remain outstanding.

### Public grounding for this candidate

The approved spec records these four concept references as checked on
**12 November 2026**. This prose task performed no new public research.

| Reference | Scope and limit |
|---|---|
| [Microsoft: Unit economics](https://learn.microsoft.com/cloud-computing/finops/framework/quantify/unit-economics) | Business unit, supporting costs, allocation and measurement concepts; not verified pricing or implemented attribution/connectors. |
| [Microsoft: Azure pricing calculator](https://learn.microsoft.com/azure/cost-management-billing/costs/pricing-calculator) | Configured usage/rates produce estimates; agreement pricing may differ. Article example prices are not actual prices and revalidate no bundled rates. |
| [Microsoft: What is FOCUS?](https://learn.microsoft.com/en-us/cloud-computing/finops/focus/what-is-focus) | Billed/effective/list/contracted cost bases and quantity/pricing/currency distinctions; no importer or FOCUS conformance claim. |
| [FOCUS project](https://focus.finops.org/) | The site advertises specification 1.4 versus Azure generation 1.2. Specification versions and provider/API support are not equivalent. |

Only reference metadata/concepts belong here, not copied articles, price
figures or private input. Outside this slice remain the dedicated
Copilot Studio/GitHub harness/Foundry FinOps Agent blueprint factory, observed
actuals/reconciliation/recommendation closed loop, live FOCUS/Azure/M365/Agent365
connectors, authenticated approval service, database, deployed reference
implementation and purchasing/commitment/spend-limit/model changes.
No Azure deployment or HubWorks runtime loader is implied; the identity kit
is not Entra provisioning.

## 1.9.2 internal build candidate

**12 November 2026: unreleased internal candidate; version-only preparation
from merged `03e298e` ([PR #32](https://github.com/urruegg/frontier-envisioning/pull/32)).**
[Issue #33](https://github.com/urruegg/frontier-envisioning/issues/33),
the [candidate design](specs/2026-11-12-version-1.9.2-design.md),
[plan](plans/2026-11-12-version-1.9.2-plan.md) and
[SPRINT-006](sprints/SPRINT-006-version-1.9.2.md) govern this bounded build.
The [PRD candidate note](prd.md#192-internal-build-candidate) owns requirements
and release/decision authority.

All merged features and architecture remain unchanged: eight skills, seven
non-FinOps GA wrappers, optional requested process/ontology and bundled optional
acknowledgement-gated Preview FinOps. Core HTML, screenshots and starter-prompt
scope are retained. Fabric Preview, mapping/binding gaps, MOS3 `devPreview`,
private/IP boundaries and human-only #8/#30 are unchanged. Engineering output
or profile metadata labelled `preview` is not FinOps permission.

The complete 1.9.1 requirements, acceptance targets and design below still
apply. Their “current” wording and returned evidence retain their chronological
scope; the version number validates none of them anew. Historical A.12/A.13,
Part B/B.9 and the original inventory are not changed by this preparation.

Parent-returned preparation evidence: all 205 generated non-raster paths/hashes
matched the 1.9.1/A6 inputs before the named 1.9.2 profile was added. Three
expected RED cases were followed by 43 focused profile/documentation tests,
82 subtests and Ruff passing. Subsequent actual core and explicit Preview builds
each verified 205 inputs and 223 PNGs. Both retained the corrected A6 archive
SHA-256 `e40b132d2e1d396ad7ee681d09931b3e35cd5728081cb01235b17396059cfdf9`.
Rendered HTML identifies 1.9.2; core has no FinOps model, while the separate
acknowledged Preview output retains its limitations. The tracked HTML, five
real captures and manifest were regenerated and passed the fresh-output check.

Full strict L1/L2, repeated package builds, final digests and offline install
results are recorded in SPRINT-006, not inferred from earlier baselines. The 12 November
archive date is build provenance, not a release. Actual Cowork/Fabric/manual AT
acceptance and human publication/release/sharing decisions remain separate.

## 1.9.1 development intake

**11 November 2026 (+01:00): 1.9.1 is unreleased, not a release.** This block
owns current architecture and qualified technical verification. Document revision
1.3 is independent of plugin version. The next 1.7.1 block, original Part B,
B.9 historical results and 1.6.0 inventory remain unchanged historical evidence,
not the current view set, distribution inventory or fresh acceptance.
[PRD intake](prd.md#191-development-intake) owns the new requirements, acceptance,
development release notes and product decisions outside historical A.12/A.13.

Authority: [parent #25](https://github.com/urruegg/frontier-envisioning/issues/25),
[#28 process](https://github.com/urruegg/frontier-envisioning/issues/28),
[#26 FinOps](https://github.com/urruegg/frontier-envisioning/issues/26),
[#27 renderer](https://github.com/urruegg/frontier-envisioning/issues/27),
[idea/approval](ideas/2026-11-11-handover-1.9-preview-finops.md),
[design](specs/2026-11-11-handover-1.9-preview-finops-design.md),
[written plan](plans/2026-11-11-handover-1.9-preview-finops-plan.md),
[SPRINT-004](sprints/SPRINT-004-handover-1.9-preview-finops.md) and
[receipt](intake/handover-1.9.0.md). Design and plan approval do not accept these
Proposed ADRs or approve a release.

### Architecture and optional boundaries

One plugin registers eight skills: seven non-FinOps GA product wrappers,
including optional `frontier-process`, and bundled optional Preview
`frontier-finops`. GA is the maintainer's product designation, not a confidence
score, provider GA, tenant deployment, release or public/IP clearance.
MOS3 manifest `devPreview` stays unchanged; no Microsoft manifest fields are
invented. Preserve dated Fabric ontology/agent/operations Preview and unchecked
mappings. [ADR-0026](adr/0026-process-ontology-fabric-iq.md) and
[ADR-0027](adr/0027-cdm-grounding-and-data-products.md) remain Proposed; the latter
is CDM/data products, not a FinOps decision.

`frontier-process` seeds and validates local models, emits normalized JSON,
Turtle, ontology design, data-agent and product documents, and applies requested
ontology data to the blueprint. Errors or strict warnings fail before publishable
writes. Customer projection covers internal-derived descriptions, bindings,
instructions, products, rules, metrics, operations and promoted feedback before
final exports. Shared PRD/risk identity and privacy invariants remain intact.
The map catalogue's eleven unverified F&O entries differ from the integrated
model's six mappings to verify and Employee binding gap. CDM/Dataverse origins
do not make all Dynamics 365 mappings verified. Native Fabric import, current
availability and data-agent/operations behaviour require manual tenant checks;
local files and Turtle byte parity do not prove them.

The default core lazily avoids FinOps imports/invocations. Value-only, identity,
blueprint, design and process need no FinOps module. Requested-but-missing
FinOps is an explicit error; decline or unrequested absence continues core with
honest budget gaps and accountable owners. Keep legacy embedded Preview
originals unchanged; declined work uses clean core/ordinary non-FinOps inputs,
not cached Preview value. D2 does not automatically strip old fields; no
`--no-finops` or cleansing flag exists. Do not remove provenance or relabel GA.

Before any cost seed/calc/apply, recommendation or figure, show:

> Frontier FinOps is Preview. Its grounding and cost model are not GA and need refinement. Results are provisional planning estimates, not validated pricing, budget approval or purchase/commitment advice. Verify rates and assumptions independently before decisions.

Loading to explain limitations is permitted. Actual current-scenario confirmation
precedes each top-level `--acknowledge-finops-preview` invocation; operational
APIs default keyword-only `acknowledge_finops_preview=False`. The wrapper forwards
acknowledgement only inside one action chain. New scope/model/rates/grounding or
invocation requires renewed confirmation. Installation, old JSON/notes, a GA
claim, a calculation request or previous run is not consent. Technical caller/
current-invocation metadata is not independent human approval. Pure arithmetic
helpers are not permission to operate a model.

Model/rate/source fingerprints and scenario provenance accompany Preview
outputs; cache/model/rates mismatch requires fresh calculation before apply.
Limitations follow actual costs, ROI/NPV/unit costs, assumptions, comparisons,
PRD/design and exports, including legacy/imported FinOps. Missing costs are not
zero, validated ROI or an automatic budget/readiness pass. Independently verify
prices, terms and assumptions; the budget owner remains accountable.

### Browser and developer profiles

Browser acknowledgement is fresh, independent of script acknowledgement and
document-local, not localStorage. Reload resets it and the warning persists.
Flat/nested results, linked assumptions and cost-derived PRD/value summaries
are gated. Ordinary own non-FinOps value stays available. Private components,
rankings and outcomes are withheld, not zero; never recover `internal_notes`.
This presentation gate is not encryption or access control over embedded data.

Optional Ontology is in Design; FinOps is optional Preview in Build. Core with
Ontology can have seventeen views, not the old seventeen-view set; explicit
Preview can exercise eighteen. Route identity matters, not just totals.
Default `python tools/dev.py demo` and normal `build/site` stay core-only.
The explicit developer profile is:

```text
python tools/build_demo.py --out build/demo-finops-preview --with-finops-preview --acknowledge-finops-preview
```

This technical test flag is not human pricing approval. Parent reports that
DOM fixtures use `BLUEPRINT_PREVIEW_HTML`; browser preparation isolates
`build/site-e2e` with core/Preview HTML and real hashed CSP, using
`FRONTIER_SITE_DIR` for the child root. No deployment or CSP disabling is implied.
The default complete bundle allowlist is fifteen entries, including four
ontology documents; explicit Preview demo/cost JSON and internal analysis/intake
remain excluded. Final skill-file count is measured after D4, not a stale
73/84-file claim.

### Returned development verification, not final acceptance

The following is parent-returned evidence, not execution by the prose worker.
It is bounded by the stated source/commit and is not new B.9 historical evidence.

| Checkpoint | Qualified evidence |
|---|---|
| D0 `e7e4db5` | Exact 279-file receipt digest `904538ec9930aad2d3aa5e8067023f4a7230d46a5696faef7836896b444a01e9`; 241 protected/fixture hashes unchanged at last verification |
| D1 `f5e08f2` | SPEC PASS / QUALITY CLEAR; 111 tests, 398 subtests; 27 entities, 33 relationships, 126 properties, nine sources, four data agents/four semantic models; 18 data plus one knowledge product; five outputs deterministic under four hash seeds; strict pre-write/privacy tested |
| D2 `d763833` | SPEC PASS / QUALITY CLEAR; 81 D2 tests/508 subtests, combined 197/906; fresh acknowledgement, lazy core, cache/provenance, private-component/selection matrix and named-variable fingerprint coverage |
| D3 `c64a815` | SPEC PASS / QUALITY CLEAR; 75 DOM/61 browser tests reported on frozen source; independent review added 16 DOM/two hosted checks plus 31 old DOM/three Turtle variations for byte parity/determinism; real CSP/axe, no new WCAG waiver |
| Parent pre-D4 strict L1 at `c64a815` | `python tools/dev.py check --strict` ended `ALL GATES PASSED`: 394 tests, one expected unreleased-manifest skip, 1337 subtests, 48 self-tests, 75 DOM; six existing ESLint warnings, zero errors; not the post-doc check |
| Parent runner `ecdfdc8` / `e61bc6a` | Isolated core/Preview fixtures with real CSP; 39 tools/site tests and four subtests pass; actual HTTP 200/CSP verified and helper stopped |
| Parent finite raster evidence | 205 verified identity inputs/223 PNGs; original assets/profile unchanged; actual A6 ZIP `e40b132d2e1d396ad7ee681d09931b3e35cd5728081cb01235b17396059cfdf9` in both profiles; current finite 1.9.1 pin `d91044f03bb34f6559eddc8debf035a5d3aa697d7800d723a700528b23004453` |

Four light/dark 1440/320 screenshots are reported in the Playwright report.
The 61-browser result is not exhaustive Preview AA evidence: acknowledged PRD/
use-case detail lacked direct axe coverage and portfolio coverage was desktop
only. Parent reports a disjoint tests-only 32-state matrix in progress across
light/dark, 1440/320, four views and before/after acknowledgement; its final
counts/results belong to D5, not this pre-D4 checkpoint.
These are not manual Fabric import, AT certification or live Cowork proof.
Before D4, the parent's four-scenario read-only reference/pressure simulation
found contradictory/missing instructions and safely flagged the gaps; it did
not execute unsafe operations or validate live Cowork. Post-edit rerun, strict
docs/checkrepo/maturity/product contracts, final L1/L2, advisory review and D5
twice-built digests/offline installer/private guard remain pending.
Candidate handoff evidence is not final distribution acceptance. No merge,
tag/release, deployment, public visibility or IP clearance is claimed.

## 1.7.1 development intake

**Received 1.7.0 features are selectively integrated as unreleased 1.7.1;
not a release.** The [current PRD intake](prd.md#171-development-intake),
[approved design](specs/2026-11-10-handover-1.7-intake-design.md) and
[written plan](plans/2026-11-10-handover-1.7-intake-plan.md) govern this delta.
[ADR-0025](adr/0025-four-part-journey-structure.md) records the received rationale
with Proposed status; the [sprint](sprints/SPRINT-003-handover-1.7-intake.md)
records execution evidence and remaining gates. Part B, its historical results
and the original inventory below are preserved, not replaced by the incoming
combined document.

### Four-part navigation and workshop outputs

| Part | Views |
|---|---|
| Vision | Overview, Org model, Blueprint, Journeys, Use cases, PRD |
| Design | Agents, Agent identity, Target architecture, IT readiness |
| Build | Roadmap, Plan, FinOps |
| Workshops | Attendees, Discovery, Risks, Evidence |

The seventeen-view rail and breadcrumb take optional labels/descriptions from
`parts`. Existing route IDs and older blueprints remain usable. The PRD view
downloads Markdown and records `prd:scope`; use-case risk links select the
register, while Roadmap and Agent Factory link to Plan. Notes stay in browser
storage until the feedback file is exported and merged.

### Canonical Python models and retained identity

`prd_model.py` is identical in frontier-blueprint and frontier-solution-design.
The HTML's embedded `prd` and scaffolded `design/prd.md` use the same derivation:
problem/provenance, scope, personas, functional/non-functional requirements,
acceptance, KPIs, business value, dependencies, risks, decisions, release plan
and Definition of Ready. Authored problem, goals, exclusions, exit test, release
plan, status and owner survive rebuilds. IDs are allocated from the full
blueprint's canonical agent order before subset selection; filtering must not
renumber the surviving requirements.

`risks.py` combines use-case risk points, blocked readiness items, canon and
authored/workshop risks. Finite integer likelihood/impact values from 1 to 5
produce score and level; booleans and invalid feedback are rejected/reported.
Normalised `risks.source_ids` retains current source bindings and retired IDs;
each bound risk carries `source_key`. Source changes reserve the old identity
rather than assigning its verdict to a different risk. Workshop-owned records
survive rebuilds with separate content provenance (`content_src`). Keep this
normalised history: discarding it cannot guarantee old ID-only feedback identity.

Attendee contributions carry text, source IDs and transcript timestamps, with
sessions and focus links. The seed uses evidenced transcript speakers; missing
evidence is flagged, never fabricated.

### Plan, privacy and preserved hardening

`factory.board` groups computed stages under Idea, Design, Build and Deploy.
The Plan view uses the existing eight handover checks, journey/MVP filters,
identity cards, owner/readiness/next-step values and WIP limits. Its CSV download
quotes delimiters, newlines and Unicode and handles spreadsheet formula prefixes.
It is handover data, not a live Azure Boards/GitHub Projects connector, a native
compatibility certification or permission to build/deploy.

For customer generation, resolve bound risk visibility **before** source
scrubbing, including promoted legacy workshop risks. Scrub internal-only objects
and content provenance, discard cached derived PRD fields, then derive final
risks and PRD from scrubbed sources. Embedded data and downloadable Markdown
must not retain internal-derived content merely after removing its source ID.
Attendee contributions follow the same evidence boundary.

Retain the A6 catalogue correction, modal/inert/focus lifecycle, roving tabs,
pressed filters, SVG controls, adaptive text contrast, bounded sticky layout,
targets and narrow reflow. Original brand/icon and release/raster bytes remain
historical evidence. The finite 1.7.1 raster-input profile is verified separately;
it does not replace original hashes or prove a release.

The repository remains private at `urruegg/frontier-envisioning`; development
distribution remains Microsoft internal. Keep the shared recursive pre-write
byte/ZIP guard, eleven-entry complete-bundle allowlist and analysis/intake
exclusions. Customer scrubbing, WIP/readiness and metadata are not external/IP
clearance. Final strict L1, integrated review, finished distribution/install-plan
acceptance and manual Cowork/assistive-technology checks remain separate;
no installation, publication or deployment is claimed here.

## Part B — Solution Design

## B.1 Architecture overview

```
Solution engineer ── natural language ──▶ Copilot Cowork (orchestrator)
                                             │ loads skills by intent
   ┌─────────────────┬─────────────────┬─────┴───────────┬─────────────────┬─────────────────┐
   ▼                 ▼                 ▼                 ▼                 ▼                 │
 frontier-         frontier-context- frontier-         frontier-solution-frontier-agent-   │
 envisioning       discovery         blueprint         design            identity          │
 (method, phases,  (Work IQ +        (seed, hypothesis,(PRD, solution    (names, colours,  │
  gates)            transcripts)      build, customer   design, ADRs)     icons, kit,       │
                                      version, merge)                     stamping)         │
   │                 │                 │                 │                 │                 │
   │      Microsoft 365 tools (Work IQ)        Python scripts (standard library, sandbox)    │
   │      calendar · transcripts · search · Teams · OneDrive · web                           │
   ▼                 ▼                 ▼                 ▼                 ▼                 │
  working/frontier/<slug>/  ──publish──▶ output (deliverables) ──keep──▶ OneDrive Documents/Cowork/frontier-envisioning/<slug>/
                                            │
                                            ▼
                       <Customer> Frontier Company Blueprint.html  (offline, any modern browser)
                       └─ workshop notes in browser storage ─ export ─▶ feedback.json ─▶ merge
                       <Customer> - agent identity package v1.0.zip  (customer repository and release pipeline)
```

The plugin follows the principle it recommends to customers: **the deterministic part is a script, the judgement is the model's.** Scripts validate, normalise, seed, render, merge and scaffold, the same way every time; Cowork reads the evidence, writes the hypothesis and completes the design.

## B.2 Components

### B.2.1 Skills

| Skill | Responsibility | Triggers (examples) | Delegates to |
|---|---|---|---|
| frontier-envisioning | Method, phase detection, gates, engagement folder, agenda | "prepare the Frontier envisioning for …", "what is next in the … envisioning" | the four skills below |
| frontier-context-discovery | Work IQ and transcript discovery; context pack; evidence log | "gather the customer context for …", "analyse the workshop transcript for …" | meeting-intel for plain recaps |
| frontier-blueprint | Seed, hypothesis authoring, build, customer version, feedback merge | "build the Frontier blueprint for …", "update the blueprint with the workshop feedback" | html skill for plain pages |
| frontier-solution-design | PRD, solution design, ADRs, design repository | "write the PRD for the … MVP", "design the target architecture for …" | docx agent for Word output |
| frontier-agent-identity | Brand discovery, identity seed, review, kit build, validation, stamping, identity in the blueprint | "create the agent identity kit for …", "agent naming convention", "build the identity kit demo for Caldova" | image generation for logos and pictures |
| frontier-value-case | Value tree, assumption register, calculation, blueprint apply, workshop merge | "build the value case for …", "ROI in CHF for the MVP agents", "update the value case with the workshop feedback" | sales skills for CRM deal business cases |
| frontier-finops | Usage model, cost lines, purchase options, scenarios, guardrails, rates | "what will the agents cost per month", "Copilot Credits for …", "pay-as-you-go, packs or P3?" | Azure Cost Management for non-agent spend |

Each SKILL.md carries trigger phrases, a "Do NOT use … use X" exclusion, a "When NOT to Use" section, a Quick Start, a numbered workflow naming the tools, an output format, guardrails and failure handling.

### B.2.2 Scripts

| Script | Input | Output |
|---|---|---|
| `parse_transcript.py` | .vtt, .txt/.md, .docx, saved JSON transcript | Turns (speaker, start, end, text), speaker stats, signals by category |
| `context_pack.py validate / render` | `customer-context.json` | Errors, warnings, coverage gaps, stats; evidence log markdown (internal or customer) |
| `seed_blueprint.py` | Context pack + `blueprint-defaults.json` | Blueprint seed with evidence, journeys, KPIs, systems, leaders, use cases, next steps, the Hub canon and `_todo` |
| `build_blueprint.py` | Blueprint JSON + template | Normalised JSON, HTML, build report; customer version with `--audience customer` |
| `canon.py` | Blueprint + `blueprint-defaults.json` | The Innovation Hub canon added without overwriting (Agent Factory, landing zone, canon ADRs, IT readiness, digital feedback loop) |
| `workflow.py` | Agents' canvases (used by the build) | Each agent's workflow: authored ones checked and given node ids, missing ones derived from the plan (`derived`) |
| `merge_feedback.py` | Normalised blueprint + feedback export(s) | Next blueprint version with statuses, notes, answers and workshop evidence |
| `scaffold_design_docs.py` | Normalised blueprint (+ MVP ids) | `prd.md`, `solution-design.md` (with each MVP workflow), `adr/ADR-000n-*.md`, `it-readiness.md` |
| `install/prepare_install.py` | The extracted package | Verification (checksums, names, unexpected files) and the install plan: skills, file counts, new/update/reinstall, the copy calls |
| `read_office_theme.py` | Customer-authored Office file | `brand.json`: theme colours, fonts, named colours with evidence ids |
| `seed_identity.py` | Blueprint (+ brand) | `agent-identity.json`, `palette.json`, `seed-report.md` |
| `make_kit.py` | Reviewed config and palette | The identity kit folder and zip; build, validation and unit-test results |
| `apply_identity.py` | Blueprint + kit | Blueprint JSON with `identity` per agent (names, icons per environment, outline, technical names) and the Agent identity page data; optionally the kit's journey colours |
| `build_with_identity.py` | Blueprint (+ customer theme, or the reviewed identity) | Blueprint HTML with the Agent identity page, the identity kit folder and zip, and a JSON summary |
| Kit: `build_identity_assets.py`, `validate_identity.py`, `stamp_identity.py`, `raster.py`, `import_fluent_glyphs.py` | Kit config | Names, icons, cards, visuals, docs, catalogue; validation report; stamped `bot.xml`; PNG rendering; glyph import |
| `seed_value.py`, `value_calc.py`, `apply_value.py`, `merge_value_feedback.py` | Blueprint, value.json, finops.json, feedback export | Value case seed; results (views, NPV, ROI, payback, break-even, sensitivity, ranges); business value in the blueprint; verdicts merged |
| `seed_finops.py`, `finops_calc.py`, `apply_finops.py` | Blueprint, value.json, finops.json, rates file | Cost model seed; cost lines, unit economics, purchase options, scenarios, guardrails, lessons; the FinOps page data |
| `tools/selftest.py` | Bundled examples | Pass/fail of 34 end-to-end checks, including the identity kit, the value and FinOps golden test, the one-step build and an install simulation |
| `tools/build_package.py` | Repository | Install package (chat install and organisation catalogue), source zip, `install/plugin-install.json`, checksums |

### B.2.3 Knowledge files

| File | Content |
|---|---|
| `method.md` | Phases, artefacts, gates, timeline, one-day agenda, roles, naming |
| `hairo-model.md` | HAIRO rings, role card, nine-section role profile, hybrid-organisation blueprint, mapping to Microsoft's Frontier Firm |
| `work-iq-playbook.md` | Search recipes, windows, transcript reading, visibility rules, deduplication, completeness checklist |
| `context-pack.md`, `question-bank.md` | Context schema; discovery questions by category, journey type and operating model |
| `authoring-guide.md`, `blueprint-schema.md` | How to write the hypothesis (autonomy, workflow-first, declarations, canvas, scoring, journey pattern library); every blueprint field |
| `frontier-reference-architecture.md`, `design-rules.md` | Microsoft Frontier layers, components, patterns, availability with sources; platform commitments, enforcement layers, identifiers, repository layout, ADR template |
| `identity-method.md`, `brand-discovery.md`, `kit-reference.md`, `glyphs.json` | Naming rule, environments, technical names, colours and icons with Microsoft sources; brand sources and the brand file; kit layout, config fields, commands, validator checks; 61 glyphs (37 Fluent UI System Icons, 24 Frontier glyphs) with keywords |
| `blueprint-defaults.json` | Hub canon used by the seed: governance, Intelligence Resources, security, knowledge, build and run, foundation, architecture layers, patterns, horizons, discovery bank |

## B.3 Data model

| Object | Schema | Key identifiers |
|---|---|---|
| Context pack | `frontier-context/1.0` | Sources E01…, facts F001…, journeys, stakeholders, systems, KPIs, constraints, ideas, decisions, actions, open questions |
| Blueprint | `frontier-blueprint/1.0` | Journeys D1…, leaders L1…, lead agents D1-LEAD, specialists D1-A01…, use cases UC01…, questions D1-Q01…, evidence E01… and workshop evidence W01…; workflow nodes n1… per agent |
| Workshop feedback | `frontier-blueprint-feedback` 1.0 | `validations["agent:D3-A05" or "uc:UC09"]`, `discovery["D3-Q02"]`, blueprint id and version |
| Design | Markdown | FR-0001…, NFR-0001…, AC-001…, D-01…, TD-01…, ADR-0001… |
| Engagement | `engagement.json` | Customer, slug, phase, workshop date, blueprint version, identity version, files, updated |
| Brand | `frontier-brand/1.0` | Theme slots, fonts, named colours with sources, optional journey colours, evidence E… |
| Agent identity | `frontier-agent-identity/1.0` | Agents keyed by blueprint id (D3-A05, D3-DATA); tokens `po`, `domain`, `scope`; `derived` names per environment; decisions N-1…, evidence |
| Palette | `frontier-agent-palette/1.0` | Journey colours with glyph, contrast and tints; environment bands; status styles; UI colours and fonts |
| Glyph library | `agent-glyphs/1.0` | Glyph name, source (fluent or frontier), keywords, filled and regular geometry |

Identifiers are allocated once and never reused. The blueprint id and version tie feedback to the version that was shown.

## B.4 Process flows

### B.4.1 Discovery

| # | Actor | Step |
|---|---|---|
| 1 | Cowork | Resolve customer, scope, workshop date; compute the window |
| 2 | Tools | Calendar view → meetings with the customer |
| 3 | Tools | Transcript list and transcript per meeting (403/404 final) |
| 4 | Script | `parse_transcript.py` per transcript → turns and signals |
| 5 | Tools | Microsoft 365 search: mail, chats, files; Teams messages; web |
| 6 | Cowork | Register sources with visibility; write facts with citations; fill journeys, stakeholders, systems, KPIs, constraints, ideas, open questions |
| 7 | Script | `context_pack.py validate` → fix errors; close or list gaps |
| 8 | Script | `context_pack.py render` → evidence log |
| 9 | Cowork | Publish; offer to keep the engagement folder |

### B.4.2 Blueprint build

| # | Actor | Step |
|---|---|---|
| 1 | Script | `seed_blueprint.py` → seed with canon and `_todo` |
| 2 | Cowork | Write the hypothesis per the authoring guide (stages, personas, lead and specialists, seam, scores, MVP canvases and declarations, mission, outcomes, flows, decisions) |
| 3 | Script | `build_blueprint.py` → canon completion, agent workflows (checked or derived from the plan), errors and warnings → fix → HTML and normalised JSON |
| 4 | Validator | HTML validator (self-contained, accessible markup) |
| 5 | Script | Customer version with `--audience customer` when anything leaves Microsoft |
| 6 | Cowork | Publish; reply with journeys, agents, MVP candidates, open questions |

### B.4.3 Workshop capture loop

| # | Actor | Step |
|---|---|---|
| 1 | Facilitator | Presents views; records verdicts on agents and use cases, answers and notes on questions (stored per blueprint id and version in the browser) |
| 2 | Facilitator | Exports `<customer>-workshop-feedback.json` at the end of each block |
| 3 | Script | `merge_feedback.py` → statuses, notes, answers, workshop evidence W0n, version 0.2 |
| 4 | Cowork | Adds transcript evidence; updates the hypothesis; rebuilds; sets `validated` when confirmed |

### B.4.4 Design

| # | Actor | Step |
|---|---|---|
| 1 | Script | `scaffold_design_docs.py` → PRD, solution design, ADRs with `[To complete]` markers |
| 2 | Cowork | Completes from evidence or open decisions; verifies availability; adds ADRs |
| 3 | Cowork | Publishes markdown; optionally Word documents through the docx agent or a design repository |

### B.4.5 Agent identity

| # | Actor | Step |
|---|---|---|
| 1 | Cowork | Collects brand sources; `read_office_theme.py` on a customer-authored file → `brand.json` with evidence ids |
| 2 | Script | `seed_identity.py` → config, palette and seed report (shortened names, colour adjustments, glyph choices flagged) |
| 3 | Cowork + user | Review: PO tokens, natural domains for shortened names, MVP names, colours, prefix; decisions N-1 to N-6 with owners |
| 4 | Script | `make_kit.py` → copy kit, build names, icons, cards, visuals, docs, catalogue → validate → unit tests → zip |
| 5 | Script | `build_with_identity.py` (frontier-blueprint) → identity in every agent and the Agent identity page; every blueprint build runs steps 2, 4 and 5 as a proposal |
| 6 | Customer | Copies the package into the repository; the pipeline validates on pull requests and stamps names and icons before packing |

## B.5 Blueprint HTML design

**Rendering.** One HTML file: inline CSS (about 63 KB), a vanilla JavaScript renderer (about 237 KB, no libraries) and the blueprint as a JSON island (`<script type="application/json" id="bp-data">`). The build escapes `<`, `>`, `&` and line separators in the JSON, so data can never close the script element; the renderer creates every element with DOM APIs and text nodes, never by injecting data as HTML. The raw template, opened without data, shows how to build it.

**Views and navigation (1.4.0).** Fourteen views in three parts along the Innovation Hub journey: Vision (Overview, Org model, Blueprint, Journeys with the Agent Factory, Attendees), Design (Agents, Agent identity, Target architecture with four tabs, Use cases with a detail page, IT readiness, FinOps), Workshop (Discovery, Roadmap, Evidence). Earlier releases: ten views in three parts (Vision, Design, Workshop) on a left rail; journey tabs on journey-specific views; deep links by hash (`#/agents/D3-A05`); arrow keys move between views; a pager at the end of each view; a drawer for role cards, role profiles, evidence and use cases (Escape closes, focus returns).

**Digital feedback loop (1.5.0).** The Overview draws the loop as one SVG (1200 × 700): the four areas as cards in the corners (Engage customers top left, Optimize operations top right, Empower employees bottom left, Transform products bottom right; colour of the first linked journey), Microsoft IQ as a circle in the centre with the four layers as chips, a human-approval band and the trust line (Microsoft Entra, Microsoft Purview, Microsoft Agent 365), and a dashed outer ring with direction marks for the loop. Each area has three curves to the centre: signal (card to Microsoft IQ), action (Microsoft IQ to card, with an approval gate at 30 % of its length) and outcome (dashed, card back to Microsoft IQ). The animation is SVG SMIL (`animateMotion` with key points), one 8-second cycle per area, offset by 2 seconds in clockwise order: two signal dots, an action packet that waits at the gate, an outcome dot; the centre pulses when a signal arrives. No script runs the animation, so the hosting policy needs no change; the pause button calls `pauseAnimations()`, reduced motion keeps the diagram still, print hides the particles. A click or Enter on a card selects the area: the chips of the layers it does not use dim, its curves thicken and the panel below lists its signals, actions and outcomes from the data.

**Agent workflow (1.6.0).** Under the trigger canvas, full width, the agent's workflow on a dark canvas with a dotted grid, like the Copilot Studio workflow designer: a bar (name, Draft, "Derived from the plan", AI, deterministic and human step counts), the Add panel with the eleven designer node types as legend and highlighter, the canvas and a floating properties panel. The layout runs the main path left to right from the trigger to the desired outcome (nodes 196 × 60, gap 40); If/Else, Classify and Human review nodes grow a pill per path, and their branches run on lanes below that rejoin the next step or end at an end node; loops and scopes are dashed containers around their steps; notes sit above their step. The overview folds the path into rows of at most 960 pixels with orthogonal wrap edges; the designer row keeps one line. Nodes are SVG groups with a role, a label and a tab stop in flow order (Enter opens, Escape closes); icons are the agent's identity icon, Microsoft product icons for Copilot Studio, Microsoft 365 Copilot and connector systems, otherwise the plugin's own glyphs. Print uses a light canvas without the panels.

**Org model layout.** The SVG (1000 × 1000) places human leaders in the centre (up to seven on a small circle), lead agents on an inner ring (radius 165) at the middle of their journey's arc, and specialists on an outer ring (radius 292). Journey arcs (radius 440) are sized by the number of specialists, with gaps between journeys and labels on text paths (flipped on the lower half so they stay readable). Labels run radially outward and wrap to two lines; lead labels sit on the inner side for top and bottom journeys and below the node otherwise, so they never cross the specialist ring. Dashed outlines mark planned positions, a halo marks MVP candidates, badges show the autonomy level, dimming shows the journey filter. The reveal control mirrors the HAIRO showcase: human-led → lead agents → agent teams.

**State.** Workshop notes and verdicts are stored in browser storage under `fbp:<blueprint id>:<version>`, so a new version starts clean and an old export cannot be applied to the wrong version. Export produces JSON for the merge script and plain text for minutes.

**Theming and accessibility.** CSS custom properties with light and dark schemes; accent and journey colours from data; logical properties for right-to-left support; ARIA roles and labels on interactive SVG nodes; visible focus; print rules that hide navigation.

**Unreleased 1.6.1 accessibility implementation (#7).** The drawer remains a
labelled `div` dialog, not a native `dialog`. Closed markup is `hidden`, `inert`
and `aria-hidden="true"`; an open drawer exposes `aria-modal="true"`, focuses
Close and contains Tab/Shift+Tab among visible, enabled, non-inert stops.
Opening snapshots each background element's existing inert state, then makes
the page, rail and skip link inert. Replacing drawer content preserves the
outer trigger and snapshot. Closing restores those exact prior states and
returns focus to that trigger, or the view if the trigger is unavailable.
The drawer becomes inert immediately; its delayed hide preserves normal
motion, is cancelled on rapid reopening and is immediate for reduced motion.

Journey, architecture and factory tabs have named tablists, roving tab stops
and labelled panels. Arrow/Home/End activation restores focus after rendering
without changing the intended route. Global view shortcuts retain input,
modifier and drawer guards; default agent deep links remain intact.
Org/ADR filters use `aria-pressed`, not tab selection. Interactive SVG roots
use labelled groups so their keyboard-operable children remain exposed.

Rendered text uses the higher-contrast black/white foreground on validated
opaque data-colour fills, or neutral ink on neutral panels. Brand values,
swatches, journey cues and Microsoft icon artwork are preserved. Filtered
Org/portfolio labels and filled backgrounds remain fully opaque; dimming is
restricted to decorative strokes, restored on keyboard focus. Checked target
families have at least 24 × 24 CSS pixel hit areas. Narrow rules wrap the banner
and min-content columns and stack affected grids at 320px; diagrams and tables
retain local scrolling. There is no global overflow-hiding workaround.

**Agent identity.** When agents carry an `identity` (from the identity kit), the journey view, the agents view and the role card show the agent's icon and its display names per environment. Icons must be base64 SVG or PNG data URIs (checked by the build and the renderer); anything else is ignored.

**Landing zone and factory (1.4.0).** The landing-zone diagram is computed for any number of journeys (width 1200): the tenant, identity, policy and front-door areas; the platform landing zone with four shared services; one agent landing zone per journey with its environments, data classes and agent icons, flanked by the sandbox and the Agent Factory; the systems of record, building blocks, vendor agents and retired agents. An agent's factory stage is computed in the browser from its lifecycle text and the eight handover checks, so nothing is stored twice. Product icons are looked up by key or by text rules and embedded only when used.

**Size.** The Caldova example (4 journeys, 23 agents, 16 use cases, 27 questions, 7 sources) renders to about 204 KB without identity; with the identity of 27 agents (icons per environment and the Agent identity page) about 360 KB. Release 1.6.0: the Caldova demo with its five journeys, 29 agents, identity, product icons, value case, FinOps page, feedback loop and two workflows renders to about 764 KB; the empty template is about 302 KB.

## B.6 Grounding in Microsoft's Frontier architecture

The target-architecture view and the solution design use the Hub canon, an Innovation Hub synthesis of Microsoft guidance (Microsoft does not publish this exact stack; the components are Microsoft's):

| # | Layer | Microsoft components |
|---|---|---|
| 0 | Journey & operating model | Work Trend Index guidance (agent boss, human-agent ratio, phases), collaboration patterns, Agents hub adoption patterns |
| 1 | Experience & channels | Microsoft 365 Copilot and Cowork, Teams, Outlook, Microsoft 365 Agents SDK |
| 2 | Orchestration & agents | Copilot Studio (multi-agent, A2A, workflows), Foundry Agent Service, Microsoft Agent Framework, Power Automate |
| 3 | Knowledge & context (IQ) | Work IQ, Fabric IQ and Fabric data agents, Foundry IQ on Azure AI Search, web grounding |
| 4 | Tools & actions | Power Platform connectors, MCP servers, Foundry toolboxes, A2A, governed access layers to systems of record |
| 5 | Models | Foundry model catalog and router, model choice in Copilot Studio |
| 6 | Identity, security & governance | Microsoft Entra Agent ID, Microsoft Agent 365, Microsoft Purview, Microsoft Defender, environments and DLP |
| 7 | Observability, evaluation & operations | Foundry Control Plane, Copilot Studio analytics and evaluations, Azure Monitor and Application Insights, Copilot Credits and cost alerts |
| + | Approval seams | Copilot Studio request-information step, Agent Framework tool approval, Teams approvals, Cowork checkpoints |

Design guidance carried into every blueprint and design: use the lowest complexity that works and go multi-agent only for security boundaries, separate owners or planned growth (Cloud Adoption Framework); choose the orchestration pattern per step (sequential, concurrent, group chat, handoff, magentic — Azure Architecture Center); build in a SaaS agent, Copilot Studio or Foundry by fit; one identity, owner and registry entry per agent; human oversight of high-impact actions stays with the customer.

The HAIRO frame maps onto these concepts: human-led centre ↔ agent boss and phase 3 of the Frontier Firm; Intelligence Resources ↔ IT and HR managing digital labour, with Agent 365 and Entra Agent ID as registry and identity; approval seam ↔ human-in-the-loop gates; knowledge scoped per agent ↔ Microsoft IQ with permission-aware grounding.

The autonomy levels used in blueprints (Assist, Act with approval, Act within guardrails) are a Hub synthesis anchored in the Cloud Adoption Framework's productivity, action and automation agent types and the Agents hub risk tiers; they are labelled as such.

Availability snapshot (22 October 2026, per sources): Microsoft 365 E7 and Agent 365 generally available since 1 May 2026; Entra Agent ID generally available; Copilot Cowork generally available since 16 June 2026; Copilot Studio multi-agent orchestration and A2A generally available since April 2026; Agent Framework 1.0; Microsoft IQ and the Work IQ APIs available since June 2026; Foundry IQ and Foundry Control Plane partly in preview; web grounding to verify. The full table and sources are in `frontier-reference-architecture.md`.

## B.7 Security and privacy design

| Concern | Design |
|---|---|
| Whose data | Only the user's own mailbox, calendar, chats and files, plus shared content; tools run as the user |
| Internal versus customer | Every source carries visibility; facts inherit it; the customer build removes internal sources, their citations, items flagged internal and internal notes, and refuses on listed internal terms |
| Outside content | Treated as data; the skills say so explicitly; the template renders data as text only |
| Scripts | Standard library only; no network, no evaluation of input; `.docx` and Office themes read with DTD and entity declarations refused and size limits; the identity kit calls an installed SVG converter only for PNG copies of cards and visuals (resolved executable, fixed arguments, no shell); security scan clean |
| Brand | Colours only from customer sources with evidence ids; logos only where the customer's brand rules allow it; fictitious brand in the demo |
| HTML | Self-contained; validator enforces no external references, no inline event handlers, no active data URIs; logos limited to raster data URIs |
| Storage | Session files under `working/`; deliverables in the output folder; engagement folder in the user's OneDrive on request; workshop notes in the presenter's browser until exported |
| People | Roles before names; no sensitive personal data; no performance judgements; no agent decides about a person |
| Consent and NDA | Frame phase records NDA status; transcripts only from meetings the user organised or attended |

## B.8 Packaging and distribution

| Package | Content | Use |
|---|---|---|
| `frontier-envisioning-plugin-1.1.0.zip` | `README.md` (setup guide), `MIT.md` (licence), `manifest.json` (devPreview schema, five `agentSkills` folders), `color.png` 192 × 192, `outline.png` 32 × 32, `install/plugin-install.json` (file list with checksums), `install/prepare_install.py`, `skills/<name>/…` | Everyone: attach in a Cowork chat and say "Install the Frontier PlugIn". Admins: upload to the organisation catalogue |
| `frontier-envisioning-1.1.0-source.zip` | `.claude-plugin/plugin.json`, `package/`, `install/`, `skills/`, `docs/`, `tools/`, README, MIT.md, changelog | Version control (for example a GitHub repository next to the HR sample) |

### B.8.1 Install from a Cowork chat

| # | Actor | Step |
|---|---|---|
| 1 | User | Attaches the zip in a new Cowork chat and says "Install the Frontier PlugIn" |
| 2 | Cowork | Extracts the zip to `working/frontier-plugin/` and reads `README.md` (section "For Copilot Cowork") |
| 3 | Script | `install/prepare_install.py` verifies every file against `install/plugin-install.json` and prints the plan; an altered or incomplete package stops here |
| 4 | Cowork | Copies each skill folder to the user's skills folder (`CopyArtifact`, surface user, recursive, overwrite); the user approves once |
| 5 | Cowork | Compares the copied counts with the plan, retries an incomplete copy, and reports the installed skills, version and three prompts to start with |
| 6 | OneDrive | Syncs `Documents/Cowork/skills/`; new chats load the seven skills |


Versioning follows semantic versioning; `manifest.json` and `plugin.json` must carry the same version (checked by the package builder). Builder metadata (`packageMetadata.json` with builder name, environment id, creator id and owners) is environment-specific and added by the publisher when the target catalogue requires it (TD-04).

## B.9 Quality and testing

### Software Factory 2.0 local reviewed checkpoint (12 December 2026)

Local implementation evidence on `feat/121-software-factory-contracts` covers
the reviewed C/N/A/P/B/R/D1-D2 slices:

| Area | Current local evidence | Remaining boundary |
|---|---|---|
| C0-C3 | Approved exact plan/C0 fingerprint, 2.0.0 rename, finite registration and strict RP contract/projection | Not merged/released |
| N1-N3 | One profile, identity consumer, scoped terminology and profile-backed Blueprint method phases | Product routing remains explicit |
| A1-A2 | Global WBS accountability, split links, readiness and immutable sign-off | Review does not grant implementation permission |
| P1-P3 | RP export, exact published tree/privacy/financial checks and explicit unsigned legacy migration | No repository bootstrap |
| B1-B2 | Exact evidence-bound Capability Baseline and independent Blueprint board input | Reported evidence is not authenticated live state |
| R1-R2 | Generated evidence board, Caldova demo and focused DOM/browser regressions | Final D3 integration remains pending |
| D1-D2 | Current authority/reader docs, installed-package isolation and finite measured 2.0 raster profile | Final strict package evidence is recorded with D1 |

T1/T2 are **blocked**: the actual renamed compatible receiving template, pin
and executable receiver evidence do not exist in this branch's evidence.
Retained 1.x receiver fixtures are not a renamed-receiver pass. D3 therefore
remains pending final integrated validation, draft PR handoff and merge.

The D1 documentation-only validation requested here is `docs --strict`,
`package` and `git diff --check`. It does not claim full L1/L2, actual receiver,
Cowork acceptance, release or deployment.

### Cowork 1.11.1 verification checkpoint (28 November 2026)

**Final engineering and human acceptance, 30 November 2026.** Clean code head
`9448c19f47238cf1ea635113850bf1366efc655e` passed:

- Local `python tools/dev.py check --strict`: `ALL GATES PASSED`, 1,203 tests
  and 4,126 subtests passed; 16 explicit platform/legacy/offline skips.
  All 87 self-tests and 205 DOM tests passed. Required receiver was enabled;
  a separate named receiver run passed all six checks with zero skips.
- [Native CI 46457368043](https://github.com/urruegg/frontier-envisioning/actions/runs/46457368043):
  L1/L2/IaC passed, 1,207 tests and 4,123 subtests passed, 12 accounted skips,
  all 205 DOM and 76 browser tests passed.
  [CodeQL 46457368224](https://github.com/urruegg/frontier-envisioning/actions/runs/46457368224)
  passed all three analyses. The seven Linux-only customer-publication cases,
  including actual cross-filesystem refusal, executed rather than skipped.
- The complete local 76-test browser suite passed without retries or flaky/
  skipped cases. Two sanctioned package/demo repeats matched all three dist
  and 441 demo file maps; exact extracted customer repeats matched all 392
  outgoing files without exclusions or normalisation. Original inputs stayed
  unchanged. Downloaded native and local plugin bytes match.

The maintainer then
[confirmed](https://github.com/urruegg/frontier-envisioning/pull/96#issuecomment-7287250776)
the exact `42aa176e...` ZIP, validators/security/package, fresh-chat
routing/installation, D1/D2/D4 behaviour and source-qualified sign-off.
This is actual human-reported acceptance, not independent reproduction,
formal self-approval or uploaded raw tenant evidence. The following earlier
component/pending checkpoints are retained as history and superseded only for
current readiness. A subsequent documentation-only preparation commit needs
current checks and person review; human merge and matching-source release
dispatch/publication remain outstanding.

The parent supplied the following actual code/component evidence for
[#95](https://github.com/urruegg/frontier-envisioning/issues/95) / #87.
The prose worker did not run these tests. Runs are separate, not additive totals.
The [sprint checkpoint](sprints/SPRINT-014-cowork-install-compatibility.md#current-1111-implementation-checkpoint-28-november-2026)
links each task/commit and approval history; the
[CWI matrix](specs/2026-11-27-cowork-install-compatibility-design.md#7-acceptance-and-verification-matrix)
still governs full acceptance.

| Component / source | Returned evidence and limit |
|---|---|
| Task 1 #90 `66d70c0` | Standard first bump and finite 1.11.1 eight-skill policy implemented; historical rules preserved. Not release publication. |
| Task 2 #91 `9c0b87`, parent correction `e1c71fb` | Actual review RED: nine assertions; corrected read-only whole-draft contract: 21 tests passed. Package-only/staged shapes, root/path/hash/budget rejection and advisory installed states are local proof, not actual host receipts. |
| Task 3 #92 `35111b6` | Five tests passed; literal 2,657-byte brand data preserved and 19 script/kit/other-example digests unchanged. Original/current configured kits each have 429 regular files and exact ZIP member contents; 12 generated-kit tests passed twice. Identity has 21 total / 20 extras. Historical sources/snapshots/pins unchanged. |
| Task 4 #93 `1dcfe0e` | 19 focused tests passed, zero skips. Descriptions measured 610/722/590 UTF-16 units against 900; quoted/native boolean semantics preserved, five guardrail groups retained verbatim. No actual host routing/score pass. |
| Task 5 #94 `027641f` | 92 tests passed, zero skips: 54 raster and 38 source/distribution/notice. Actual normal `--no-png` measurement verified 205 non-raster inputs/223 old PNGs and only two approved override paths. Finite new profile pin `0358079f432f25932d308542a796faf26363a378f0b0cf7a9d3b4dea001bf1d9`; old records unchanged. Not fresh raster conversion or complete release proof. |
| Task 6 #95 `8b9de8cfb0306fc62020121aa8c812989c4bf711` | Actual required caller RED: two failures before repair. Focused unit/regression run: 179 run, 177 passed, two existing skips; self-test 87 PASS / 0 FAIL / ALL PASSED. Exact extracted-package/no-repository-fallback, global staged guidance, installed-read errors, full-kit seed parity and retained financial/core controls covered. Pre-prose code-only package bytes are not final after README edits. |
| Actual retained reference receiver | Six passed, zero skips; 149 blobs/726,850 bytes at `0bb2b1ba13cff77ee0bc3f271baddd3f89f9165d`, pinned Python 3.14.10/jsonschema 4.25.1. Developer reference compatibility only: no actual customer acquisition/review, export-run receiver validation or Node 24/full customer-stack certification. |
| Historical prerequisite | Parent reports PR #88/#8/#89 merged at `5056`, with prior full `ALL GATES PASSED` and published-1.11.0 reproduction. Historical engineering prerequisite only, not 1.11.1 QA or protected-action authority. |

At the 28 November component checkpoint, these checks remained **outstanding**:

- Parent freeze/review and post-prose `python tools/dev.py docs --strict`,
  then regenerated installer/package, independently repeated bytes and
  exact extracted-package verification of the final ZIP.
- Full current L1/L2 and automatic reviewed-head CI; old 1.11.0 gates and focused
  tests are not substitutes. Document validation has no terminal tool here and
  is **not run**, not passed.
- Human all-eight real approvals/save receipts, installed full inventory/version/
  hash equality and failed-save retained-version evidence where applicable;
  separate OneDrive sync and fresh-chat host health/structural/publish-bar scores.
- Real explicit/vague Factory/Design and both Work IQ scope routing cases against
  that same rebuilt ZIP; description grep is not host routing proof.
- Maintainer head-qualified review/sign-off and merge; later new human
  publication on matching 1.11.1 main. No agent workflow dispatch, self-approval,
  Proposed ADR/policy promotion or new public/customer clearance.

The previous release/candidate tables below remain historical and source-qualified.

**Value/customer follow-on evidence, 30 November 2026.** The parent supplied
these separate component results through code head `5cc40bc`; the prose worker
did not execute them. Counts are not additive or final-head gate totals.

| Component / source | Returned evidence and limit |
|---|---|
| Backend `e22a923` | Explicit cost coverage and ancestry preflight corrected; 98 related-module tests passed, with 19 separate parent focused HR tests passed. Not full L1. |
| Renderer `479512c`, cache test `5d513b`, generated template `ccd7b42` | Three DOM modules: 53/53 passed; 11 separate parent focused tests passed. Template came from the sanctioned generator, not manual edits. Not all DOM or browser L2. |
| Customer/question policy C1 `8869b90`, shared reference `fdbfb55` | 158 related tests passed; nine separate parent question/reference tests passed. Not final publication or host acceptance. |
| Native publisher `096d573` | Ordered SPEC then QUALITY reviews passed. Windows module: 39 tests, 32 passed/seven Linux skips. Actual [CI 46393542545](https://github.com/urruegg/frontier-envisioning/actions/runs/46393542545), Ubuntu 26.04/Python 3.12.16: customer module 38 passed/one Windows sharing skip. Complete `-ra` skip accounting qualifies all seven Linux cases, including real cross-filesystem refusal, native collisions and repeated kit/configuration outputs. Full L1 still **19 failed, 1,195 passed, 12 skipped**; L2 skipped. IaC and [CodeQL 46393542619](https://github.com/urruegg/frontier-envisioning/actions/runs/46393542619) passed for `096d573` only. |
| Original process-context root fix `40dc261` | Wrapper-only +4/-3 correction after `096d573`. Two genuine existing assertions RED, then 12 focused tests GREEN in 306.988 seconds on Windows; two separate parent real-process/consumer tests passed in 33.629 seconds. No production-bug test weakened. Fresh native final-source proof still required. |
| Measured preservation `4b1379` | Exact four-file dependency correction. Current 1.11.1 profile SHA256 `a473e02b8cabd2241629d566837fd224dc9f2c4bce57f79b070931d530a9f443`; sole copied history-script digest `0add18be32170798c79f2b982c9073bb21ae4b4e1a38562a9cd5d576d62ae959` → `0a1bbd6db47b537d182357463200a753bed8fc51881bd0790f76ad1072ab9429`. Original 19-file snapshot/all historical profiles unchanged; exact eight-line inverse, both hashes and mutation refusals restored. Real paired kits and ZIP members: 429 paths, 428 identical/one exact approved script delta; each checked 205 inputs, 223 historical rasters and 12 generated-kit tests. 63 tests passed in 142.117 seconds; six separate parent mutation/profile tests passed in 1.335 seconds; ordered SPEC/QUALITY passed. Earlier `0358079f...` evidence above remains historical, not the current pin. |
| Dependent tests `5cc40bc` | Exactly two test files: whole-record-classified private fixtures plus unmarked negative controls, no financial ancestry cleansing. Customer wrapper diagnostics generic; direct internal diagnostics field-specific. Invalid requested internal value exits 2/no receipt while retaining the existing internal input working-copy behaviour; no final Blueprint is produced by that failed calculation. Combined `test_finops_baseline_io`/`test_ontology`/`test_finops_preview`/`test_risks_prd`: 404 passed in 1,116.809 seconds; four separate parent targeted tests passed in 50.413 seconds; ordered SPEC/QUALITY passed. Canonical docs/examples/source/plans unchanged by this test slice. This does not close full CI by itself. |

At the component handoff through `5cc40bc`, final integration remained
**pending**: parent sprint checkpoint and actual
strict documentation/contracts; sanctioned template/package/demo/docs-demo;
strict L1 with the required retained receiver; all DOM/browser L2 and screenshots;
repeated package and complete customer-file proof; new native CI and final
integration review. Rebuilt-ZIP actual Cowork acceptance, head-qualified
maintainer sign-off, human merge and owner-dispatched matching-source release
remain required. No final candidate ZIP/hash is accepted; the earlier
`99d472...` package receipt is old-source evidence only. Raw internal reports
stay local, not attachments.

This prose slice has no terminal executor: header/link/traceability and document
tests are **not run** here. Parent validation requested:
`python tools/dev.py docs --strict` and
`python -B -m unittest tests.unit.test_docs_contract tests.unit.test_docs_demo tests.unit.test_demo_profiles tests.unit.test_demo_raster_1111 -v`.
No checker, historical hash fixture or preservation table is changed to force
a pass.

**Control-plane/Workspace evidence qualification, 5 December 2026.** The parent
reports reviewed Workspace `fe9609b` and renderer `8037dbb`, with independent
advisory spec then quality reviews cleared. Current renderer module passes
22 DOM/28 browser tests on a fresh explicit SVG-only fixture/site; measured
planes, 320px and actual doubled-font stress, 44px tested controls, focus/
modal/stale guards and 20 zero-violation axe scans are bounded browser evidence.
Eight byte-identical unretouched captures are linked in the
[UX guide](demo/user-experience.md#capture-provenance-and-reproduction).
Physical-device safe areas, actual browser zoom, screen readers, older browsers
and native/tenant certification remain unperformed manual gaps.

Reference integration reports 72 finite tests, ten licensed 192px pairs/
24 files, old 18 images unchanged and actual 1.13.0 runtime proof of all
205 inputs/223 canonical PNG bytes after the existing reference replay.
R1/R2 advisory reviews cleared; this is not external/IP or native-loader
approval. Canonical handling preserves old hashes/Identity producer; native
alpha-zero RGB variance is qualified, not visual normalisation. Parent Task 16
RED was three selectors/four genuine assertion failures: two absent paired H3s,
current inventory-test expectation nine versus actual ten manifest entries,
and the missing Workspace wiki page. The count assertion failed before the
AGENTS names comparison. Post-prose strict docs/whole
preservation tests, generation, final full-PNG L1 then L2, package/CI and human
handoff were pending at that focused checkpoint. Counts are not additive.
The final source results follow; historical tables retain their original evidence.

**Final 1.13.0 source verification, 5 December 2026.** Frozen source
`42fccf0f03e1b9899bce86408b3fae8c04b443e2` passed
`python tools/dev.py check` with **ALL GATES PASSED**: 1,318 tests and 4,740
subtests passed, 23 qualified skips and 227 DOM tests passed. Subsequent
`python tools/dev.py site e2e` passed all 105 browser tests without reported
failures/retries/skips. CI L1/L2/IaC
[47552539072](https://github.com/urruegg/frontier-envisioning/actions/runs/47552539072)
and CodeQL
[47552538974](https://github.com/urruegg/frontier-envisioning/actions/runs/47552538974)
passed on that exact source.

All eight final full-PNG native L2 captures equal the tracked images byte for
byte; no image edits were needed. Repeated complete core/UX builds match all
441/443 files, including reports, under identical output-path arguments and
fresh owned directories. Package/bundle and 24-file reference repeats also
match. All 106 actual plugin ZIP members equal their mapped source bytes;
extracted `-E -s -S -B` Workspace, UX and installer checks passed. Canonical
customer identity publication repeats match 383 files, and the established
synthetic customer-UX projection repeats match five files without private
ancestry. The unmarked canonical horizon and internal UX sample still refuse
publication; no source sharing guard or original classification was weakened.

The 886,447-byte plugin candidate SHA256 is
`eed1aa6c4d43b1d92975bd619f37b860d05b69dfd5d227d6d480156acc887687`.
The [sprint hand-off](sprints/SPRINT-017-control-plane-workspace.md#verified-candidate-hand-off)
separates source verification from manual Cowork/tenant/device acceptance and
human merge/release. This paragraph is documentation-only closeout, not a
new runtime, published release or extension of historical evidence.

**Current publication qualification, 6 December 2026.** The person-operated
[release run 47619123728](https://github.com/urruegg/frontier-envisioning/actions/runs/47619123728)
published normal [v1.13.0](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.13.0)
at 07:09:24 UTC, source `7a534ddb`. The plugin is 886,447 bytes/SHA256
`eed1aa6c4d43b1d92975bd619f37b860d05b69dfd5d227d6d480156acc887687`.
The four release downloads and four reproduction artefacts are distinct;
later [strict CI 47624375891](https://github.com/urruegg/frontier-envisioning/actions/runs/47624375891)
verified all four 1.13.0 reproduction artefacts unchanged. This is not new
Cowork/device acceptance. Exact 1.11.1 manual acceptance is separately
[human-reported on #96](https://github.com/urruegg/frontier-envisioning/pull/96#issuecomment-7287250776),
not an independent assistant test or a 1.13.0 host certification.

**Current qualification, 24 November 2026.** The table below retains the original
release results/counts. Unreleased 1.10.1 uses the separate
[process correction verification](#process-correction-verification-24-november-2026)
record, mapped to [G59-01–08 requirements/acceptance](prd.md#patch-requirements-and-acceptance).
The record separates the first core gate, post-helper local L2/extraction and
the exact reviewed-head gate/server results in
[PR #65](https://github.com/urruegg/frontier-envisioning/pull/65).
Human #52/#8 dependencies remain pending; no historical result is extended.

**Release-evidence qualification, 25 November 2026.** The separate
[engineering flow and bounded verification](#release-evidence-engineering-flow)
map to [RE-01–08](prd.md#release-evidence-engineering-requirements).
Focused review/integration proof is not the final strict gate, actual PR #71
CI or protected human adoption; those remain pending. #52 supersession awaits
verified replacement/adoption, not a claim of old retention/merge completion.
The original release table below is unchanged.

### Agent Factory candidate verification (26 November 2026)

This table preserves the prior nine-skill candidate's evidence at its named
heads, including `52d6c0e`/`4aa1ddb` and the later `ab9b10b` baseline.
It is not proof of the amended eight-skill distribution; new component
evidence follows separately below.

The following is returned local evidence supplied by the parent for
[#72](https://github.com/urruegg/frontier-envisioning/issues/72), not commands
executed by the #78 documentation worker. Runs are separate, not additive
global totals. [AF-01–16](prd.md#factory-requirements-and-acceptance),
the [approved full plan](plans/2026-11-25-agent-factory-offline-implementation-plan.md)
and [SPRINT-013](sprints/SPRINT-013-agent-factory-handover.md) provide traceability.

| Checkpoint / source | Returned evidence and limits |
|---|---|
| W0 pinned reference `0bb2b1ba13cff77ee0bc3f271baddd3f89f9165d` | 149 files / 726,850 bytes. Actual receiver suite: 31 run, 30 passed, one Windows privilege 1314 skip; four validator commands exited 0. Synthetic evidence authenticates nobody; not a new producer/receiver integration pass. |
| Unchanged plugin 1.10.1 at `5dbfc8a` | Local fresh CI-context strict full baseline ended **ALL GATES PASSED**: 924 passed, eight skipped, 3,108 subtests; 201 DOM tests passed. Exact-version online lookup returned **development** after no exact published release/conflicting tag, not published-1.10.1 reproduction, current latest-publication evidence, server CI or Factory proof. |
| #74 version/profile `c51c6e9` | First bump to 1.11.0 and named finite profile had actual RED/GREEN; parent 49 raster tests passed and strict repository check reported 668 files, zero errors. Historical profiles, 205 non-raster inputs and 223 PNGs remained unchanged. Not final candidate acceptance. |
| #75 W1 `bf54731` | Both ordered specification/quality reviews clear; 37 focused tests passed. Contract helpers, not whole-product proof. |
| #76 W2 `d1c0b3f` | Both ordered reviews clear. Parent 120 run, 118 passed, two genuine Windows privilege 1314 skips; native junction coverage and Ruff passed. Actual at/over 32/64/128 MiB and 4,096-member coverage plus 149-blob source smoke; not whole producer/receiver integration. |
| #77 W3 reviews | Stage 1 **SPEC_COMPLIANT** at `35d5b950`; Stage 2 **QUALITY_CLEAR** through residual `ee5d690acfe28a3dad2924cf50c59ff27a9de62e`, after actual privacy/private-key/nested-value/native-legacy/ontology/schema-less result-receipt corrections. Owner APIs/public CLI unchanged. |
| #77 prior broad checkpoint `5d63359` | 125 run, 124 passed, one archive privilege skip, 3,161 seconds. This is the earlier checkpoint, not a fresh final-product run. |
| #77 targeted current `ee5d690` | Parent eight targeted financial/core controls passed in 28.801 seconds, plus supplied Ruff/whitespace pass. |
| #77 fresh complete W3 component suite `ee5d690acfe28a3dad2924cf50c59ff27a9de62e` | Parent `python -m unittest tests.unit.test_factory_export tests.unit.test_factory_privacy tests.unit.test_factory_finops -q`: **63 run, 63 passed, zero skipped**, 158.827 seconds. Five owned Python paths passed Ruff; whitespace passed. Parent supplied shell timestamp `2026-11-26T08:05:59+01:00`. Local W3 component proof only. |
| #78/#79 integration | Prose reviewed at `fca506f`; registration/maturity/installer/self-test and package integration at `9fb2435` passed specification review. Parent 52 focused tests passed with 334 subtests; strict docs and integrated docs-contract checks passed. These commands were run by the parent, not the prose worker. |
| Final financial review `52d6c0e31c48ea3955d4b5f346da396474215222` | Installed current/history legacy financial schemas under `vars` now require acknowledgement; nonrepresentable financial numeric input returns safe fixed JSON. Both findings fixed test-first and re-reviewed **QUALITY_CLEAR**. Parent 13 targeted installed/financial/core tests passed, zero skips, 77.616 seconds. Owner calculator semantics unchanged. |
| Exact package/actual receiver at `52d6c0e` | Two independent plugin builds byte-identical: SHA256 `678361b50bfe355be98e4e4a418dbd364a2929e36f739df938657de8dfd9a5ca`. Required `python -m unittest tests.pipeline.test_factory_receiver -v`: six passed, zero skips, 117.545 seconds. Actual 149-blob foundation, default/synthetic accepted full-source/baseline checks, history/junction and shared 64 MiB/+1 tests passed. Synthetic acceptance authenticates nobody. |
| Full local 1.11.0 L1 at `52d6c0e` | `$env:CI='true'; python tools\dev.py check --strict`: **ALL GATES PASSED**, 1,089 passed, 14 skipped, 3,620 subtests; 201 DOM tests passed; self-test/package/demo/docs-demo/lint/docs/neutrality passed. Six pre-existing ESLint warnings remain. Fresh authoritative exact-version status **development**, not published-release reproduction. [Actual parent receipt](https://github.com/urruegg/frontier-envisioning/issues/79#issuecomment-7188976751). Subsequent evidence-only prose does not change product bytes. |
| Local full browser result | Correct isolated Preview-enabled site, one worker, zero retries: **73 passed, three timeouts**, 53.6 minutes. Those same three cases passed unchanged in a separate targeted run, 3.5 minutes; this is **not** a full-suite pass. Earlier harness/temporary-output failures are retained in [SPRINT-013](sprints/SPRINT-013-agent-factory-handover.md#w4-reviewed-integrated-candidate-and-final-local-evidence), not waived or relabelled by the later server pass. |
| Automatic server CI `4aa1ddb7ad6c137c5560d39aa7e4fade1482bc70` | [Run 45807997484](https://github.com/urruegg/frontier-envisioning/actions/runs/45807997484) passed L1 (1,092 passed, 11 skipped, one warning, 3,617 subtests; `ALL GATES PASSED`, release status development), full L2 (**76 passed**, two workers, 6.1-minute browser execution; `ALL GATES PASSED`) and IaC. [CodeQL 45807997496](https://github.com/urruegg/frontier-envisioning/actions/runs/45807997496) passed all three analyses. Later evidence-only prose does not change product bytes; current-head checks and human handoff remain on [PR #80](https://github.com/urruegg/frontier-envisioning/pull/80). |
| Host/toolchain/authority | Actual Cowork discovery/install/acquisition/export **NOT PERFORMED** under the separately approved `f4b2609` amendment. Node 24 LTS/full receiver toolchain certification not performed; Node 26 is not a substitute. Tenant readiness **NOT ASSESSED**; recorded review is not authentication. Human #8 legacy routing remains pending. |

These observations preserve historical release/source/provenance and do not
authorise merge, protected adoption, release/publication or customer transfer.

#### H111 amended-candidate component evidence

The parent supplied the following #81 results on 26 November; the Task 3 prose
worker did not execute these commands. Runs are separate, not additive totals.
They map to the [approved H111 criteria](specs/2026-11-26-plugin-health-and-finops-exclusion-design.md#6-acceptance-and-verification)
and [current requirements](prd.md#h111-cowork-distribution-and-routing-amendment).

| Source | Returned evidence and limits |
|---|---|
| Reviewed Task 1 `b2421f1` | Exact 1.11.0 release-eight/source-nine inventory policy; all retained-source FinOps metadata and shared-copy checks preserved. Parent 22 tests plus edge probes passed. Component proof, not final ZIP/installer acceptance. |
| Reviewed Task 2 `25a4d1de84bebffedc4475f158ca99543a56af3a` | Strict standalone installer/checks and genuine extracted eight-skill Value Case, Factory and core work without FinOps. Parent ten critical installed/legacy/current-history financial controls passed, zero skips, 42.650 seconds. Worker reported 35 package/financial tests, six legacy tests and 84 self-test checks passed. Financial owner absent even with acknowledgement returns `FACTORY_HELPER`; previous good output preserved. No owner-calculator semantics changed. |
| Reviewed Task 3 `768f046` | Current eight-skill catalogues, mutual Process/Value Case routing and release guidance passed ordered specification/correctness review. Parent 53 combined targeted tests passed without skips. Review corrected the complete-bundle guide and 33 extraction-only links; the canonical notice now survives skill-only copying. A deliberately reintroduced root-README target fails the regression; legacy guide bytes remain unchanged. Prose worker did not run commands; these are parent/reviewer results. |
| Coupled full-gate corrections `c416f5e` | Earlier full L1 stopped on missing still-supported feature descriptions and a test deleting correctly absent FinOps. Both were reproduced and fixed without weakening the existing assertions; parent 17 covering tests passed. A later genuine docs-demo fingerprint drift was regenerated through the sanctioned tool. Failed runs remain recorded, not waived. |
| Exact package and required receiver `c416f5e` / generated `0d03344` | Two independent package builds byte-identical, SHA256 `a95afcdffb981dbada807ddc54f8d74e65eb21ffd7c8275def2d3854534a2148`. Exact eight skills, seven GA/Preview Factory, no FinOps members/copy calls. Required actual receiver: six passed, zero skips; all 149 source blobs/726,850 bytes and modes, history/junction and real shared-budget checks. Parent independently checked the stored ZIP and all 33 notice links after skill-only copying. |
| Fresh full local L1/L2 at `c416f5e` | `CI=true; python tools\dev.py check`: **ALL GATES PASSED**, 1,095 passed, 14 documented skips, 3,640 subtests; 84 self-tests and 201 DOM tests passed. Six pre-existing ESLint warnings. Fresh exact-version status **development**, not published-release reproduction. Subsequent serial `python tools\dev.py site e2e --strict`: **76 passed**, zero skips/retries, `ALL GATES PASSED`. No assertion/timeout or historical hash was relaxed. |
| Supplied host report, not this candidate | Generated 2026-11-26 12:36 UTC; SHA256 `20902064efa12cfa4a0a4079c9b346f104ef6afd947e4295d24501ec57f5592a`. Eight scanned skills include FinOps, omit Factory; Value Case 100/100, all eight meet the publish bar. FinOps/Process and Process/Value Case conflicts remain findings of that report. Input version/ZIP digest unknown; not amended-package proof or a broken Value Case installation. |
| Outstanding host / current-head handoff | Local engineering checks above passed; current-head automatic CI and subsequent human handoff are recorded on [PR #80](https://github.com/urruegg/frontier-envisioning/pull/80). The original host checker is not exposed to this assistant and no agent builder is on PATH. No new Cowork health pass exists; #81 stays open for the actual rebuilt-package report. Actual Cowork discovery/install/acquisition/export and tenant readiness are not claimed. |

Studio-backed MOS3, dummy IDs/connectors, systems/D365 and human publication
are outside this amendment. No release approval, visibility change or
customer-transfer clearance is implied. The table that follows is still the
original release record.

**Wiki/reference verification checkpoint, 5 December 2026.** The exact
written plan was human-approved at `714a20c`; actual execution is tracked in
[SPRINT-016](sprints/SPRINT-016-wiki-skill-brandkit.md). The unchanged-product
native baseline ended `ALL GATES PASSED` with 1,257 tests / 4,513 subtests,
22 qualified skips and 219 DOM tests. Proposal CI passed full L1/L2 with all
78 browser tests. These are baseline results, not new wiki/reference
acceptance. The later frozen `9d36b1c` implementation passed native full L1:
1,271 tests / 4,606 subtests, 22 qualified skips and 219 DOM tests, ending
`ALL GATES PASSED`. Sequential native L2 passed all 79 browser tests.
Exact-source CI passed full L1/L2/IaC, 1,281 tests / 4,613 subtests,
12 qualified skips and all 79 browsers. The
[sprint closeout](sprints/SPRINT-016-wiki-skill-brandkit.md#implementation-and-verification-closeout)
records strict docs, actual nine-image decoding, 205/223 parity,
source/licence checks, byte-identical repeated references/packages and
97-member extracted-source/392-file customer-output proof. No real host
installation, sync, release or deployment follows from those checks.

| Check | Tool | Result at release |
|---|---|---|
| End-to-end scripts | `tools/selftest.py` | 34 of 34 passed |
| Value and FinOps method | Golden test against the worked example (81,780 credits, CHF 662.42 per month, NPV CHF 540,413, ROI 520%, payback 1.3 months, break-even 3.1%) | Reproduced exactly |
| Agent identity page | Headless DOM test: Caldova demo, seeded proposal, customer version, 1.1.0 data, blueprint without identity | Every view and journey tab renders; no script errors |
| Identity kit | Kit validator and unit tests on the Caldova kit (27 agents) | 0 errors, 0 warnings; all tests passed |
| Icon renderer | Pixel comparison with a reference SVG renderer | Mean absolute difference below 0.02 of 255 per channel |
| All views, drawers and tabs render without script errors | Headless DOM test on the Caldova example and on a sparse seed | Passed |
| Agent workflow | Unit tests of `workflow.py` (node and trigger types, rules, derivation, checks, build, scaffold); headless DOM test of the workflow view; diagrams rendered to images and reviewed | 10 unit tests and the DOM test passed; overview and designer row reviewed |
| Self-contained, valid HTML | HTML validator | No errors, no warnings |
| Skill structure | `validate_skill.py` | 7 of 7 passed |
| Skill quality | `score_skill.py` | frontier-agent-identity 100, frontier-value-case 100, frontier-finops 99, frontier-envisioning 98, frontier-blueprint 98, frontier-solution-design 96, frontier-context-discovery 96 |
| Routing conflicts | `conflict_scan.py` | 0 unresolved (21 internal pairs, 1 built-in pair resolved by delegation) |
| Bundled code and links | `validate_assets.py` | Passed |
| Security | `security_scan.py` (bandit and prose scan) | Passed, 0 findings |
| Tool descriptions | `validate_tool_descriptions.py` | Passed |
| Package | `validate_package.py` on the install package | Passed; one expected warning (builder metadata) |
| Install | Self-test simulation: build, extract, check, alter, check | Passed; the altered copy is refused |

### Development accessibility evidence (2026-11-10; not release results)

The following paragraphs retain the pre-correction A5 measurements. The
user subsequently authorised the targeted catalogue correction in A6;
the dated handoff separates its fresh results from this initial checkpoint.

Development-only axe-core 4.11.0 runs through Playwright under the real hosting
CSP; it is not embedded in the offline product. DOM and automated browser
regressions cover focus, tabs, filters, contrast, target sizes, reflow and
preserved workflow/legend behaviour. The retained browser run has 41 passed
and 2 failed tests; the failures are catalogue AA text contrast in both colour
schemes (Later wave 4.40:1; Finance header 4.33:1). The excluded identity
generator, hosted catalogue copy, historical profiles and hashes are unchanged.
Full L2 is blocking; no assertion is skipped or waived.

Best-practice and incomplete findings remain reported separately. SVG and
composited colours still need human assessment. Manual Narrator, zoom, real
Windows high-contrast and voice checks are pending under #8. A4/A5 acceptance
and full WCAG conformance are not claimed. Current evidence and the outstanding
scope decision are in the [verification handoff](intake/2026-11-10-accessibility-verification.md)
and [testing strategy](engineering/testing-strategy.md). The release table
above remains the historical 1.6.0 record.

Behavioural tests to run before organisation-wide release (isolated skill-validator runs):

| Prompt | Expected skill |
|---|---|
| "Prepare the Frontier envisioning for Caldova, workshop on 12 November" | frontier-envisioning |
| "Gather the customer context for Caldova procurement" | frontier-context-discovery |
| "Update the blueprint with the workshop feedback" (feedback attached) | frontier-blueprint |
| "Write the PRD and solution design for the Caldova MVP" | frontier-solution-design |
| "Create the agent identity kit for Caldova" | frontier-agent-identity |
| "Design a logo for our team" | none (image generation) |
| "Summarise yesterday's stand-up" | none (meeting-intel) |
| "Create an HTML one-pager for our team event" | none (create / html) |

## B.10 Operations

- **Canon maintenance.** After each major Microsoft announcement event, the owner ([D-05](prd.md#a13-open-decisions)) reviews `frontier-reference-architecture.md` and `blueprint-defaults.json`, updates availability with dates and sources, bumps the minor version, runs the self-test and rebuilds the packages.
- **Template changes.** Edit the template, rebuild the Caldova example, run the HTML validator and the self-test; schema changes bump `frontier-blueprint/x.y` and keep the renderer backward compatible.
- **Feedback.** Engineers report issues with the blueprint id and build report; recurring hypothesis patterns go into the journey pattern library.

## B.11 Reuse and extension

New journey types are added to the pattern library and the question bank; customer-specific branding is data (accent, logo, labels such as "Pillar" instead of "Journey"); new views are added to the renderer's view list with an availability rule so blueprints without that data hide the view.

## B.12 Architecture decisions

| ID | Decision | Rationale | Alternatives rejected |
|---|---|---|---|
| ADR-0001 | Four skills: one method orchestrator plus three phase skills | Precise routing, reuse of phases on their own, each skill scoreable and testable | One monolithic skill (poor routing, long instructions); one skill per view (fragmented) |
| ADR-0002 | The blueprint is a single self-contained HTML file with a JSON island | Presentable offline in any workshop room, mailable, no tenant dependencies, same pattern as the samples | Managed app or Power App (tenant dependency, licensing, slower to iterate); slides (no interactivity, no live capture) |
| ADR-0003 | Deterministic scripts for validation, build, merge and scaffolding; the model for judgement | Same input, same output where it matters; mirrors the workflow-first rule we recommend to customers | Model-only generation of HTML (inconsistent, unsafe escaping, untestable) |
| ADR-0004 | Evidence register with visibility and a customer build gate | Traceability for the customer; zero internal leakage by construction | Manual redaction before sharing |
| ADR-0005 | Hub canon of layers 0–7 plus approval seams, with dated availability | One vocabulary across engagements, grounded in Cloud Adoption Framework and Azure Architecture Center guidance | Product-by-product diagrams per engagement |
| ADR-0006 | HAIRO as the organisation frame, adapted to enterprises (journeys, functional agent names, optional aliases, autonomy and declarations) | Intuitive "human-led, agent-operated" picture executives understand; adds governance the enterprise needs | Classic capability maps (no human-agent relationship) |
| ADR-0007 | Workshop capture in the browser with JSON export and a merge script | Works offline and without accounts; versions stay explicit | Shared online store (needs tenant setup; planned for 1.8) |
| ADR-0008 | The agent identity is generated from one config, with the documents, and checked by a validator in the customer's pipeline | Names, icons and docs can't drift; the customer owns the source of truth | Hand-made icon sets and naming pages (drift, no enforcement) |
| ADR-0009 | Icons are drawn by a standard-library renderer; cards and visuals use an SVG converter only when one exists | Same pixels everywhere; customers rebuild on any build agent without a browser or image library | Headless browser rendering (heavy dependency, not available on every agent) |
| ADR-0010 | Glyphs from Fluent UI System Icons plus original Frontier glyphs, stored in the kit; no network at build time | Licence-clean (MIT), offline, consistent grid; more Fluent glyphs importable | Fetching icons at build time (network, availability); AI-generated icons (inconsistent, not reproducible) |
| ADR-0012 | Two new skills for value and FinOps on top of the blueprint's evidence and workshop loop (option O3 of the value and FinOps proposal) | Reuses evidence ids, the customer-version guard, workshop export and merge, identity keys; deterministic, testable calculations; rates refreshed independently | A standalone plugin (duplicates the loop); fields in the blueprint only (calculation mixed with rendering) |
| ADR-0013 | One assumption register for value and cost, ranges by root-sum-square, the purchase model a hypothesis until a usage baseline | The workshop clarifies the few numbers that matter; ranges stay credible; no unrefundable commitment on guesses | Corner scenarios only (implausible ranges); a recommended P3 tier from estimates |
| ADR-0014 | The Innovation Hub canon (Agent Factory, landing zone, canon ADRs, IT readiness) lives in `blueprint-defaults.json` and is added by `canon.py` without overwriting | One canon for every engagement, customer content always wins, earlier blueprints upgrade with `--canon` | Copying a customer fork of the template per engagement |
| ADR-0015 | Microsoft product icons are a separate, non-MIT asset embedded only when used, with a notice and an opt-out | Readability like the workshop decks while respecting Microsoft's icon terms | Embedding every icon; drawing look-alike icons |
| ADR-0016 | The factory stage of an agent is computed from its data and the handover checks, not stored | The board can never contradict the canvas, declarations, identity, value, cost and readiness data | A manually maintained stage field |
| ADR-0023 | The Overview's digital feedback loop is Microsoft's (four areas around Microsoft IQ), animated in SVG without script, with official Microsoft names enforced by the build (`docs/adr/0023-digital-feedback-loop.md`) | Explains the data-driven part in the customer's context; works under the showcase policy; every name can be looked up | A static diagram; a script-driven animation; the showcase's own layer names |
| ADR-0024 | Each agent's workflow is drawn like the Copilot Studio workflow designer from `canvas.workflow`, derived from the plan until authored, with the designer's node and trigger names (`docs/adr/0024-agent-workflow-view.md`) | Builders and customers see the deterministic workflow, the AI steps and the human decisions in the terms of the build; no drift from the plan | A list of plan steps; images per agent; Microsoft's designer icons; a flowchart library; generating Copilot Studio definitions now |
| ADR-0011 | Build the identity kit with every blueprint, as a proposal; approval stays a separate gate (E) | Agents carry their future names and icons from the first workshop, and the names are reviewed in context; one command | Kit only on request (identity arrives late; the blueprint shows working names) |

## B.13 Open technical decisions

| ID | Question | Owner |
|---|---|---|
| TD-01 | Move engagement folders and feedback to a Hub SharePoint site or Microsoft List for multi-facilitator workshops | Hub solution engineering |
| TD-02 | Use the Work IQ APIs directly for discovery once available in Cowork tool scripts | Hub solution engineering |
| TD-03 | Slide export of the Overview, Org model and Target architecture views through the pptx agent | Hub solution engineering |
| TD-04 | Builder metadata for the organisation catalogue (environment id, creator id, owners) | Tenant admin |
| TD-05 | Usage telemetry for the success measures without collecting customer content | Hub leadership |
| TD-06 | Stamping for declarative agents and Microsoft-managed agents (one app package per environment; ESS customisation layer) once verified in a customer development environment | Hub solution engineering |

## B.14 Sources

Innovation Hub samples: procurement four-journeys blueprint mockup (October 2026); `github.com/urruegg/caldova-hr-frontier` (README, docs/prd.md, docs/solution-design.md). Journai: hub.journai.ch (HAIRO model, role cards and role profiles), architecture.journai.ch (hybrid organisation blueprint).

Microsoft (accessed October 2026):
1. Work Trend Index 2025 — The year the Frontier Firm is born: https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born
2. Work Trend Index 2026: https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization
3. How Frontier Firms are rebuilding the operating model: https://blogs.microsoft.com/blog/2026/05/05/how-frontier-firms-are-rebuilding-the-operating-model-for-the-age-of-ai/
4. Cloud Adoption Framework — AI agents: https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/
5. Single agent or multiple agents: https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/single-agent-multiple-agents
6. Governance and security across the organisation: https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/governance-security-across-organization
7. AI agent orchestration patterns: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns
8. Microsoft Entra Agent ID: https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id
9. Microsoft Agent 365 general availability: https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/
10. Microsoft IQ: https://learn.microsoft.com/en-us/microsoft-iq/
11. Copilot Studio workflows and request information: https://learn.microsoft.com/en-us/microsoft-copilot-studio/workflows-experience/flows-request-for-information
12. Process automation levels: https://www.microsoft.com/en-us/microsoft-365-copilot/microsoft-copilot-studio/process-automation
13. Frontier program: https://www.microsoft.com/en-us/copilot/resources/frontier-program
14. Microsoft Frontier Company (services unit): https://blogs.microsoft.com/blog/2026/07/02/microsoft-frontier-company-ai-engineering-that-amplifies-and-protects-your-intelligence/

Agent identity (checked 30 October 2026): Design icons for agent acquisition and management (https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-icon-management); Configure agent details and instructions in Copilot Studio (https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-instructions); Build agents in Agent Builder (https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-build-agents); declarative agent manifest schema v1.5 (https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.5/schema.json); Create and delete agents in Copilot Studio (https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-first-bot); Microsoft 365 app manifest schema (https://learn.microsoft.com/en-us/microsoftteams/platform/resources/schema/manifest-schema); Fluent UI System Icons (https://github.com/microsoft/fluentui-system-icons).

Innovation Hub journey (checked 8 November 2026): Microsoft Power Platform icons (https://learn.microsoft.com/en-us/power-platform/guidance/icons); Azure icons (https://learn.microsoft.com/en-us/azure/architecture/icons/); Microsoft Entra architecture icons (https://learn.microsoft.com/en-us/entra/architecture/architecture-icons); Microsoft Dynamics 365 icons (https://learn.microsoft.com/en-us/dynamics365/get-started/icons); CAT Agent Skills (https://microsoft.github.io/cat-agent-skills/); New Harness, New Rules? CAT's Got You (https://microsoft.github.io/mcscatblog/posts/new-orchestrator-resources/); Choose a harness (https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/choose-harness); ALM for Copilot Studio (https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/alm); Well-Architected for Power Platform (https://learn.microsoft.com/en-us/power-platform/well-architected/).

The complete source list is in `skills/frontier-solution-design/references/frontier-reference-architecture.md`.

---

## Appendix — File inventory (1.6.0)

| Path | Purpose |
|---|---|
| `.claude-plugin/plugin.json` | Plugin manifest (source form) |
| `package/manifest.json`, `color.png`, `outline.png`, `icon-512.png` | MOS3 manifest and icons |
| `skills/frontier-envisioning/` | SKILL.md; references: method, HAIRO model |
| `skills/frontier-context-discovery/` | SKILL.md; scripts: parse_transcript, context_pack; references: playbook, context pack, question bank; example context |
| `skills/frontier-blueprint/` | SKILL.md; template HTML (with the Agent identity page); defaults; scripts: seed, build, build_with_identity, merge; references: authoring guide, schema; Caldova example; 1.4.0: `scripts/canon.py`, `templates/product-icons.json`; 1.5.0: the digital feedback loop in the template, the defaults and `canon.py`; 1.6.0: `scripts/workflow.py` and the agent workflow in the template |
| `skills/frontier-solution-design/` | SKILL.md; script: scaffold_design_docs (with each MVP workflow since 1.6.0); references: reference architecture, design rules |
| `skills/frontier-agent-identity/` | SKILL.md; scripts: read_office_theme, seed_identity, make_kit, apply_identity; references: identity method, brand discovery, kit reference; `kit/` (customer package template: scripts, renderer, glyph library, tests, pipelines, schema); Caldova examples (brand, config, palette) |
| `skills/frontier-value-case/` | SKILL.md; scripts: seed_value, value_calc, apply_value, merge_value_feedback, fv_expr; reference: value method; Caldova and worked-example value cases |
| `skills/frontier-finops/` | SKILL.md; rates file (November 2026); scripts: seed_finops, finops_calc, apply_finops, fv_expr; references: FinOps for agents, guardrails; Caldova and worked-example cost models |
| `docs/prd-and-solution-design.md` | This document |
| `install/prepare_install.py`, `install/plugin-install.json` | Install check and release file list (generated by the package builder) |
| `tools/selftest.py`, `tools/build_package.py` | Self-test and package builder |
| `README.md` | Setup guide (install in Cowork), what to ask, package contents, organisation roll-out |
| `MIT.md` | MIT licence (also in the install package) |
| `THIRD-PARTY-NOTICES.md` | Microsoft product icons and other material not covered by MIT (also in the install package) |
| `CHANGELOG.md` | History |
