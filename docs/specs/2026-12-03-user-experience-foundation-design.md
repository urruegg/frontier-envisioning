# UX1: user experience foundation design

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-03 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted foundation design from human decisions |
| Status | Written specification at 93b552d approved; implementation-plan review pending; not Ready |
| Scope | 1.12.0/P1 planning target: shared UX model, optional skill and offline HTML showcase only |
| References | [Catalogue](README.md), [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [Epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [Approved umbrella design](2026-12-03-user-experience-design.md), [Draft implementation plan](../plans/2026-12-03-user-experience-foundation-plan.md), [Idea](../ideas/2026-12-03-user-experience.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md), [Existing blueprint schema](../../plugin/skills/frontier-blueprint/references/blueprint-schema.md) |

## 1. Outcome and actual approval boundary

Implement a complete offline User Experience showcase, driven by one
evidence-linked model, without claiming that the later MCP, React or SwiftUI
source generators are already available.

The human approved the umbrella written specification at `106912e`, then
explicitly selected a separate UX1 specification before implementation
planning. They selected development target **1.12.0**, priority **P1**,
`ux-owned-role-ids`, and `Approve UX1 foundation design`. These are actual
decisions from the 3 December conversation. Accountable owner: `@urruegg`.

The subsequent `approve-ux1-and-plan` response explicitly approved the written
foundation specification at `93b552d8d4b76691638c97396e27058f7930042b`
and requested a draft implementation plan only, not implementation.
No implementation plan, readiness decision, protected label, version bump or
product change is approved.
Priority P1 was applied as an existing issue label; no protected label or
missing classification label was created.

## 2. Scope and outputs

UX1 includes:

- The optional `frontier-user-experience` procedure and offline model tooling.
- Evidence-based surface recommendations and actual user selection before
  presenting a generated showcase as selected.
- A new conditional page in the existing blueprint, with all four experience
  families supported as simulations.
- A draft authored UX JSON, audience-appropriate normalised UX JSON, the
  existing blueprint HTML and an explicit build report.

The authored draft is an internal working input, not automatically a customer
deliverable. A customer build emits only projected model/data/report content,
never a copy of the unprojected authored input.

UX1 emits no MCP server, Copilot/Teams integration project, React project or
SwiftUI project. Those remain UX2, UX3 and UX4. If asked for them, the UX1
procedure states they are unavailable in this slice; it neither invents a
command nor returns an empty project as success.

## 3. Exact business-data contract

The source schema identifier is `frontier-user-experience/1.0`. It is a JSON
object with the following fields. Record identifiers are non-empty, unique
within their collection and preserved when an authored record is edited.
References use identifiers, never array positions or display labels.

| Field | Required content |
|---|---|
| `schema` | Exact schema identifier above |
| `meta` | `blueprint_id`, `title`, `version`; build-controlled `audience` |
| `roles[]` | `id`, `label`, `persona_bindings[]`, `src[]`, `provenance`, `gaps[]` |
| `scenarios[]` | `id`, `role_id`, `journey_id`, `use_case_ids[]`, `agent_ids[]`, `title`, `goal`, `recommendation`, `actions[]`, `src[]`, `provenance`, `gaps[]` |
| `surface_recommendations[]` | `id`, `scenario_id`, `surface`, `rationale`, `decision`, `src[]`, `provenance`, `gaps[]` |
| `host_profiles[]` | `surface`, `support`, `checked_on`, `sources[]` and human-readable `limitations[]` |

`host_profiles[].sources` contains `{title, url}` records with HTTPS URLs;
`checked_on` is an explicit ISO calendar date, not the build's current date.
`support` is `documented`, `preview` or `design-target`. The curated initial
profiles distinguish documented Copilot support, Teams Preview and the two
proposed app targets. UX1 has no `tenant-tested` state or automatic support
promotion.

### Existing references and stable roles

`meta.blueprint_id` must match the normalised blueprint's `meta.id`.
`journey_id` refers to `domains[].id`; use cases belong to their declared
journey. Agent references use the blueprint's existing normalised agent IDs,
including the journey's orchestrator where applicable. Unknown or cross-linked
entities are explicit errors, not repaired by matching the first name.

Existing personas have no stable ID. A UX role owns its own stable `id` and
has one or more `persona_bindings`, each exactly:

```json
{"journey_id": "D1", "persona_role": "Procurement lead"}
```

This is an illustrative Caldova binding, not a claim that the curated example
already contains that persona. Each binding must resolve to exactly one
`domains[].personas[].role` in its declared journey. Role text is matched
exactly against normalised source text; there is no fuzzy name matching.
Missing or duplicate matches fail and name the affected UX record internally.
Changing a display label never changes a binding.

A renamed source persona requires an explicit authored binding update.
The existing UX ID is retained when it is still the same intended role;
the tool must not silently create a replacement or rebind by array index.
The seed operation creates a new draft rather than merging or overwriting
an existing authored model. Repeating it on identical inputs is deterministic.
UX1 does not add persona IDs to the core blueprint or migrate older data.

### Provenance and evidence

`src` contains existing evidence IDs. `provenance` is `evidence` or
`hypothesis`. Evidence-backed records need at least one valid source.
A hypothesis has a non-empty `gaps` explanation and is visibly labelled.
Neither status proves that a source is shareable or that a user has approved
a business action.

Each recommendation has `summary`, `why` and `src[]`. An action or
recommendation may have its own sources; its effective ancestry also includes
its scenario, role, bound personas and referenced business entities. The
projection must not recover restricted content by trusting a public child flag
or removing only its citation.

### Surface selection

The only UX1 surface identifiers are:

- `m365-copilot`
- `teams`
- `react-control-plane`
- `ios-native`

Each scenario/surface pair occurs at most once. `decision` is `proposed`,
`selected` or `declined`. The skill presents the recommendations and records
the user's actual selection. Only `selected` entries appear as generated
surface previews. A stored decision is design data, not proof of identity,
business approval or sharing permission.

Publication requires at least one selected scenario/surface and all of its
required references. A seed with no usable personas/scenarios reports a draft
with explicit gaps; it is not a successful publishable UX build.

### Actions

Each scenario action contains:

| Field | Rule |
|---|---|
| `id`, `label` | Stable scenario-local ID and outcome-oriented label |
| `kind` | `inspect` or `propose-change`; never an executable command |
| `description` | What the proposed operation would do |
| `agent_id` | Existing agent participating in this scenario |
| `permission_requirements[]` | Human-readable integration requirements, not asserted grants |
| `requires_confirmation` | Required boolean; must be true for `propose-change` |
| `primary` | Required boolean; at most two primary actions in an inline chat preview |
| `src[]` | Valid evidence IDs or an explicit inherited hypothesis |

There are no URLs to invoke, secrets, arbitrary HTML, executable expressions
or remotely supplied scripts in the action model. A proposed MCP tool name
may be supplied as optional `proposed_tool` explanatory text, never invoked.
Unknown action kinds and change proposals without confirmation fail validation.
Demo role selection is a presentation lens, not authorisation.

## 4. Page and interaction contract

The route is `#/user-experience`, in Part 2 Design after Agent identity and
before Target architecture. Data is embedded as `user_experience`.
An absent block preserves the old route set. A present invalid block fails
the build instead of being hidden.

The showcase shell contains:

1. A permanent offline-simulation notice and host-support/Preview status.
2. Role and scenario controls restricted to the selected, surviving model.
3. Confirmed surface controls.
4. The preview, evidence access, design gaps and permission requirements.
5. A labelled demo-state control and a reset control.

Keep role, surface and device selectors outside inline chat widgets.
Start with the first selected scenario in source order. If a changed role
has no selected scenario, show an explicit empty state rather than a different
role's data. Do not retain hidden or stale selections.

The ordinary scenario flow is:

1. Show user intent, the named agent and a recommendation.
2. Open supporting evidence through the existing evidence interaction.
3. Inspect the proposed action and its consequences.
4. For a change proposal, show a separate confirmation step with cancel.
5. Only after confirmation, show an explicitly simulated outcome.

The demo-state control offers `normal`, `loading`, `empty`, `error` and
`denied`. These are synthetic presentation fixtures, not observed service
responses or a way to override permissions. In loading/denied/empty states,
change actions are unavailable. Error states offer an explicit return to the
normal simulation; they do not imply an actual retry against a service.

Reset or changing role/scenario/surface clears simulated decisions and
confirmation state. Cancel performs no simulated change. Double activation
must not produce duplicate simulated outcomes. No new localStorage consent,
business approval, telemetry or workshop-verdict system is introduced.

### Four specialised previews

| Surface | Required UX1 presentation |
|---|---|
| Copilot | Conversation context plus a compact task-focused MCP App simulation; at most two primary actions; contextual expanded review alongside chat |
| Teams | Conversation plus the same task's MCP-widget simulation, a persistent Preview label, and host-specific expanded review rather than a claim of Studio-to-Teams widget support |
| React control plane | A role work queue with selected scenarios, recommendation/details and an evidence/review pane; full-app navigation is acceptable here, not inside chat widgets |
| Apple | Separate iPhone and iPad preview modes: compact task navigation versus an adaptive split-layout concept; both clearly labelled native-style HTML simulations, not running SwiftUI |

No nested chat input, full product navigation or multiple unrelated workflows
inside an inline MCP widget. Follow the dated Microsoft guidance and host
distinctions in the umbrella specification. The four previews need not be
pixel-identical to current proprietary host chrome.

## 5. Projection, errors and publication

Validate against the original normalised blueprint before rendering. Audience
selection belongs to the existing build boundary; a model's claimed audience
does not override it.

For customer output, calculate effective restrictions before generic
scrubbing. Exclude a role/scenario/action/selection if its required source
ancestry or business binding is internal or unresolved. Rebuild retained
references and selectors from surviving records; do not retain orphaned
actions, hidden labels, IDs or cached details. A retained scenario may lose
an optional action, but never silently substitute a different action.

If projection removes all selected scenarios, omit the customer UX block
and route and report that content was withheld. This valid privacy result
is distinct from malformed input and a successful full UX showcase.
Customer reports must not reveal withheld identifiers, titles, private
paths, evidence content or internal model text.

Validate each action's primary-count rule in its actual chat presentation.
Escape all data with existing renderer helpers; do not interpret strings as
HTML. Preserve the existing strict CSP and icon terms.

Use the existing normalisation, audience and identity-build boundaries.
Do not fork a second complete blueprint generator or weaken other domains'
privacy/financial validation. Build into private temporary staging; publish
only after validation succeeds. Failure preserves previous good output.
Inputs and their original history remain unchanged.

The report uses `status: draft`, `status: ok` or `status: error`; an otherwise
successful audience-projected build with no shareable UX additionally reports
`ux_status: withheld`. It records counts, gaps,
selected surfaces and warnings only at the permitted audience. An error
returns a non-zero exit status. It never labels a draft or withheld page as a
complete showcase.

## 6. Affected areas and packaging

The later plan must name exact changes in:

- New `plugin/skills/frontier-user-experience/` procedure, standard-library
  scripts, method/schema reference and synthetic Caldova example.
- Existing Blueprint normalisation, audience projection and identity wrapper;
  one explicit optional UX input, not automatic UX generation.
- `src/renderer/` route, state, rendering and styles; regenerate the template
  through the existing tool.
- Unit/self-test and DOM/browser coverage; package registration, finite
  version inventory and source-budget tests.
- Current plugin/engineering user guidance, PRD, solution design and
  development changelog, without rewriting historical release records.

Preserve the accepted 1.11.1 artefacts. The agreed development target is 1.12.0;
verify its availability and approved plan/readiness before using the bump tool.
Fit at most 20 extra files besides root `SKILL.md`, and validate the actual
staged/installed source inventory. UX1's new skill does not register FinOps
or alter Factory's source-transfer, ZIP or receiving-template contract.

## 7. Acceptance and verification

| ID | Testable foundation acceptance |
|---|---|
| UX1-01 | A synthetic role/scenario fixture selects each of the four surface families; only confirmed selections render and the existing blueprint remains unchanged as an input. |
| UX1-02 | Missing/renamed/ambiguous persona bindings, duplicate IDs, wrong blueprint ID, cross-journey use cases and unknown agent/evidence references fail with useful diagnostics before replacing good output. |
| UX1-03 | Authored UX IDs survive supported edits; reseeding is a new deterministic draft, not an implicit merge or approval. |
| UX1-04 | Missing UX preserves sparse/legacy builds; malformed present UX fails; valid selected UX places the route exactly after Agent identity. |
| UX1-05 | Role/scenario/surface/device controls update the actual preview; empty selections show no other role's data and stale selection state is cleared. |
| UX1-06 | Recommendation/evidence/review/cancel/confirm/result flows work; a change never reaches a simulated success without confirmation, and reset/switch removes that state. |
| UX1-07 | Demo loading/empty/error/denied states are visibly synthetic, disable inappropriate actions and never call a service or claim a real operation succeeded. |
| UX1-08 | Chat previews enforce at most two primary actions, stay task-focused and show host limitations/Teams Preview. Expanded review and iPhone/iPad modes are distinct. |
| UX1-09 | Internal, unresolved and public-child/private-parent ancestry cannot leak through the HTML, JSON, model, report, evidence dialog or preview text. Withholding all UX produces an explicit privacy result, not a malformed customer page. |
| UX1-10 | Repeated builds with identical inputs produce byte-identical intended outputs; invalid writes preserve prior good outputs and all inputs. |
| UX1-11 | No external requests, CDN, runtime dependencies, unsafe HTML injection, new approval persistence or silent mock/live fallback enters the blueprint or Python generator. |
| UX1-12 | Keyboard focus survives selection/expansion/reset; dialogs return focus correctly; light/dark and 320px reflow pass the repository's existing accessibility/browser checks. |
| UX1-13 | The staged/installed skill satisfies the source budget and produces the expected model/HTML without repository-only imports. Unsupported starter-source requests are explicitly identified as later slices. |
| UX1-14 | Failing tests precede each introduced code behaviour; focused model/CLI/DOM tests turn green; the final full gate and browser results are pasted into the draft implementation PR. |

Run the applicable tests from existing unit/pipeline, plugin self-test, DOM and
Playwright runners. The implementation plan must supply exact new selectors,
fixtures, commands and expected red/green outcomes. No MCP host acceptance,
React compilation or SwiftUI build is claimed by this foundation slice.

The current full-gate attempt is not green: the existing identity-kit
preservation case reproduces `RasterProfileError: input catalog.html hash
differs`. Do not modify its expected hashes, immutable records or version to
skip it. Resolve its actual baseline/environment cause separately before
implementation readiness; documentation gates passing are not a waiver.

## 8. Next human gate

The written UX1 specification at `93b552d` is approved. Review the linked
bounded implementation plan next; no further specification approval is
requested for unchanged approved scope. Obtain exact-plan approval and genuine
readiness before execution. The sprint now has a full record because a real
draft plan supplies its required links; that does not make the item Ready.
