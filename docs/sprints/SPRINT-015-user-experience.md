# SPRINT-015: Frontier User Experience

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-03 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted linked planning and approval attribution |
| Status | UX1 written specification approved; implementation plan awaiting review; not Ready |
| Scope | UX1 foundation planning for 1.12.0/P1; later MCP/chat, React and SwiftUI generators remain separate |
| References | [Catalogue](README.md), [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [Epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [Idea](../ideas/2026-12-03-user-experience.md), [Approved UX1 specification](../specs/2026-12-03-user-experience-foundation-design.md), [Draft UX1 plan](../plans/2026-12-03-user-experience-foundation-plan.md), [Draft PR #101](https://github.com/urruegg/frontier-envisioning/pull/101) |

## Outcome and work item

Prepare the optional shared UX model and offline blueprint page as the first
bounded slice. No code, version bump, generated output or runtime is changed
by this planning record.

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100) | [Role-based user experience](../ideas/2026-12-03-user-experience.md) | [UX1 written specification](../specs/2026-12-03-user-experience-foundation-design.md), approved at `93b552d` | [Draft implementation plan](../plans/2026-12-03-user-experience-foundation-plan.md) | `@urruegg` accountable | Actual baseline failure resolution, exact-plan approval, genuine readiness and proposed maturity confirmation | Draft plan review; not Ready; do not implement | [#101](https://github.com/urruegg/frontier-envisioning/pull/101); actual approval selections below |

UX2 MCP/chat, UX3 React and UX4 SwiftUI remain scoped in umbrella #99. They
have no invented child IDs or approval. Create their own real issues,
specifications and plans when those slices enter design.

## Actual human decisions

On 3 December the human selected HTML plus code, synthetic mocks with adapters,
recommendation then confirmation and a shared UX model. They replaced the
original Adaptive Card direction with MCP Apps and approved the separate
Teams SDK Preview path.

`approve-written-ux-spec` approved the umbrella at
`106912e74d23afcefd0ef308619eb614a400b67f`. The human then selected
`separate-ux1-spec`, version target 1.12.0, P1 and `ux-owned-role-ids`.
`Approve UX1 foundation design` approved the refinement.
`approve-ux1-and-plan` approved the written UX1 specification at
`93b552d8d4b76691638c97396e27058f7930042b` and requested a plan only,
explicitly not implementation.

No plan approval, execution-method choice, Ready decision, protected label,
independent review, release or deployment is inferred. Proposed optional
Preview product maturity is a plan-review decision, not an approved label.

## Baseline and actual verification

Planning branch: `docs/99-user-experience-design`, isolated from merged main
`5fcb59f8bcaf223017361080051d49997c2c0f3f`. Original user work remains untouched.
Live checks found #8 closed, #87 open and PR #96 merged; historical blocker
prose is not fresh baseline evidence. Protected files/settings stay untouched.

Documentation gates passed on the written specifications: strict docs reported
0 errors, neutrality reported 709 files and 0 findings, and whitespace checks
passed. The final plan/catalogue content requires its own fresh validation.

The requested full product check is not green. Its first attempt failed from
a shared Python import collision. After isolated local dependency restoration,
the second full run reported an existing-kit failure and was stopped.
The isolated identity preservation case reproduced:
`RasterProfileError: raster profile input catalog.html hash differs`,
one failure in 36.80 seconds. Raw logs remain outside Git; #101 contains the
actual attempt summary and qualification. Expected hashes and source were
not changed to make the gate appear green.

The plan's Task 0 blocks execution until the genuine baseline cause,
readiness and exact plan are resolved. No unrequested raster fix, weakening
of retained evidence or dependency audit fix is part of UX1 planning.
