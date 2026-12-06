# 1.13.0 — Control plane and offline workspace

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-05 |
| Author | AI assistant; documentation-only formalisation |
| Status | Human design/exact-plan/readiness approved; reviewed units, integration in progress |
| Scope | Two bounded M work packages, existing HTML UX and optional offline Workspace; requested target 1.13.0, no milestone or deadline |
| References | [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [Actual approval](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md), [Sprint](../sprints/SPRINT-017-control-plane-workspace.md), [PRD](../prd.md), [Architecture](../solution-design.md) |

## Goal and evidence

**Current qualification, 5 December 2026 (AI-assisted maintenance):**
[SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md#human-approval-and-implementation-checkpoint)
records the 14:14:36 +01:00 approval of PR #113 `aeb4098`, both specifications
and unchanged plan 0.3 SHA256
`f1a0f36b1e3ca0b54a6dd0a1ed3ef8a4a324d4ce3b0f4a3050546ceb945d2a39`.
Workspace `fe9609b` and renderer `8037dbb` are reviewed/committed; reference
R1/R2 cleared, awaiting coherent integration. Current 1.13.0 is not released
or deployed; whole gates/package/CI and human hand-off remain outstanding.
The initial planning statements below retain their checkpoint, not current
approval or predecessor merge status. No protected labels are inferred.
Approval is commit-qualified, not approval of this maintenance revision.

Make the role-based offline showcase a coherent control plane and give an
engagement safe source/outcome/state planning without treating files or model
flags as permission or proof of a remote workspace. `@urruegg` is accountable.

The real issue receipt records approval of the customer-neutral proposal
SHA256 `c8a8f98a34a9d66ac0ad01b1b7a5aec5b419022ba63d506908bcfb70976b1ce2`
and selection of subagent-driven execution. That approves design, not this
subsequently written exact plan, labels, implementation completion or main
publication. Classified documents, downloaded code and screenshots remain
local/unimported; only independently neutral technical material and Caldova
examples are in scope.

## Approaches already considered with the human

| Approach | Trade-off |
|---|---|
| Approved: refactor existing offline HTML and add stdlib planning/checking with human hand-off | Useful bounded delivery using existing contracts; no remote creation or runnable app claim. |
| Host-specific Graph execution adapters | Potential automation, but requires actual host APIs, permissions and separately approved runtime/policy work. |
| Runnable React/SwiftUI and collaboration provisioning | Larger toolchain/security/tenant work; not covered by HTML concepts, remains separate. |

Preserve the approved first approach; do not reopen execution-mode selection.
The two specifications own testable CP13 and WS13 acceptance. The shared plan
owns exact tasks and finite integration.

## Intake and boundaries

Verified issue bodies name the owner and two M slices; their live labels do not
include Ready or approval, their assignee lists are empty and milestones null.
Do not infer label/assignment changes from the decision receipt.

Base is the supplied verified 1.12.2 candidate
`b397e96dbe8458a5892d497ff05c17aa9c52030b`. PR109 is reported open/unmerged;
stacked feature development is permitted, but human predecessor merge is
required before 1.13.0 main/release hand-off. Published 1.12.0 and old profiles
remain immutable. #8 is CLOSED; closure does not prove routing migration.
Protected reconciliation is separate human work, not a reopened issue or
delegation prerequisite; no controls change.

The corrected Workspace contract keeps three explicit project areas:
`golden_source`, `outcomes`, `internal_outcome` (internal twins under outcomes).
The private engine-room locator/record reference is separate unverified host
data in the private engagement record, never inferred from the project listing
or copied into project/review outputs. Unknown nested fields remain preserved
in a separate private proposed-record destination.

No material new product decision is proposed. Initial exact-plan/readiness/
measurement prerequisites are superseded only by the actual sprint evidence,
not invented approval. Post-edit docs/tests are not run by this prose author.
