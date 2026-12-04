# Role-based Frontier User Experience

| Field | Value |
|---|---|
| Version | 0.4 |
| Date | 2026-12-04 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted intake from human decisions |
| Status | Umbrella/UX1 and execution plan approved; UX1 implementation review; no protected Ready label inferred |
| Scope | Evidence-led user experience showcase and synthetic-data MCP, React and SwiftUI starter sources |
| References | [Catalogue](README.md), [Epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [Design](../specs/2026-12-03-user-experience-design.md), [UX1 specification](../specs/2026-12-03-user-experience-foundation-design.md), [Approved UX1 plan](../plans/2026-12-03-user-experience-foundation-plan.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md) |

## Problem and outcome

Architecture and agent definitions do not show a workshop participant what
their day-to-day experience will feel like. Add an optional
`frontier-user-experience` skill that recommends suitable experiences per role,
obtains the user's selection and generates a new page in the existing offline
blueprint plus separate runnable starter sources.

Support Microsoft 365 Copilot MCP Apps, the separate Teams SDK Preview
MCP-widget path, a Fluent UI React role-based control plane, and native
SwiftUI iPhone/iPad. Recommendations, evidence, human review and simulated
actions must agree across the selected outputs.

## Human choices and alternatives

On 3 December the human chose clickable HTML plus code, synthetic-data mocks
with integration adapters, recommendation followed by confirmation, and a
shared UX model with template-based generation. Bespoke independent generation
and an app-first blueprint replacement were not selected.

The human rejected the first chat design and requested MCP/MCP Apps rather
than Adaptive Cards. They approved the revised section including explicitly
labelled Teams Preview, then the model and staged acceptance sections.
Microsoft's dated host and UX guidance is linked in the design; Copilot Studio
publication to Teams is not the documented Teams widget bridge.

Private examples are inspiration for generic patterns only. No private
content, identifiers, paths, screenshots or application code is copied.
Committed examples use fictitious Caldova Industrial AG.

## Draft delivery and boundaries

Accountable owner: `@urruegg`. Epic #99 tracks four bounded slices:
foundation/HTML, MCP/chat, React and SwiftUI. Each needs its own real issue,
reviewed slice specification, implementation plan and readiness evidence.
Do not treat this umbrella as a medium-sized ready implementation item.

Python generation and the HTML remain offline. Runtime SDKs belong to the
generated projects, not the plugin. Nothing auto-deploys or changes a business
system. UX starters do not replace or silently extend the existing Agent
Factory full-repository handover. FinOps is not included.

The human approved the written umbrella specification at `106912e`, selected
development target 1.12.0/P1 and requested a separate UX1 specification before
planning. The conversational UX1 refinement was approved with UX-owned stable
role IDs bound to existing personas. Real child #100 tracks the foundation.
The later `approve-ux1-and-plan` response approved written UX1 at `93b552d`.
At that earlier checkpoint the draft plan awaited review and no execution
was requested. The human subsequently approved proceeding after planning
PR #101, then approved the measured Task 0 baseline amendment. The actual
decisions and source-qualified implementation evidence are recorded in
[SPRINT-015](../sprints/SPRINT-015-user-experience.md). UX1 now includes the
offline model/page; UX2-UX4 remain future slices. No schedule, protected Ready
label, release permission or implementation sign-off is inferred.
