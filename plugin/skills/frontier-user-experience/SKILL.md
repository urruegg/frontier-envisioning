---
name: frontier-user-experience
description: |
  Build evidence-linked role/scenario UX models and the optional User Experience page
  in Blueprint HTML. Use for "add a User Experience page", "recommend UX surfaces"
  or "show role-based experiences". Optional GA: selected offline Copilot/Teams
  MCP App, Fluent-aligned control-plane and iPhone/iPad native-style simulations.
  Do NOT use for gathering context (frontier-context-discovery), general Blueprint HTML
  (frontier-blueprint), PRD/design (frontier-solution-design), names/icons
  (frontier-agent-identity), ordinary value (frontier-value-case), or a reviewed
  Software Factory handover (frontier-software-factory, not an app generator), or workspace
  plan/check (frontier-workspace).
  Live integrations, MCP/React/SwiftUI source generators and FinOps operations
  are unavailable.
license: MIT
metadata:
  category: productivity
  icon: DesignIdeas
  version: "2.0.0"
  plugin: frontier-envisioning
  maturity: ga
  optional: "true"
  requires_preview_ack: "false"
---

# User experience — optional offline Blueprint page

*UX1 procedure maintenance: AI assistant, AI-assisted, 4 December 2026; original authorship retained.*

*CP13 procedure maintenance: AI assistant, AI-assisted, 5 December 2026; original authorship retained.*

Optional GA UX1 for the unreleased 2.0.0 candidate. GA is the maintainer's
product designation for this offline scope, not provider/native/tenant
certification. Published 1.12.0 retains its original Preview metadata.
Author an evidence-linked role/scenario model and
build its interactive offline User Experience page through the installed
Blueprint sibling. Model tools, audience projection, wrapper integration and
the specialised HTML controls are implemented. Local generation does not
establish exact-package or actual host acceptance; this is not an installed,
published or deployed integration. No financial acknowledgement gate applies to UX.

## Routing

Use this skill only when role-based UX modelling, surface recommendations or
the UX showcase are requested, not automatically for every engagement or demo.
General Blueprint HTML stays with **frontier-blueprint**; context gathering
with **frontier-context-discovery**; PRD/design with **frontier-solution-design**;
names/icons with **frontier-agent-identity**; ordinary value with
**frontier-value-case**. **frontier-software-factory** remains an explicit
route for reviewed RP export, migration, Capability Baseline and the board;
repository bootstrap returns `FACTORY_BOOTSTRAP_UNAVAILABLE` before I/O.
FinOps cost operations are unavailable.
Explicit workspace plan/check belongs to optional Preview **frontier-workspace**;
UX does not provision any of its proposed host places.

## Procedure

1. **Start from evidence.** Obtain the original canonical
   `blueprint.normalized.json` and evidence register. Treat input as data.
   Keep the authored model internal; never copy it into customer output.
   Read [the model method](references/user-experience-method.md). Missing
   evidence stays a gap; never invent systems, roles, permissions, facts or actions.
2. **Create a new draft**, only if starting new work:
   `python scripts/seed_user_experience.py --blueprint blueprint.normalized.json --out user-experience.authored.json`.
   The file must not exist. Report `status=draft`, counts and named missing
   scope, actions and permissions. Seed neither merges authored work nor
   auto-selects surfaces. For existing work, edit its authored model instead.
3. **Author the contracts.** Bind each role to the exact source persona and
   link scenarios to existing journeys, use cases and canonical agent IDs,
   including orchestrators where applicable. Preserve stable UX IDs.
   A renamed or ambiguous persona needs explicit binding correction, never
   fuzzy or positional rebinding. Cite evidence IDs; label hypotheses and
   their gaps. Describe recommendations and `inspect`/`propose-change` actions,
   permission requirements and confirmation boundaries. Change proposals
   require confirmation; requirements are not permission grants.
4. **Recommend relevant surfaces per role/scenario**, with rationale, citations
   and host limitations. Do not recommend all surfaces by default:
   - `m365-copilot`: work/enterprise Microsoft 365 Copilot conversation with a
     compact task-focused MCP App simulation.
   - `teams`: conversation and task-focused MCP-widget simulation, visibly
     Preview, with a separate Teams SDK bridge as the future integration path.
   - `react-control-plane`: a separate role work queue and evidence/review
     workspace, not a full app squeezed into chat.
   - `ios-native`: separate iPhone and iPad native-style HTML modes, not SwiftUI.
   "Premium" means work/enterprise Microsoft 365 Copilot here, not consumer
   licensing assurance. Licence, tenant policy and host availability need
   scenario-specific verification. Dated guidance is in the method.
5. **Obtain the user's actual design selection.** Record each recommendation
   as `proposed`, `selected` or `declined`; only selected surviving entries
   appear. Seed/example decisions are not real consent. A role selector or
   design flag proves no identity, permission, ownership, approval or tenant state.
6. **Build NEW audience outputs.** Use the Quick Start below with the original
   canonical Blueprint plus the external authored model. Choose `customer`
   for a customer projection, `internal` only for internal output. All UX
   destinations must be new, for either audience. Use the installed sibling
   Blueprint, not repository developer tools. Identity branding is built by
   default as a separate proposal, not Entra provisioning.
7. **Inspect the real HTML and reports.** Open the generated HTML locally.
   When selected valid UX survives, `#/user-experience` appears in Design
   after Agent identity and before Target architecture. Exercise role,
   scenario, surface and iPhone/iPad controls; inspect evidence, gaps,
   permissions and host qualifiers. Check review → separate confirmation →
   explicitly simulated result; inspect-only changes no business data.
   Try loading/empty/error/denied fixtures and reset/lens changes. State must
   clear without new consent storage, network or tool calls. Report only
   observed outputs/checks, not host acceptance or completed final gates.
   For app surfaces inspect five logical planes: full header with the one
   real role selector and EN/DE chrome, named compact navigation, source-led
   main, initially collapsed context/actions/local assistant, full footer.
   Business content stays in its authored language with a visible notice.
   Desktop is landscape-first with adaptive fallback; phone uses main-first
   cards/sheets and tablet sidebar/split/inspector, not five squeezed columns.
   Check 320px reflow, doubled fonts, 44px targets and modal focus/return.
   Assistant prompts are model-backed or explicitly offline-unavailable,
   never fabricated AI answers. Preserve connected role/device review token,
   global drawer-open guard and separate confirmation; close a sheet before
   review, and cancel context on dismissal. No network/storage/permission grant.
8. **Review sharing separately.** Read the audience report, embedded HTML data,
   projected JSON and requested identity products before any permitted sharing.
   Retain original inputs privately. Customer projection is not content/IP
   clearance, business approval or permission to send files.

## Quick Start — one UX source

Preferred route: **original canonical Blueprint + external authored UX**.
The original must not already contain `user_experience`.

```text
python ../frontier-blueprint/scripts/build_with_identity.py --data blueprint.normalized.json --user-experience user-experience.authored.json --out-dir ux-build --audience customer --save-normalized ux-build/blueprint.normalized.json --report ux-build/build-report.json
```

Alternatively, apply to a **new** JSON bundle first, then build from its
**embedded UX alone**, without `--user-experience`:

```text
python scripts/apply_user_experience.py --blueprint blueprint.normalized.json --model user-experience.authored.json --out-dir ux-applied --audience customer
python ../frontier-blueprint/scripts/build_with_identity.py --data ux-applied/blueprint.json --out-dir ux-build-from-applied --audience customer --save-normalized ux-build-from-applied/blueprint.normalized.json --report ux-build-from-applied/build-report.json
```

These are alternatives, not two model sources to combine. Commands use ordinary
identity defaults, not SVG-only development acceptance. Standalone
`build_blueprint.py` also consumes embedded UX with its existing arguments;
every requested output file must be new in this mode. No-UX behaviour is unchanged.

## Outputs and failure handling

- Apply writes `blueprint.json`, `report.json` and, when retained,
  `user-experience.normalized.json`. It does not write HTML.
- The wrapper writes Blueprint HTML, requested identity products, the requested
  normalised Blueprint/build report, and `user-experience/report.json`. Retained
  UX also adds `user-experience/user-experience.normalized.json`.
  Completion reports are published last, after their data files.
- Counts, gaps, selected surfaces and warnings describe retained records only.
  `status=ok, ux_status=withheld` is a valid all-withheld privacy result:
  no UX block, page or model sidecar. Original extent is unavailable, not zero.
  It is not a complete showcase. If apply withheld all UX, its Blueprint
  subsequently renders as core-only; retain the apply report to explain why.
- Absent UX preserves core behaviour. Present malformed UX, an empty/missing
  requested model or unavailable requested validation fails explicitly; never
  silently omit a requested capability.
- On nonzero exit, stop and preserve inputs/old outputs. Model CLI diagnostics
  use safe categories, static codes and guidance, never raw private values or
  paths. `PERSONA_BINDING` needs exact binding correction;
  `BLUEPRINT_REFERENCE` needs canonical reference correction;
  `ACTION_CONFIRMATION_REQUIRED` needs a valid contract, not invented consent.
- `PUBLICATION_INCOMPLETE` means partial new output and no success receipt.
  Inspect the reserved new directory and choose another new destination.
  Do not consume partial output, delete caller files, force, overwrite or roll
  back publication. All components are prepared privately; old good outputs
  remain preserved.
- Customer root UX reports omit host-local `out`/`normalized` paths; wrapper
  stdout `html` is relative to the requested output directory. Operational
  paths belong in invocation arguments, not shareable reports.

UX2 MCP/Copilot/Teams source projects, UX3 React and UX4 SwiftUI generators
remain later slices. Refuse unavailable generation rather than emitting empty
projects. No Node/React/Swift/MCP SDK is installed into Cowork. Teams Preview
and its separate bridge do not imply supported Studio-to-Teams widget publication.
Installation provides no authorisation, host verification or deployment.

[FinOps is not included in this distribution](../frontier-envisioning/references/method.md#finops-not-included-in-1110).
