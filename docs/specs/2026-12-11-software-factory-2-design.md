# Software Factory 2.0.0 design

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-11 |
| Author | AI assistant; AI-assisted synthesis of current human design decisions and repository documentation |
| Status | Presented design approved for commit/push on 11 December; exact implementation plan and readiness pending; not implemented |
| Scope | Proposed Frontier Envisioning 2.0.0 Requirements Package, Software Factory hand-over, naming, readiness and capability-state contracts; no implementation |
| References | [Catalogue](README.md), [Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), [Intake](../ideas/2026-12-11-software-factory-2.md), [Draft plan](../plans/2026-12-11-software-factory-2-plan.md), [SPRINT-018](../sprints/SPRINT-018-software-factory-2.md), [PRD](../prd.md), [Solution design](../solution-design.md), [Working agreement](../../AGENTS.md), [Engineering method](../engineering/copilot-and-superpowers.md), [Metadata contract](2026-11-09-docs-governance-and-accessibility-design.md), [Layout contract](2026-11-10-documentation-layout-design.md) |

Make reviewed envisioning requirements the hand-over unit, independently of a
starter repository. Separate business scope, proposed engineering boundaries
and reported delivery state without turning documents into permission.

## Review basis and approval boundary

The human approved conversational design sections 1, 2 and 3 on 11 December
2026. They confirmed product target **2.0.0**, explicitly superseding 1.14.0;
canonical skill and receiving-template name **`frontier-software-factory`**;
and one Requirements Package per Domain and hand-over scope, containing Feature
candidates. Initially only local drafting was authorised and the human was
unavailable for the delivery-section review. That checkpoint is superseded by
the explicit request at 11:28:44 +01:00 on 11 December:

> okay commit and push, afterwards please start with sub agent driven implementation

This approves publication of the presented anonymised design and selects
subagent-driven execution. Revision 0.3 records that decision and real tracking;
it changes no product requirement. The request cannot approve an implementation
plan that had not yet been written, apply a human-only label or prove readiness.
The exact plan still requires explicit approval before delegated implementation.

`@urruegg` owns repository decisions. Engagement business, Domain, Subsystem,
engineering and sharing owners are required roles, not invented named people.
[Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119) tracks
the 2.0 work. Detailed planning is now authorised; bounded work items and their
readiness evidence must precede implementation.
Commit/push authority covers the generic, Caldova-only design and its planning
records, not the underlying internal input, customer material or unrelated files.
Repository visibility/settings and classification policy are unchanged.
No underlying transcript or customer document was verified for this draft.
Only generic Caldova Industrial AG examples are permitted; they confer no consent.

### Verified 1.13.0 documentation baseline

| Fact verified in repository documentation | Relative evidence | Limit |
|---|---|---|
| Published 1.13.0 has ten registered skills, eight GA and optional Preview Factory/Workspace; FinOps is source-only. | [PRD current block](../prd.md#1130-control-plane-and-workspace-candidate) | Not a proposed 2.0 inventory or maturity promotion. |
| 1.13.0 was published on 6 December 2026 from `7a534ddb`; release reproduction is documented separately from host acceptance. | [B.9 publication qualification](../solution-design.md#b9-quality-and-testing) | Not a new execution or 2.0 validation result. |
| Current Factory is an explicit full starter-repository ZIP hand-over, not an application generator. | [Factory requirements](../prd.md#factory-requirements-and-acceptance) | The existing receiver/profile is not automatically compatible with this design. |
| UX remains offline HTML; Workspace remains offline plan/check with separate private record handling. | [Current architecture](../solution-design.md#1130-control-plane-and-workspace-candidate) | No runnable app, remote workspace or tenant-operation claim. |
| Public repository visibility does not clear intended internal classifications. | [Documentation classification](../README.md#using-the-plugin) | Only the anonymised product/planning records are cleared by the explicit commit/push request; source material remains excluded. |

### Initial review findings

- The original non-breaking split is inadequate for changed state/schema and
  packaged-skill identity; the selected major target is 2.0.0.
- Cardinality is resolved: one package per Domain plus hand-over scope, not per
  Feature, Subsystem or Tech Stack.
- Prohibited terminology must not ban legitimate business/product names.
- Exactly-once AC coverage means one accountable PRIMARY WP, not no contributors.
- Business sign-off is neither Gate Spec nor authenticated authority.
- Export is not actual delivery; metadata, status and a reviewer are not approval.
- No speculative provider Preview availability or self-learning capability is asserted.

## 1. Approved conversational boundary: product, ownership and naming

The new packaged skill is `frontier-software-factory`, displayed as **Software
Factory hand-over**. It remains optional Preview unless separately promoted.
The receiving template has the same confirmed canonical name; this records a
target identity, not proof that its repository has been renamed or released.
Default output is a Requirements Package, not a repository. An explicit optional
full starter-repository bootstrap embeds the same packages without replacing them.

Envisioning owns evidence, goals, scope, acceptance criteria (AC) and hand-over.
The receiver owns Triage, refinement, plans and subsequent engineering.
Envisioning may propose a work breakdown structure (WBS), not Tasks or tracker issues.
Neither route generates application code or performs live repository, tenant,
provisioning, permission, deployment or business-system operations.
Core work remains independent; a PRD does not automatically invoke this skill.

### Generic English glossary

| Term | Required meaning |
|---|---|
| Domain | Business responsibility boundary; not a repository or technology label. |
| Subsystem | Proposed owned engineering boundary intended to map to one repository; ownership and mapping require confirmation. |
| Tech Stack | Technology/toolchain choice, orthogonal to Domain and Subsystem; unknown remains to confirm. |
| Requirements Package (RP) | Versioned hand-over scope for exactly one Domain, containing Feature candidates and their requirements. |
| Initiative | Optional grouping of related Features; not a required extra hierarchy. |
| Feature | Business capability candidate belonging to exactly one Domain. |
| Work Package (WP) | Proposed accountable engineering slice belonging to exactly one Subsystem. |
| Acceptance criterion (AC) | Testable outcome with retained source identity and traceable accountable coverage. |
| Phase | Recorded SDLC activity/state, not an agent identity or permission. |
| Coding Agent | Execution role assigned per WP only after actual engineering approval. |
| Checker | Independent read-only assessment role, separate from deterministic checks and not a human approver. |
| Persona | Display/interaction description, not phase identity, access control or authority. |

Split/link Features crossing Domains and WPs crossing Subsystems; record reasons
and dependencies rather than silently broadening ownership or inferring a stack.
One versioned naming profile owns identity naming, environments, English SDLC
terms, role names and checker rules. Generated identity configuration consumes
that profile; it must not become a competing editable naming source.
Names and environment labels are proposals, not provisioned resources or policies.

## 2. Approved conversational contracts: packages, coverage and baseline

The proposed schema identifiers are `frontier-requirements-package/1.0`,
`frontier-capability-baseline/1.0` and `frontier-naming-profile/1.0`.
Schema versions are independent of product 2.0.0 and this document's revision.
No schema, JSON fixture, producer or migration code is created by this draft.
The requirements below define reviewable invariants, not an implemented format.
Exact field/property names are proposed until written-specification review;
the semantic descriptions below do not establish final serialised field names.

### Package identity, contents and business review

Use `RP-YYYY-nnn`, with a four-digit year and three-digit sequence; identifiers
must be unique in the receiving hand-over context, not derived from Feature order.
Keep one RP identity for each Domain plus declared hand-over scope. Revisions
are immutable and explicitly supersede earlier revisions; changing scope or
Domain must be explicit, not an in-place reinterpretation of an accepted record.
Preserve original FR, NFR, AC and use-case IDs. Qualify references by source and
RP revision where needed; never renumber originals merely to fit a new schema.

| Required contract area | Minimum semantic content and validation |
|---|---|
| Identity | RP ID, immutable revision, supersession, one Domain, declared hand-over scope and applicable naming-profile revision. |
| Business intent | Goals, expected value with assumptions, non-goals and explicit selected/excluded scope; missing costs are not zero. |
| Feature candidates | Stable candidate references, one Domain each, source requirements/use cases, dependencies and unresolved decisions. |
| Requirements and AC | Retained IDs, testable outcomes, applicability, evidence links and proposed accountable WP coverage. |
| Classification and provenance | Source/version references, original restrictions, sharing/transfer review and prospective-output audience. |
| Owners and readiness | Required business/Domain/engineering/sharing roles, actual recorded assignments where available, named gaps and blocking applicability. |
| Business sign-off | Actual recorded reviewer/role, date, disposition, evidence reference and exact RP revision/scope/material inventory; absent is not approved. |
| Attachments and inventory | Referenced artefacts, roles, relative paths, classification, source lineage and hashes computed from actual bytes. |

Canonical JSON must validate before a package is reported valid. Markdown is a
projection of that JSON, not a second authority; divergence is an explicit error.
Structural and sharing validation check supplied records, not reviewer identity,
current access, live business approval or IP clearance.
Baseline/source hashes prove consistency, not authenticated authorship, sign-off
or authority.
Business sign-off is separate from Gate Spec, implementation permission and
repository approval. A changed revision cannot inherit sign-off by copying status.
Applicable blocking readiness gaps prevent signed-off hand-over. Drafts retain
explicit gaps and absent sign-off; they never fill unknown facts with approvals.

### Attachments and scope projection

Reference reviewed PRD, solution design, ADR and identity material with explicit
applicability; optional HTML is a supporting attachment, not the requirements.
Compute inventory and hashes from actual selected bytes. Preserve original
authorship, IDs and classification ancestry through any approved transformation.
The material inventory binds reviewed content and attachment bytes; it must not
contain a digest of its own containing file. Compute final exported-file digests
after finalisation into a separate external receipt, outside the export/archive.
The receipt never hashes itself; no embedded field asks for its enclosing
file/archive digest. Business review binds the exact revision/material inventory,
not a digest injected after export.
HTML is not required to validate requirements. If a mockup is supplied, inventory
its relevant element identifiers and map them to retained AC references; reject
dangling mappings rather than invent coverage from a screenshot or hidden text.
Optional Given/When/Then descriptions are draft aids for Specification refinement,
not replacements for AC, tests, business sign-off or actual receiver validation.
Every emitted attachment and metadata field still needs matching sharing review.

### Proposed WBS and exactly-once accountability

The proposed hierarchy is **Initiative (optional) -> Feature -> WP**. Record
dependencies, cross-boundary split reasons and explicit links, not Tasks/issues.
For every in-scope AC, require exactly one PRIMARY accountable proposed WP.
Other WPs may contribute or reference that AC without becoming additional PRIMARYs.
An accountability assignment is a design proposal, not acceptance of engineering work.
Resolve references against explicit RP revisions and the supplied package set.
Offline validation must reject missing/duplicate PRIMARY coverage, duplicate IDs,
dangling references, cross-boundary violations and dependency/supersession cycles.
Readiness gaps may remain in drafts; malformed structure is not a valid package.
Incomplete authoring must not produce a success-shaped validated export.

### Capability Baseline and evidence

The versioned Capability Baseline is canonical JSON with a Markdown projection.
It contains engineering metadata only: no business transactions or operational
customer records. Each reported status binds to exact RP revisions, Subsystems,
source/version, as-of date, environment, applicability and evidence references.
It must not silently apply an older status to a new RP revision or another environment.
The versioned contract must define permitted status values and applicability.
Malformed, unsupported or conflicting imported status is an explicit error;
never select the most optimistic value or fall back to a note.
An absent baseline/status is **not-yet-reported**; supplied claims missing required
revision, source, environment or evidence are errors, not absence.
Known superseded/mismatched RP revisions must not supply current engineering status.
Retain their evidence as historical; claiming it applies to another revision is an error.
Merely dated reports show as-of and **freshness not assessed**, not assumed expiry.
No default freshness TTL or new configurable policy machinery is required.
Structural validation does not live-verify supplied status or authorship.
A claimed build, release or production state needs matching recorded evidence;
free-text notes, personas and local UI selections cannot establish that state.

### Synthetic cardinality example

For Caldova Industrial AG, synthetic `RP-2026-001`, revision 1, could cover the
Service Operations Domain and one declared hand-over scope. A Service request
review Feature contains retained AC and a proposed Review screen WP in a
proposed Service Portal Subsystem. Tech Stack and real owners remain to confirm.
A second WP may contribute to an AC with one PRIMARY owner. None of these names,
IDs or examples allocates a real package, records sign-off or grants consent.

## 3. Approved conversational method: state, phases, checks and compatibility

### Two independent state axes

| Axis | Allowed source and meaning |
|---|---|
| Envisioning | Hypothesis, Validated, Designed, Handed over; evidence/review states, never runtime claims. |
| Engineering | Later lifecycle columns derived read-only from the exact Capability Baseline; missing remains not-yet-reported. |

Validated requires reviewed evidence for the stated scope; Designed additionally
requires the reviewed requirements/design and proposed AC/WBS/readiness mapping.
Handed over requires the reviewed exact package plus actual recorded delivery
evidence identifying revision, date and receiving role/destination scope.
Export alone must not advance that state. Envisioning notes cannot populate
build, release or production columns. Imported baseline errors remain errors.
The board must show source/as-of/environment and gaps without implying live sync.

### Thirteen English SDLC phases

| Phase | Responsibility and evidence boundary |
|---|---|
| Triage | Receiver checks package fit, ownership, completeness and scope; receipt is not acceptance. |
| Specification | Refine requirements, AC and any Given/When/Then drafts with accountable owners. |
| Gate Spec | Record the applicable engineering specification decision; business sign-off alone is insufficient. |
| Planning | Receiver agrees implementation dependencies and bounded work; no plan is produced here. |
| Test Design | Define test coverage, doubles, data and evidence expectations before implementation. |
| Implementation | Approved Coding Agent or engineer implements the WP; phase records are not agents. |
| Review | Read-only checkers and deterministic checks supply findings; a reviewer is not human approval. |
| Integration | Combine approved slices with integration and regression evidence. |
| SIT | System Integration Testing against the agreed integration boundary and environment. |
| Acceptance | Record actual accountable acceptance against the exact scope and evidence. |
| Gate Go-Live | Record applicable readiness and authorised go-live decision; never infer from tests alone. |
| Release | Record actual release evidence, version and environment; a note is not deployment. |
| Operate & Learn | Record reviewed observations and improvement proposals; no autonomous self-learning claim. |

Reference gate or regulated merge variants are customer design guidance only.
They never weaken this repository's human-only labels, settings, merge, release
or deployment controls. [AGENTS](../../AGENTS.md) remains authoritative;
the [policy catalogue](../../.github/agent-policy/README.md) remains Proposed.

### Shift-left readiness and scoped terminology checking

Before signed-off hand-over, record applicability, owner role, evidence and
blocking gaps for integration truth, DEV availability per Tech Stack, service
doubles, synthetic data, CI duration and Preview affordability. Unknown remains
to confirm; no invented endpoint, environment, licence, budget or default policy.
Affordability questions do not install FinOps or authorise financial operations.

The naming profile scopes checks to generated prose/display text. Report
findings internally and block customer builds containing prohibited terms there.
Legitimate business/product names must remain usable in their proper meaning.
Only narrow schema-aware machine-ID, provenance, history, licence and attributed-
quote exemptions are permitted; no whole-document bypass or global replacement.
An exemption never clears restricted content for sharing. Imported historical
IDs remain traceable without importing their terminology as new phase authority.

### Rename, migration and bootstrap

New installs register only `frontier-software-factory`, not the legacy skill too.
Update explicit routing, invocation examples and skill-path references coherently.
Migration explicitly reads old inputs and writes new files with source/revision
maps and named gaps. Preserve originals/history; inherit neither business sign-off
nor engineering-status authority. Document legacy installed-copy handling rather
than assuming registration removes it; historical releases and URLs stay intact.
Retain bounded reads, safe paths/aliases/links, actual hashes, original-ancestry
privacy/sharing checks, deterministic bytes and failure-safe new destinations.
Validation failure writes no deliverable; late I/O failure yields no success
receipt, preserves inputs/prior good outputs and reports any partial new target.
The RP route is offline and template-independent. Explicit bootstrap requires
actual new acquisition and a compatible immutable pin for the renamed template;
no main, older, stale or incompatible-source fallback. Renaming is not compatibility.
A selected unsupported attachment blocks bootstrap with a named compatibility
gap; never rename or silently drop HTML to satisfy the old receiver.
Preserve FinOps exclusion, ordinary sourced-value gaps and offline UX/Workspace
boundaries; no app-code generation, tracker creation or live operation is added.

### P1-P11 adoption and acceptance

P1-P11 retain the supplied review's proposal identifiers; descriptions are
customer-neutral assessments, not independently verified source statements.
Adopted/adapted means approved design intent, not delivered code.

| Proposal | Disposition and contract | Testable acceptance |
|---|---|---|
| P1 | Adapted: Software Factory terminology and canonical skill/template rename in 2.0; optional Preview retained. | New registration/routing uses `frontier-software-factory`; old releases and historical source pins remain unchanged; actual repository rename is human-only. |
| P2 | Adopted: thirteen named SDLC phases, a Coding Agent per WP and separate read-only checkers. | Phase records do not create agent identities; deterministic checks remain separate; personas confer no phase authority. |
| P3 | Adapted: Domain, Subsystem and Tech Stack are separate dimensions. | Reject multi-Domain Feature/multi-Subsystem WP; preserve split links and unknown stack. |
| P4 | Adopted: default Requirements Package per Domain/scope, immutable revisions and exact business review; full repository bootstrap is optional. | RP export works without a template; no repository is emitted by default; refuse in-place revisions and inherited sign-off; retain requirement IDs and existing file/privacy hardening. |
| P5 | Adopted: separate Envisioning state and read-only evidence-bound Capability Baseline. | Export alone cannot mark Handed over; notes cannot set engineering status; malformed/conflicting status fails; superseded/mismatched revisions cannot supply current status; dated reports show as-of without an invented TTL. |
| P6 | Adapted: proposed WBS with exactly one PRIMARY accountable WP per in-scope AC. | Refuse missing/duplicate PRIMARY coverage, dangling references and dependency cycles; allow contributors; create no issues or implementation Tasks. |
| P7 | Adopted: stable acceptance identities, optional Given/When/Then drafts and mockup-element mapping. | Preserve FR/NFR/AC/use-case IDs; reject unresolved element-to-AC links; label behavioural drafts for Specification refinement, never approval. |
| P8 | Adapted: one authoritative naming profile, generated identity consumer and scoped terminology exemptions. | Detect conflicting profile/config and prohibited generated terms; customer builds block violations without blanket quote exemptions or bans on legitimate business names. |
| P9 | Adopted as owner/evidence-backed shift-left readiness questions, not invented engineering decisions. | Preserve unknowns and explicit draft gaps for integration, environments, test doubles, synthetic data, CI and preview affordability; applicable blocking gaps prevent signed-off hand-over. |
| P10 | Adapted: HTML remains an optional workshop reference, not the requirements contract or a build dependency. | Validate canonical JSON/Markdown without HTML; reject projection/hash/reference mismatches and self-referential digests; final export digests remain external. |
| P11 | Adapted: reference Gate Spec/Gate Go-Live pattern with an evidence-backed regulated merge-policy variant. | Missing policy stays unknown; business sign-off does not substitute for Gate Spec; no receiving-side guidance weakens this repository's human-only controls. |

## 4. Delivery decomposition and verification

This is approved design-level sequencing, not approval of a file-level
implementation plan. Real tracking and drafting may proceed; workers need
subsequent exact-plan approval and readiness. No release is authorised.

| Proposed work package | Dependency | Future route, subject to approval |
|---|---|---|
| Contracts and rename | Written design and receiver coordination | Builder for contracts/registration; parent coordinates receiving-template identity. |
| Naming and identity | Contracts | Builder for profile/consumer/checker contracts; docs-agent for glossary prose. |
| AC, readiness and WBS | Contracts, naming | Builder for accountable coverage/refusals and readiness model. |
| Producer, migration and bootstrap | Contracts, naming, AC/readiness | Builder; template-independent RP route before optional pinned bootstrap. |
| Baseline and board model | Contracts, AC/readiness | Builder for exact revision/environment evidence and independent state axes. |
| Renderer and demo | Naming, baseline/board, package projection | Renderer for offline display; synthetic Caldova evidence only. |
| Documentation, package and E2E | All reviewed slices | Eligible prose to docs-agent; builder/renderer and parent integrate actual verification. |

Only after exact-plan approval, use fresh bounded code slices and test-first changes;
no overlapping concurrent edits. Parent serialises shared contracts/generation
and integrates returns. Spec/quality reviewers supply findings, not human approval.
Future approved work updates PRD requirements/A.12/A.13 and solution-design flows/
B.9, routing, reader guidance, Wiki and catalogues together; no historical rewrite.
Test malformed contracts, cardinality, coverage, provenance, privacy, exemptions,
no-output-on-validation-failure, late failure, determinism and installed isolation.
Include revision-mismatch versus dated-report cases and external-receipt/no-self-hash checks.
Demonstrate Caldova RP -> **real receiver validation** -> Capability Baseline ->
board, with exact revisions and separate evidence at each boundary. Mocks and
schema-only checks do not prove receiver execution, delivery or actual host support.
Require full `python tools/dev.py check` and renderer `python tools/dev.py site e2e`.
Historical releases, raster fixtures and hashes remain immutable; any finite
2.0 raster profile follows actual measured preservation, not renamed old proof.
Repository rename/settings, template releases, ready/approval labels, merge,
release and deployment remain human-only even after design/plan approval.

### Blocking gates and current validation evidence

| Gate | Exact blocker / required evidence |
|---|---|
| Written design and section 4 | The presented written design and sequencing were approved by the explicit commit/push and subagent request above; this is not formal GitHub approval. |
| Real intake/readiness | Epic #119 exists. Bounded work items need real governing links, accountable owner and acceptance; readiness labels are human-only and must be verified separately. |
| Detailed implementation plan | Drafting is authorised; explicit approval of the completed exact plan is required before delegated implementation. |
| Publication boundary | Only generic Caldova-only design/planning records may be committed/pushed; underlying internal inputs and unrelated content remain excluded. |
| Receiving-template coordination | Confirm the actual renamed repository, compatible receiving contract, migration and acquired immutable pin; no new receiver compatibility is verified here. |
| Delivery and host acceptance | Actual delivery/receiver and scope-specific host evidence are unavailable for 2.0; export, mocks and earlier 1.13 results cannot substitute. |
| Required full gate | Parent ran `python tools/dev.py check` against these drafts on 11 December. Template drift, repository rules, documentation and neutrality passed; Ruff/ESLint were unavailable. Three pytest collection errors from an unrelated system `tools` package ended the run with `GATE FAILED: tests failed`. |
| Isolated diagnostic attempt | An isolated interpreter removed the `tools` shadowing. The product-baseline unittest run showed errors/failure and was stopped rather than expanding this design task into unrelated remediation; no final totals or full-suite pass are claimed. No product code was changed. |
| Draft documentation validation | Parent ran `python tools/dev.py docs --strict`: 0 errors. Local metadata, links and traceability checks do not verify external issues, approval or full L1 success. |

The documentation subagent ran no commands; the parent supplied the execution
evidence above. No ready issue, full quality-gate pass, product completion,
release or further approval is inferred.
