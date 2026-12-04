# User experience model method

This optional Preview checkpoint validates business data offline. It cannot
project customer content, render a showcase, invoke tools or create app projects.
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
Public-looking children never clear internal parent restrictions. Until the
later projection boundary is implemented, do not export the model to customers.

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

The intended complete skill inventory has seven files: SKILL, library,
projection module, seed CLI, apply CLI, this reference and the example.
Only four exist at this checkpoint. The remaining files, operational procedure,
audience-safe outputs and renderer integration belong to subsequent tasks.
