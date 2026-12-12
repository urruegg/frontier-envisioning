# Frontier User Experience

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; offline simulations are not live apps |
| Scope | Optional GA UX1 role/scenario modelling, selected surfaces and fresh audience outputs |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-user-experience/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Review how a proposed agent-assisted task could feel before implementing it,
with evidence, permissions-to-resolve and human confirmation visible.

![Neutral person-chat reference tile illustrating role-based conversational task review for Frontier User Experience](../../brandkit/assets/frontier-user-experience.png)

[SVG reference](../../brandkit/assets/frontier-user-experience.svg).
Native icon: `DesignIdeas`; documentation glyph: `person-chat`.
Optional GA in current unreleased 1.13.0, retaining 1.12.1's designation;
published 1.12.0 remains original UX Preview. Reference images are documentation assets.

## Purpose and routing

Use “Recommend Caldova UX surfaces” or “Show role-based experiences”.
Do not add UX to every engagement or default demo. General HTML stays with
[Blueprint](frontier-blueprint.md), context with
[Discovery](frontier-context-discovery.md), design with
[Solution Design](frontier-solution-design.md), and names/icons with
[Identity](frontier-agent-identity.md).
A later full reviewed starter handover belongs to [Factory](frontier-software-factory.md),
not an MCP/React/SwiftUI app generator. Live application generation is unavailable.
Explicit workspace plan/check belongs to optional Preview
[Workspace](frontier-workspace.md), not this UX simulation.

## Inputs

- **Required:** original canonical normalised `frontier-blueprint/1.0` and
  evidence register, plus an authored
  [`frontier-user-experience/1.0`](../../../plugin/skills/frontier-user-experience/references/user-experience-method.md)
  model. Obtain/author/review the Blueprint through its actual procedure.
- **Required for publication validation:** exact unique journey/persona
  bindings, valid role/scenario/use-case/canonical agent ancestry, actions,
  relevant recommendations, actual design selection and dated host profiles.
  Hypotheses need named gaps, evidence claims need known citations.
- **Optional:** existing authored model for continued editing. Seed does not
  merge it. The [Caldova example](../../../plugin/skills/frontier-user-experience/examples/caldova-user-experience.json)
  is synthetic and its selected flags prove no actual consent.

Keep authored originals private. Choose **one** source: original Blueprint
without UX plus external model, or already applied Blueprint with embedded
UX alone. Source audience consistency is a validation check, not clearance.

## Steps and commands

From the **repository root**, after reviewing the original Blueprint:

```powershell
python plugin/skills/frontier-user-experience/scripts/seed_user_experience.py --blueprint working/frontier/caldova/blueprint.normalized.json --out working/frontier/caldova/user-experience.authored.json
```

1. Expect a new `status=draft` model with named scope/action/permission gaps,
   not selected surfaces. The destination must not exist.
2. Author exact bindings and scenario/action contracts. Use cases and agents,
   including orchestrators where appropriate, must belong to the scenario
   journey; retain UX IDs. Recommend only suitable surfaces with rationale.
3. Obtain the user's actual selection and record proposed/selected/declined
   recommendations. Change proposals require confirmation; requirements are
   not permissions.
4. Apply to a **new** audience bundle, then build from embedded UX alone:

   ```powershell
   python plugin/skills/frontier-user-experience/scripts/apply_user_experience.py --blueprint working/frontier/caldova/blueprint.normalized.json --model working/frontier/caldova/user-experience.authored.json --out-dir working/frontier/caldova/ux-applied --audience customer
   python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/ux-applied/blueprint.json --out-dir working/frontier/caldova/ux-build-from-applied --audience customer --save-normalized working/frontier/caldova/ux-build-from-applied/blueprint.normalized.json --report working/frontier/caldova/ux-build-from-applied/build-report.json
   ```

   Alternatively skip apply and use the original plus external model:

   ```powershell
   python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/blueprint.normalized.json --user-experience working/frontier/caldova/user-experience.authored.json --out-dir working/frontier/caldova/ux-direct-build --audience customer --save-normalized working/frontier/caldova/ux-direct-build/blueprint.normalized.json --report working/frontier/caldova/ux-direct-build/build-report.json
   ```

   Never combine these sources. Every UX destination must be new for either
   audience. Installed usage runs from `frontier-user-experience` with
   `scripts/…` and `../frontier-blueprint/scripts/build_with_identity.py`,
   using actual absolute local paths and installed siblings.
5. Inspect the actual HTML/reports and separately review the entire share set.
   Do not publish an authored source model or private working folder.

## Outputs

Apply writes detached `blueprint.json`, retained
`user-experience.normalized.json` when applicable, and `report.json`; no HTML.
Wrapper output adds HTML, proposed identity products, requested normalised
Blueprint/build report and `user-experience/report.json`; retained UX adds
`user-experience/user-experience.normalized.json`. Completion reports come last.
Counts/gaps/surfaces/warnings describe retained records only.

All-withheld customer UX is a valid privacy result: no UX block/page/model
sidecar and unavailable original extent, not zero or a complete showcase.
If apply withholds all UX, the next build is core-only; retain its apply
report to explain why. Customer root UX reports omit host-local output/
normalised paths; wrapper stdout HTML is relative to its output directory.

## Caldova example

For a synthetic purchase requester, propose inspecting buying-channel evidence
and reviewing a change proposal before separate confirmation. Recommend a
compact Copilot task widget; Teams is a separate experimental Preview host
path, not automatic availability or Studio-to-Teams publication.
A sales role's meeting brief can be inspect-only, with iPhone compact
navigation and a distinct iPad split view. Obtain actual design selections;
the example's “selected” data does not grant either role permissions.

## Review and failures

Open **Design > User Experience** when selected data survives. Check exact
role/scenario lenses, evidence, gap/permission/host qualifiers, at most two
primary inline chat actions, review → separate confirmation → simulated
result, cancel and inspect-only behaviour.
Try labelled loading/empty/error/denied fixtures and reset/device/lens changes;
state must clear with no new consent storage, service or tool call.

App surfaces have five logical planes: full header with **one** real role
selector, named compact navigation, source-led main, initially collapsed
context/actions/local assistant and full footer. EN/DE is chrome only with
authored-language notice, not translated evidence/KPIs. Desktop is landscape-
first with fallback; phone uses main-first cards/sheets, tablet sidebar/split/
inspector. Local prompts are model-backed or offline-unavailable, not AI answers.
Preserve connected role/device review token and global open-drawer guard;
close a mobile sheet before review, use one modal and retain focus return,
separate confirmation, cancel/reset. 320px/doubled-font/44px measurements
do not certify manual device/zoom/screen-reader or older-browser support.
The 5 December Fluent/Apple sources do not refresh 3 December MCP/Teams facts.

`PERSONA_BINDING` requires exact authored correction, not fuzzy/positional
repair; `BLUEPRINT_REFERENCE` requires canonical references;
`ACTION_CONFIRMATION_REQUIRED` requires a valid contract, not invented consent.
Missing/malformed requested UX or validator fails explicitly, never a quiet
core-only fallback. On `PUBLICATION_INCOMPLETE`, preserve partial new output,
choose another new destination and issue no success claim; no delete, force,
overwrite or rollback. Retain original ancestry when resolving privacy.

## Limits

UX1 is offline HTML simulation: no live MCP/Copilot/Teams integration,
React source, SwiftUI app, business writes or identity provisioning.
Microsoft 365 declarative-agent MCP Apps and Teams' Preview SDK widget
bridge are distinct dated paths. GA is a product designation, not provider,
native-device or tenant certification. Selectors, local confirmation and
customer projection confer no permissions, approval or sharing clearance.

**Back:** [Catalogue](README.md). **Next:** [eight-image walkthrough](../ux-identity.md)
and [actual capture provenance](../../demo/user-experience.md).
