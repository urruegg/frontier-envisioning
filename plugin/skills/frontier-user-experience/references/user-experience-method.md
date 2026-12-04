# User experience model method

This optional Preview checkpoint validates and projects business data offline.
The existing Blueprint builders can embed the model; the specialised showcase
page is subsequent UX1 work. It cannot invoke tools or create app projects.
All Caldova examples are synthetic; their stored decisions are not consent.

## Contract

`schema` is exactly `frontier-user-experience/1.0`. Unknown fields and incorrect
types fail with `UXError(ValueError)`. `normalise` returns a deep detached copy,
preserving source order and authored IDs; it never mutates or repairs its inputs.

| Collection | Fields |
|---|---|
| `meta` | `blueprint_id`, `title`, `version`, `audience`; optional draft `gaps[]` |
| `roles[]` | `id`, `label`, `persona_bindings[{journey_id,persona_role}]`, `src[]`, `provenance`, `gaps[]` |
| `scenarios[]` | `id`, `role_id`, `journey_id`, `use_case_ids[]`, `agent_ids[]`, `title`, `goal`, `recommendation{summary,why,src[]}`, `actions[]`, `src[]`, `provenance`, `gaps[]` |
| `surface_recommendations[]` | `id`, `scenario_id`, `surface`, `rationale`, `decision`, `src[]`, `provenance`, `gaps[]` |
| `host_profiles[]` | `surface`, `support`, `checked_on`, `sources[{title,url}]`, `limitations[]` |

Identifiers are unique within each collection. Persona bindings resolve exactly
once by domain ID plus persona role text, not display label, position or fuzzy
matching. Renaming a source persona requires an authored binding correction;
retain the intended UX role ID. The core persona schema is unchanged.

The blueprint ID must match the normalised source. Audience is build-controlled
(`internal` or `customer`); a supplied source audience must agree with the
blueprint. This check is **not** privacy projection or sharing clearance.
Use cases and participating canonical agent IDs belong to the scenario's
journey. Orchestrator IDs are supported. Each role binds that scenario journey.

`provenance` is `evidence` (non-empty valid `src`) or `hypothesis` (named,
non-empty `gaps`). Every cited evidence ID must exist. Child recommendation and
action sources may be empty: their ancestry still includes scenario, role,
bound personas and business references. Hypotheses remain hypotheses.
Public-looking children never clear internal parent restrictions. Export only
the apply CLI's projected customer bundle, never the authored source model.

## Selection and actions

Surfaces: `m365-copilot`, `teams`, `react-control-plane`, `ios-native`.
Decisions: `proposed`, `selected`, `declined`. Scenario/surface pairs are unique.
Only actual user design selection justifies an authored `selected` value;
stored values do not prove identity, sharing permission or business approval.

An action has `id`, `label`, `kind`, `description`, `agent_id`,
`permission_requirements[]`, `requires_confirmation`, `primary`, `src[]`, and
optional `proposed_tool` plain explanatory text. Action IDs are scenario-local.
Kinds are `inspect` and `propose-change`; change proposals require confirmation.
Booleans are actual JSON booleans, not strings or integers. The agent participates
in the scenario. Selected chat surfaces allow at most two primary actions.
No invocation URLs, arbitrary HTML, executable fields or expressions are part
of this contract. Text is data, never an instruction to execute.

Host support is `documented`, `preview` or `design-target`, never `tenant-tested`.
`checked_on` is an explicit `YYYY-MM-DD` calendar date, not today's build date.
Sources require titles and HTTPS URLs without credentials. Source dates and
support labels are authored guidance, not fresh network or tenant verification.
The example's Copilot/Teams guidance is dated 3 December 2026; app targets are
proposals, not generated or tested React/SwiftUI applications.

## Draft versus publication readiness

`seed_draft(blueprint)` ignores any embedded authored UX model. It creates
deterministic opaque IDs from the blueprint ID and exact persona binding,
independent of array order. It copies only sourced persona goals, pain and help.
It invents no actions, permission requirements, business-entity associations,
host support or user decisions. Missing scope and selection remain named gaps.
An empty seed has explicit `meta.gaps`.

`normalise(..., publish=False)` permits those explicit incomplete drafts.
`publish=True` requires at least one valid selected scenario/surface with
use cases, participating agents and a dated host profile. This is a model check,
not publication. Neither function writes files or makes network calls.

## Model CLIs and projection boundary

```text
python scripts/seed_user_experience.py --blueprint blueprint.normalized.json --out user-experience.draft.json
python scripts/apply_user_experience.py --blueprint blueprint.normalized.json --model user-experience.json --out-dir ux-output --audience customer
```

Seed writes a **new** authored draft only. Its JSON summary has `status=draft`
and named missing `scope`, `actions` and `permissions`. It does not overwrite or
merge authored data, infer selection, or grant permission. `scope=draft` counts
describe only the new draft, with its named gaps and warnings, not readiness or
consent. Empty drafts can legitimately have zero records and explicit gaps.

Apply validates the source model against the **original** canonical blueprint
before doing any projection. `--audience internal|customer` controls the detached
result; `meta.audience` is not a sharing grant. A source audience inconsistent
with its original blueprint fails validation.

For customer output, apply loads the installed sibling Blueprint projector and
passes it a detached blueprint **without** its embedded `user_experience`.
This avoids re-entering the Blueprint UX hook. Financial and process
provenance stay intact and their existing refusals remain in force. Requested
but unavailable dependencies fail; there is no network or repository-tool
fallback, financial acknowledgement flag or consent bypass.

`project_customer(model, original_blueprint, projected_blueprint)` performs no
file writes. It evaluates source closure, bound personas and referenced
domains/use cases/agents using the original graph. Projected entity presence
and restrictions must also agree. Private or unresolved ancestry, including
source cycles and private agents cross-linked from required use cases, withholds
the dependent UX. Removing a public citation cannot clear a private parent.
Optional private actions are removed without substituting another action.
Selected surviving scenarios retain their authored IDs and hypotheses.
Roles, scenarios, selections and host profiles are pruned to the selected graph,
then revalidated against the projected blueprint with customer audience set.

Successful apply writes only:

- `blueprint.json`: detached audience-controlled blueprint, with retained UX.
- `user-experience.normalized.json`: retained audience-controlled UX only.
- `report.json`: the completion receipt, published **last**, with `status`,
  `audience`, `ux_status`, `scope`, `counts`, `gaps`, `selected_surfaces` and
  `warnings`. No raw source diagnostics, removed IDs, labels, source text or
  absolute input/staging paths are copied.

For `scope=retained`, counts cover roles, scenarios, actions, surface
recommendations, host profiles and unique named gaps in the retained model.
Gaps are de-duplicated in source order; selected surface IDs are unique and
sorted. Warnings use retained host limitations and static guidance for retained
hypotheses or missing actions. No original-input counts or core projector
diagnostic text are copied into customer reports.

If every selected UX scenario/surface is withheld, the pure API returns `None`;
apply succeeds with `status=ok, ux_status=withheld`, omits the UX block and writes
only `blueprint.json` and `report.json`. The source was valid; this is a privacy
result, not a malformed or publishable empty model. Its report has
`scope=unavailable`, null counts/gaps/selected surfaces and one generic withheld
warning. Null means the original extent is not disclosed, **not** that the
original model had zero records or gaps. Original restricted terms
are checked again after attachment. Customer output containing local absolute
paths is refused, including paths in shared UX metadata. These conservative
checks also refuse known withheld-only IDs or payload echoed into shared
metadata/host prose; independently sourced public records can share ordinary
text. They do not certify semantic DLP or sharing clearance.

Inputs and existing outputs are read-only. Both CLIs reject overlapping or
portable case-alias paths, links/reparse points, unexpected file types and
existing destinations. The destination's parent must already exist. All JSON
is deterministic UTF-8 with LF, staged privately before publication. Files are
published atomically and exclusively using local filesystem hard links;
unsupported filesystems fail explicitly. Apply exclusively reserves a **new**
output directory. There is no overwrite, arbitrary-directory ownership or
rollback over caller files. A late I/O failure can leave a newly reserved
partial bundle; do not consume it as success or retry into it. Preserve it for
inspection and choose a new directory. A data-link failure leaves no `ok`
report: `report.json` is linked only after every data file is present.
The error has `category=publication`, `code=PUBLICATION_INCOMPLETE`,
`publication_status=incomplete` and `success_receipt=false`. The producer never
recursively removes or takes ownership of an arbitrary caller directory.
No previous-good output is replaced.

Expected filesystem, JSON and UX errors return nonzero with JSON stdout and
non-private stderr. Each diagnostic has an allowlisted `category`, `code` and
static helpful `guidance`; raw exception messages, identifiers and filenames
are never printed by the CLI. In particular:

| Code | Category | Author correction |
|---|---|---|
| `PERSONA_BINDING` | `binding` | Resolve exact domain ID plus persona role against the original blueprint; retain intended UX IDs. |
| `BLUEPRINT_REFERENCE` | `reference` | Correct canonical blueprint/role/journey/use-case/agent/evidence references; do not substitute another entity. |
| `ACTION_CONFIRMATION_REQUIRED` | `action-confirmation` | Author `requires_confirmation=true` for a change proposal or revise it; this is not consent or execution. |

Other static categories cover model shape, JSON, paths, output conflicts,
dependencies, projection and customer-text sharing review.
Unexpected programming errors propagate. Neither CLI writes
HTML, installs a dependency, contacts a service or executes model content.
The skill has the seven intended source files.

## Blueprint build boundary

The standalone `build_blueprint.py` accepts embedded `user_experience`, with
its existing output/audience arguments; it has no separate UX source flag.
The wrapper accepts one optional explicit argument:

```text
python ../frontier-blueprint/scripts/build_with_identity.py --data blueprint.json --user-experience user-experience.json --out-dir ux-build --audience customer --no-png --save-normalized ux-build/blueprint.normalized.json --report ux-build/build-report.json
```

Choose either embedded UX or that explicit source, not both. A missing block
preserves ordinary core behaviour without importing the optional sibling.
Present null, empty or incorrectly typed UX is malformed, not absence.
An explicitly empty wrapper model path is likewise a refused request, not absence.
Unavailable requested validation is a nonzero error, never a successful note.
No additional UI interpreter, server or code-export flags are supplied.

The build preserves authored UX separately, normalises a detached Blueprint
base first to establish canonical IDs, then validates the unchanged model.
Authored IDs and exact persona bindings are not repaired. Customer identity
seeding uses public content, while final UX projection still uses original
normalised ancestry; it must not validate against a seed which has already
lost private sources. Financial and process original-source refusals remain.

Every wrapper UX request, including internal output, uses private staging and
requires new destinations. All requested components must validate before
publication. The final allowlist adds `user-experience/report.json` and
`user-experience/user-experience.normalized.json` only for retained UX. The
latter is audience-projected data, not a copy of the author file.
Customer certification checks actual embedded HTML data, copied Blueprint
JSON, the retained-model sidecar and report against original ancestry.

The optional build report and wrapper stdout include `user_experience` with
the same `status`, `audience`, `ux_status`, `scope`, `counts`, `gaps`,
`selected_surfaces` and `warnings` extent as the UX completion report.
Only retained scope is counted. An all-withheld result has no UX block or model
sidecar and unavailable original extent; it is not absent input, invalid input
or a completed full showcase. The specialised renderer page is not implemented
by this build-boundary checkpoint.

For UX customer builds, root reports omit `out` and `normalized` host-local
paths. The wrapper stdout receipt's `html` is an artifact filename relative to
its output directory; identity/product references remain relative. Caller
storage locations stay in invocation arguments, not shareable metadata.
Internal and no-UX root report interfaces are unchanged.

Standalone builds with present UX require **every** requested output file to be
new, for both audiences and also for all-withheld results. Existing ordinary
parent directories are allowed and missing ordinary parents can be created;
linked/reparse paths are refused. The existing UX publisher stages the complete
multi-location plan on destination filesystems before publication. Atomic,
exclusive hard links publish completed bytes; the completion report comes last,
after all data files exist and validate. Existing targets are refused before any
publication, and a racing target is never replaced. A late I/O failure may leave
partial **new** files with `PUBLICATION_INCOMPLETE` and no success receipt; no
caller file or directory is deleted. This is a fresh-output preservation policy,
not an all-or-nothing transaction across locations. No force flag is available.
Standalone builds without UX retain their old overwrite semantics.

Data files precede completion reports. Failure preserves existing good outputs;
a late publication failure may leave only a newly reserved partial destination
with no success receipt. Do not infer completion, delete caller directories,
reuse partial outputs or force publication. Identity/value/process products
keep their existing contracts and remain optional when not requested.
