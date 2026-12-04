# User Experience GA designation

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-04 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted preparation from the maintainer's explicit GA request |
| Status | Maintainer GA product decision recorded; 1.12.1 preparation version assumed, not publication approval |
| Scope | Promote delivered offline UX1 only; preserve immutable 1.12.0 and all functional/host boundaries |
| References | [Catalogue](README.md), [#106](https://github.com/urruegg/frontier-envisioning/issues/106), [Idea](../ideas/2026-12-03-user-experience.md), [Approved UX1 specification](2026-12-03-user-experience-foundation-design.md), [GA plan](../plans/2026-12-04-user-experience-ga-plan.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md) |

## Decision and immutable boundary

The maintainer requested: **"can you please markt \*\*1.12.0 as GA including
the frontier-user-experience as GA."** This is a product designation for the
delivered offline model/showcase, not an instruction to claim new functionality.
1.12.0 is already a normal published GitHub release. Its released UX metadata
and HTML still say Preview and must remain byte-identical.

The assistant asked whether to prepare a new patch or record a retrospective
documentation-only decision. The user was unavailable. Preparing **1.12.1**
is the explicit next-unused-patch assumption; the maintainer must confirm it
before publication. No separate written-plan approval, formal GitHub approval,
protected label or manual acceptance is inferred. Implementation is direct,
not delegated.

## Required outcome

1. The next candidate ships the same nine named skills: **eight GA**, including
   optional UX, and optional **Preview Factory**. FinOps remains source-only.
2. UX metadata is `maturity: ga`, `optional: "true"` and
   `requires_preview_ack: "false"`; no financial acknowledgement is introduced.
3. Package, repository, installer and extracted-source checks enforce the
   exact named 1.12.1 contract. Historical 1.12.0 Preview fixtures still work
   and reject forged GA metadata.
4. The current HTML says **GA UX - Offline simulation** without removing
   simulation, evidence, selection, permission or confirmation safeguards.
   The separate Teams host remains visibly Preview.
5. Procedures, current documentation, package inventory and five real
   Playwright images agree with the new designation and unreleased patch.
6. Earlier release assets/tags/records, input fixtures and hashes are unchanged.
   A new finite raster profile needs measured equality of all generated
   Identity inputs before replay; unnamed future versions remain refused.
7. Genuine RED/GREEN and full L1/L2 cover the changed contracts. Report actual
   package hashes, skips, host/manual gaps and source-qualified evidence.

## Unchanged exclusions

No live MCP server/Teams bridge, business write-back, new authentication,
tenant provisioning, React/SwiftUI source generator, runtime dependency or
deployment is added. No UX schema, authored consent, permission or persisted
approval changes. GA is the maintainer's product designation, not Microsoft/
Apple provider GA, tenant/native certification, financial readiness or sharing
clearance. UX2-UX4 and actual Cowork/manual acceptance remain separate.
