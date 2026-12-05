# Implementation-plan catalogue

| Field | Value |
|---|---|
| Version | 1.26 |
| Date | 2026-12-05 |
| Author | Original catalogue author not recorded; Copilot SDK in VS Code, AI-assisted consolidation; AI assistant (AI-assisted #87 plan catalogue maintenance) |
| Status | Maintained catalogue; approval belongs to the linked records, not this guide |
| Scope | Current and historical implementation plans; specifications live in docs/specs |
| References | [Docs](../README.md), [Ideas](../ideas/README.md), [Specs](../specs/README.md), [Sprints](../sprints/README.md), [Layout issue](https://github.com/urruegg/frontier-envisioning/issues/18), [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [Exact plan](2026-12-05-control-plane-workspace-1130-plan.md), [SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md) |

Current #110 exact plan 0.3 is human-approved and retained byte-for-byte
(`f1a0f36b…`). [SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md)
records actual approval/readiness, reviewed implementation and outstanding
final integration. Its original draft wording is an approval-time record,
not current permission/status. Older #108 catalogue states retain intake context.

The revised #110 plan includes complete Python/JS/CSS working units, explicit
private/review destinations, separate internal twins/engine reference, corrected
DOM/focus contracts and nonduplicating fixture helpers. Active Superpowers is
used without installation-path guesses. Parent's corrected documentation
validation now passes; see [SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md#parent-planning-validation).
The NOT RUN statements in the initial planning row refer to its documentation
author, not later parent checks. Exact approval is recorded in the sprint;
post-prose/whole gates remain pending.

The [#108 plan](2026-12-05-wiki-skill-brandkit-plan.md) has been simplified
after parent self-review: no one-version source-rewriting tool or duplicate
generic parity test; shared metadata helpers, measured fixture-only recipes,
manual policy patches and image RED before generation. Exact plan approval
and actual 205/223 evidence remain pending. The parent verified
[#8](https://github.com/urruegg/frontier-envisioning/issues/8) closed at
**2026-11-28T09:46:48Z**. Protected instructions still name legacy routing;
closure does not prove migration. Older blocker statements below are
historical checkpoints, not a current open-#8 claim; no hooks change here.

The parent-owned native intake baseline is complete, exit 0:
**ALL GATES PASSED**, 1,257 passed / 4,513 subtests, 22 skips and 219 DOM.
No command remains running and the revised plan has no wait/restart
dependency on that baseline before a later approved bump. This unchanged
product/proposal evidence does not approve the exact plan or establish
new wiki/brandkit acceptance.

| Plan | Owner during execution | Tracking and delivery evidence |
|---|---|---|
| [Control plane and offline Workspace 1.13.0](2026-12-05-control-plane-workspace-1130-plan.md) | `@urruegg` accountable; approved exact plan 0.3 retained byte-for-byte, bounded units reviewed; parent integration in progress | [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [M UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [M Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [SPRINT-017 actual approval/progress](../sprints/SPRINT-017-control-plane-workspace.md), [receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7438638393); CP13-01–08/WS13-01–08; PR113 `aeb4098`, SHA256 `f1a0f36b1e3ca0b54a6dd0a1ed3ef8a4a324d4ce3b0f4a3050546ceb945d2a39`; post-prose/whole gates pending |
| [Solution wiki and skill identity reference](2026-12-05-wiki-skill-brandkit-plan.md) | `@urruegg` accountable; human selected subagent-driven execution, proposed docs-agent/builder and parent integration; exact plan not approved | [#108](https://github.com/urruegg/frontier-envisioning/issues/108), [idea](../ideas/2026-12-05-wiki-skill-brandkit.md), [formal design](../specs/2026-12-05-wiki-skill-brandkit-design.md), [SPRINT-016](../sprints/SPRINT-016-wiki-skill-brandkit.md), [proposal approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629), [Draft #109](https://github.com/urruegg/frontier-envisioning/pull/109); confirmed 1.12.2, exact written-plan approval/readiness and 205-input/223-asset measurement pending; no implementation |
| [User Experience GA patch](2026-12-04-user-experience-ga-plan.md) | `@urruegg` accountable; direct preparation, not delegated | [#106](https://github.com/urruegg/frontier-envisioning/issues/106), [idea](../ideas/2026-12-03-user-experience.md), [GA supplement](../specs/2026-12-04-user-experience-ga-design.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md); maintainer GA request recorded, next-unused 1.12.1 assumption needs confirmation before publication |
| [UX1 user experience foundation](2026-12-03-user-experience-foundation-plan.md) | `@urruegg` accountable; scoped builder/renderer execution | [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [approved written spec at `93b552d`](../specs/2026-12-03-user-experience-foundation-design.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md), human-merged [#101](https://github.com/urruegg/frontier-envisioning/pull/101); actual plan/execution approval and exact-tree CI/local-target baseline amendment on 3 December; final implementation gates still required |
| [POSIX customer publication amendment](2026-11-30-posix-publication-plan.md) | `@urruegg` accountable; same C2 continuation; AI author is not approver | [#87](https://github.com/urruegg/frontier-envisioning/issues/87), [Draft #96](https://github.com/urruegg/frontier-envisioning/pull/96), [existing idea](../ideas/2026-11-27-cowork-install-compatibility.md), [approved v0.5 section 12](../specs/2026-11-29-value-customer-privacy-design.md#12-posix-publication-identity-amendment), [actual exact-plan approval](../sprints/SPRINT-014-cowork-install-compatibility.md#exact-posix-plan-approval-30-november-2026); plan at `6a6b875`, SHA256 `40034b79...9d44c50e`, and qualified CI candidate sequence approved in conversation; scoped normal Caldova-only draft-branch push after source/neutrality checks; raw reports/real customers excluded; native RED/GREEN and release acceptance not yet claimed |
| [Value correctness and customer privacy](2026-11-29-value-customer-privacy-plan.md) | `@urruegg` accountable; final SHA256 `1b81b141...aae1f5ab` approved for local implementation | [#87](https://github.com/urruegg/frontier-envisioning/issues/87), [existing idea](../ideas/2026-11-27-cowork-install-compatibility.md), [written spec](../specs/2026-11-29-value-customer-privacy-design.md#9-approved-plan-and-storage-failure-clarification) approved at `8f40313`, [SPRINT-014](../sprints/SPRINT-014-cowork-install-compatibility.md); final correction passed strict documentation validation; actual `approve_final_plan=true` after fingerprint presentation; sequential B→R→C→D/parent execution, implementation and full gates outstanding; no public sharing or release authority |
| [NEXT 1.11.1 Cowork install compatibility](2026-11-27-cowork-install-compatibility-plan.md) | `@urruegg` accountable; plan at `7c522ca` approved for subagent execution | [#87](https://github.com/urruegg/frontier-envisioning/issues/87), [idea](../ideas/2026-11-27-cowork-install-compatibility.md), [approved written design](../specs/2026-11-27-cowork-install-compatibility-design.md), [SPRINT-014](../sprints/SPRINT-014-cowork-install-compatibility.md), [approval/blocker receipt](https://github.com/urruegg/frontier-envisioning/issues/87#issuecomment-7224405112); Task 0 blocked on actual human #8 baseline/readiness; no implementation or host validation claimed |
| [1.11 Cowork health and FinOps exclusion](2026-11-26-plugin-health-and-finops-exclusion-plan.md) | `@urruegg` accountable; spec `c26991e` and plan/execution `b3174a1` actually approved | [Bug #81](https://github.com/urruegg/frontier-envisioning/issues/81), [idea](../ideas/2026-11-26-plugin-health-and-finops-exclusion.md), [approved design](../specs/2026-11-26-plugin-health-and-finops-exclusion-design.md), [SPRINT-013](../sprints/SPRINT-013-agent-factory-handover.md), [PR #80](https://github.com/urruegg/frontier-envisioning/pull/80), [actual plan receipt](https://github.com/urruegg/frontier-envisioning/issues/81#issuecomment-7194451667); actual implementation/health results still required |
| [Agent Factory offline production](2026-11-25-agent-factory-offline-implementation-plan.md) | `@urruegg` accountable; actual full W1-W4 plan/readiness approval at `5dbfc8a` | [#72](https://github.com/urruegg/frontier-envisioning/issues/72), verified [W0 #73](https://github.com/urruegg/frontier-envisioning/issues/73), [idea](../ideas/2026-11-25-agent-factory-handover.md), [approved spec](../specs/2026-11-25-agent-factory-handover-design.md), [SPRINT-013](../sprints/SPRINT-013-agent-factory-handover.md); actual execution/results in sprint, no completed-product or protected-operation claim |
| [Agent Factory W0 and roadmap](2026-11-25-agent-factory-handover-plan.md) | `@urruegg` accountable; actual approvals/evidence in the linked sprint | [#72](https://github.com/urruegg/frontier-envisioning/issues/72), bounded [#73](https://github.com/urruegg/frontier-envisioning/issues/73), [idea](../ideas/2026-11-25-agent-factory-handover.md), [spec](../specs/2026-11-25-agent-factory-handover-design.md), [SPRINT-013](../sprints/SPRINT-013-agent-factory-handover.md); offline source/receiver reference verified; actual Cowork deferred/not performed; exact production plan remains separate |
| [Release evidence simplification](2026-11-25-release-evidence-simplification-plan.md) | `@urruegg` accountable; written spec at `67dc9a5` and subsequent actual plan/execution at `22f512f` approved | [#67](https://github.com/urruegg/frontier-envisioning/issues/67), [idea](../ideas/2026-11-24-release-evidence-simplification.md), [spec](../specs/2026-11-24-release-evidence-simplification-design.md), [SPRINT-012](../sprints/SPRINT-012-release-evidence-simplification.md); bounded #68/#69/#70 implementation, results pending |
| [Process governance and SAP grounding](2026-11-17-process-governance-sap-grounding-plan.md) | `@urruegg` accountable; written spec and subagent-driven plan/readiness at `35ad763` approved | [#59](https://github.com/urruegg/frontier-envisioning/issues/59), [parent #58](https://github.com/urruegg/frontier-envisioning/issues/58), [SPRINT-011](../sprints/SPRINT-011-process-grounding-and-optional-systems.md); bounded runtime #60 handoff, no implementation or full-gate result yet |
| [PR-gated operating model](2026-11-14-pr-gated-operating-model-plan.md) | `@urruegg` accountable; spec `8de16ca`, subagent plan/readiness `e8ea6bd` | [#48](https://github.com/urruegg/frontier-envisioning/issues/48), [SPRINT-010](../sprints/SPRINT-010-pr-gated-operating-model.md); #49 contracts and #50 bootstrap/full local gates verified; identity/intake/eligibility/release adoption pending |
| [Caldova gallery extension](2026-11-13-caldova-gallery-extension-plan.md) | `@urruegg` accountable; inline plan/readiness approval at `8be6aa8` after written spec `4ef63d1` | [#41](https://github.com/urruegg/frontier-envisioning/issues/41), [SPRINT-008](../sprints/SPRINT-008-caldova-gallery-extension.md); ten real captures and full local gate verified; PR/CI separate |
| [Agent FinOps baseline](2026-11-12-agent-finops-baseline-plan.md) | `@urruegg` accountable; actual subagent-driven plan/readiness approval at `efb3468` | [#35](https://github.com/urruegg/frontier-envisioning/issues/35), [decisions #36](https://github.com/urruegg/frontier-envisioning/issues/36), D1 #38 / D2 #37 / D3 #39 and [SPRINT-007](../sprints/SPRINT-007-agent-finops-baseline.md); implementation in progress, delivery not yet verified |
| [Version 1.9.2](2026-11-12-version-1.9.2-plan.md) | `@urruegg` accountable; mechanical preparation | [#33](https://github.com/urruegg/frontier-envisioning/issues/33), [SPRINT-006](../sprints/SPRINT-006-version-1.9.2.md); local gates/rebuild proof pass, live PR/CI separate |
| [Internal user documentation](2026-11-12-internal-user-documentation-plan.md) | `@urruegg` accountable; execution directed in conversation | [#31](https://github.com/urruegg/frontier-envisioning/issues/31), [SPRINT-005](../sprints/SPRINT-005-internal-user-documentation.md); local gates pass, PR/CI and human review separate |
| [SPRINT-004 implementation](2026-11-11-handover-1.9-preview-finops-plan.md) | `@urruegg` accountable; parent plus bounded workers under approved written plan | [#25](https://github.com/urruegg/frontier-envisioning/issues/25), [receipt](../intake/handover-1.9.0.md), [SPRINT-004](../sprints/SPRINT-004-handover-1.9-preview-finops.md); D0–D5 local technical delivery complete, human-merged [PR #29](https://github.com/urruegg/frontier-envisioning/pull/29), 11 November; release/manual acceptance separate |
| [Selective 1.7 intake](2026-11-10-handover-1.7-intake-plan.md) | `@urruegg` accountable; parent coordinates bounded builder/renderer/docs workers under approved plan | [#22](https://github.com/urruegg/frontier-envisioning/issues/22), human-merged [#23](https://github.com/urruegg/frontier-envisioning/pull/23), [receipt](../intake/handover-1.7.0.md), [SPRINT-003](../sprints/SPRINT-003-handover-1.7-intake.md); local technical integration completed in human-merged [PR #24](https://github.com/urruegg/frontier-envisioning/pull/24), 11 November, main `907c3ca`; release/manual acceptance separate |
| [Anonymised distribution](2026-11-10-anonymised-distribution-plan.md) | `@urruegg` accountable; inline AI-assisted maintenance | [#20](https://github.com/urruegg/frontier-envisioning/issues/20), [SPRINT-002](../sprints/SPRINT-002-anonymised-distribution.md); no external clearance inferred |
| [Plural documentation layout](2026-11-10-documentation-layout-plan.md) | `@urruegg` accountable; scoped AI-assisted cleanup | [#18](https://github.com/urruegg/frontier-envisioning/issues/18); maintainer-directed naming/removal amendment, evidence in [SPRINT-001](../sprints/SPRINT-001-docs-governance-and-accessibility.md) |
| [Master implementation/delegation plan](2026-11-09-docs-governance-implementation.md) | Parent coordinator; `@urruegg` accountable | [#6](https://github.com/urruegg/frontier-envisioning/issues/6); integration through human-merged [#15](https://github.com/urruegg/frontier-envisioning/pull/15); protected human work remains separate |
| [Documentation foundation](2026-11-09-documentation-foundation-plan.md) | Bounded docs/builder workers | [#10](https://github.com/urruegg/frontier-envisioning/issues/10), human-merged [#12](https://github.com/urruegg/frontier-envisioning/pull/12); compatibility-index contract superseded by #18 |
| [Governance prose](2026-11-09-agent-governance-plan.md) | Bounded governance worker | [#9](https://github.com/urruegg/frontier-envisioning/issues/9), [#13](https://github.com/urruegg/frontier-envisioning/pull/13), then main via #15; policies remain Proposed |
| [Accessibility](2026-11-09-accessibility-plan.md) | Renderer worker; bounded catalogue correction | [#7](https://github.com/urruegg/frontier-envisioning/issues/7), main via #15; [A6 verification](../intake/2026-11-10-accessibility-verification.md#a6-linked-catalogue-ci-failure-corrected) |
| [Human governance handoff](2026-11-09-human-governance-plan.md) | `@urruegg`; person only | [#8](https://github.com/urruegg/frontier-envisioning/issues/8) closed at 2026-11-28T09:46:48Z; historical final sign-off and ownership correction through human-merged [#17](https://github.com/urruegg/frontier-envisioning/pull/17) retained; protected instructions still name legacy routing, migration unverified |

## Historical implementation plans

| Plan | Record |
|---|---|
| [Cowork M0 intake](2026-11-08-cowork-m0-implementation-plan.md) | Initial engineering intake; [design](../specs/2026-11-08-cowork-intake-design.md) |
| [Handover 1.6](2026-11-09-handover-1.6-plan.md) | 1.6 intake and reproduction; [design](../specs/2026-11-09-handover-1.6-design.md) |
| [Workflow legend](2026-11-09-workflow-legend-plan.md) | Sticky legend correction; [design](../specs/2026-11-09-workflow-legend-design.md) |

Use `YYYY-MM-DD-<topic>-plan.md` for numbered test-first tasks with exact files,
commands, expected results and dependencies. Keep specifications in the
[specification catalogue](../specs/README.md), not in this folder.

The original historical records retain their format and status. Only the six
named pre-governance specs/plans are exempt from new metadata; their local links
and catalogue coverage still apply. Current plans require the six-field header.
Original approval evidence belongs to the linked records and sprint; it does not
activate policies, authorise protected actions or promise a delivery date.
