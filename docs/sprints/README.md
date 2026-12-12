# Sprint catalogue

| Field | Value |
|---|---|
| Version | 1.38 |
| Date | 2026-12-11 |
| Author | Copilot SDK in VS Code; AI-assisted maintenance; AI assistant (AI-assisted #87 planning catalogue maintenance and #95 checkpoint maintenance) |
| Status | Maintained catalogue; approval belongs to the linked records, not this guide |
| Scope | Linked work, dependencies, blockers and validation evidence |
| References | [Docs](../README.md), [Idea catalogue](../ideas/README.md), [Spec catalogue](../specs/README.md), [Plan catalogue](../plans/README.md), [Issue](https://github.com/urruegg/frontier-envisioning/issues/6), [Compatibility #87](https://github.com/urruegg/frontier-envisioning/issues/87), [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [Exact plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md), [SPRINT-017](SPRINT-017-control-plane-workspace.md) |

Current [SPRINT-018](SPRINT-018-software-factory-2.md) records
[epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), its eight
work items and the 2.0.0 implementation branch. Human-merged PRs #128/#129
approved the exact plan 0.3 and C0 fingerprint. C0-C3/N1-N3/A1-A2/P1-P3/
B1-B2/R1-R2/D1-D2 are locally complete and reviewed, and final D3 L1/L2
validation passed. T1/T2, draft PR handover and human merge remain pending. No
protected label, release or deployment is implied.

Current [SPRINT-017](SPRINT-017-control-plane-workspace.md) records actual
written-spec/exact-plan/readiness approval and reviewed Workspace/renderer
units, cleared reference R1/R2 and current-guidance integration. Full 1.13.0
gates/package/CI passed; #114 is human-merged and
[1.13.0 is published](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.13.0).
The source-qualified [release checkpoint](SPRINT-017-control-plane-workspace.md#published-release-checkpoint)
records the exact package and separately published native Wiki.
Older intake checkpoints and rows below retain their historical context.

[1.11.1](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.11.1)
was also published on 30 November with the exact
[human acceptance receipt](https://github.com/urruegg/frontier-envisioning/pull/96#issuecomment-7287250776).
Its compatibility issues #81/#87/#90–#95 are now closed with source-qualified
receipts. #48/#58 are closed as deferred/not planned, not implemented.
Closed #8 has actual human routing/native-control adoption evidence; any
harness-specific drift remains a separate verification, not a reopened issue.

Parent strict docs previously FAILED because SPRINT-017's work table headings
did not match the contract. Its header is now exactly
`Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence`;
real links and AC content are retained.
The parent rerun now passes; see [planning validation](SPRINT-017-control-plane-workspace.md#parent-planning-validation).
Human readiness is evidenced separately in the sprint, not inferred from
planning checks. #8 is CLOSED; routing reconciliation is
separate human work, not a reopened issue/delegation prerequisite.

[SPRINT-016](SPRINT-016-wiki-skill-brandkit.md) records the corrected
parent checkpoint: CI 47490666421 **SUCCESS** (1,267 tests / 4,520 subtests,
12 skips, 219 DOM, 78 browsers); native baseline completed **exit 0**,
actual `python tools/dev.py check` ended **ALL GATES PASSED** (1,257 passed /
4,513 subtests, 22 skips, 219 DOM). No command remains running and no
baseline wait/restart is needed before a later approved bump. These unchanged
product/proposal-baseline results are not new wiki/brandkit acceptance or
revised-tree QA; exact plan approval remains pending.
The parent verified [#8](https://github.com/urruegg/frontier-envisioning/issues/8)
closed at **2026-11-28T09:46:48Z**. Protected instructions still name legacy
routing; closure does not prove migration and no hooks change in this slice.
Older dependency statements retain their dated checkpoints.

| Sprint | Goal | State |
|---|---|---|
| [SPRINT-018](SPRINT-018-software-factory-2.md) | Software Factory 2.0 package-first handover and independent engineering evidence; local reviewed implementation with receiver validation still blocked | [Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), [#120](https://github.com/urruegg/frontier-envisioning/issues/120)–[#127](https://github.com/urruegg/frontier-envisioning/issues/127), [idea](../ideas/2026-12-11-software-factory-2.md), [design](../specs/2026-12-11-software-factory-2-design.md), [plan](../plans/2026-12-11-software-factory-2-plan.md), [merged PR #128](https://github.com/urruegg/frontier-envisioning/pull/128) and [#129](https://github.com/urruegg/frontier-envisioning/pull/129); `@urruegg`; C/N/A/P/B/R/D1-D2 local and reviewed; D3 local L1/L2 passed; T1/T2, PR handover and merge remain |
| [SPRINT-017](SPRINT-017-control-plane-workspace.md) | Two approved bounded M slices: reviewed HTML control planes and optional Preview offline Workspace; final integration pending | [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [unchanged approved plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md), [actual approval/readiness](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7438638393); `@urruegg`, CP13-01–08/WS13-01–08; PR113 `aeb4098`, plan0.3 `f1a0f36b…`, 5 December 14:14:36 +01:00; Workspace `fe9609b`, renderer `8037dbb`, reference R1/R2 cleared; no milestone, protected label, whole gate or release inferred |
| [SPRINT-016](SPRINT-016-wiki-skill-brandkit.md) | Public technical repository wiki and licensed current-source nine-skill identity reference; confirmed 1.12.2 | [Draft #108](https://github.com/urruegg/frontier-envisioning/issues/108), [approved proposal](../ideas/2026-12-05-wiki-skill-brandkit.md), [formal spec](../specs/2026-12-05-wiki-skill-brandkit-design.md), [draft exact plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md), [actual approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629), [Draft #109](https://github.com/urruegg/frontier-envisioning/pull/109); `@urruegg` accountable; proposal approved/subagent choice, exact plan approval/readiness pending; AC-W108-01–08, no Ready label or implementation |
| [SPRINT-015](SPRINT-015-user-experience.md) | Evidence-linked user experience page and separate MCP, React and SwiftUI starters | [Epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [idea](../ideas/2026-12-03-user-experience.md), [approved umbrella `106912e`](../specs/2026-12-03-user-experience-design.md), [approved UX1 `93b552d`](../specs/2026-12-03-user-experience-foundation-design.md), [approved UX1 plan](../plans/2026-12-03-user-experience-foundation-plan.md); `@urruegg` accountable; 1.12.0/P1, actual plan and amended Task 0 baseline approved on 3 December; UX1 execution authorised, later generators separate |
| [SPRINT-014](SPRINT-014-cowork-install-compatibility.md) | NEXT 1.11.1 Cowork install compatibility and lossless canonical Identity consolidation | [#87](https://github.com/urruegg/frontier-envisioning/issues/87), [idea](../ideas/2026-11-27-cowork-install-compatibility.md), [approved written spec](../specs/2026-11-27-cowork-install-compatibility-design.md), [approved plan](../plans/2026-11-27-cowork-install-compatibility-plan.md), [historical host receipt #81](https://github.com/urruegg/frontier-envisioning/issues/81#issuecomment-7222569867), [closeout #86](https://github.com/urruegg/frontier-envisioning/issues/86); `@urruegg` accountable. [Current acceptance checkpoint](SPRINT-014-cowork-install-compatibility.md#human-acceptance-and-release-preparation-30-november-2026): final engineering gates at `9448c19` passed; the maintainer confirmed the exact `42aa176e...` ZIP, all manual release checks and sign-off. Documentation-only release preparation still needs current checks/person review, then human merge and owner publication. Earlier source-qualified checkpoints remain historical; 1.11.1 is unreleased. |
| [SPRINT-013](SPRINT-013-agent-factory-handover.md) | Add the optional Agent Factory handover skill; amend 1.11.0 health/distribution scope | [#72](https://github.com/urruegg/frontier-envisioning/issues/72), bounded #73-#79, [Factory spec](../specs/2026-11-25-agent-factory-handover-design.md), [prior approved plan](../plans/2026-11-25-agent-factory-offline-implementation-plan.md); `@urruegg` accountable. Prior Factory candidate verified. New [bug #81](https://github.com/urruegg/frontier-envisioning/issues/81) spec `c26991e` and [plan `b3174a1`](../plans/2026-11-26-plugin-health-and-finops-exclusion-plan.md) approved for end-to-end subagent execution; actual fix/health results pending. [Draft PR #80](https://github.com/urruegg/frontier-envisioning/pull/80) holds current handoff. Actual Factory Cowork validation remains unperformed; systems/D365 deferred. |
| [SPRINT-012](SPRINT-012-release-evidence-simplification.md) | Remove manual release-evidence retention without removing automated verification | [#67](https://github.com/urruegg/frontier-envisioning/issues/67), [idea](../ideas/2026-11-24-release-evidence-simplification.md), [approved spec](../specs/2026-11-24-release-evidence-simplification-design.md), [real plan](../plans/2026-11-25-release-evidence-simplification-plan.md); `@urruegg` accountable; spec `67dc9a5` and subsequent actual plan/execution `22f512f` approved. Bounded #68/#69/#70 implementation; protected adoption separate. |
| [SPRINT-011](SPRINT-011-process-grounding-and-optional-systems.md) | Correct current process grounding before optional systems foundation and Dynamics 365 | [#58](https://github.com/urruegg/frontier-envisioning/issues/58), [#59](https://github.com/urruegg/frontier-envisioning/issues/59), [idea](../ideas/2026-11-17-optional-systems-extensions.md), [correction spec](../specs/2026-11-17-process-governance-sap-grounding-design.md), [plan](../plans/2026-11-17-process-governance-sap-grounding-plan.md); `@urruegg` accountable, original plan/readiness at `35ad763` and separate [#66](https://github.com/urruegg/frontier-envisioning/issues/66) amendment approved; implementation/reviews, local L2 and exact-package proof complete; final head/gate/server evidence in [PR #65](https://github.com/urruegg/frontier-envisioning/pull/65); historical human #52/#8 dependency checkpoint retained, #8 now closed; protected routing migration unverified |
| [SPRINT-010](SPRINT-010-pr-gated-operating-model.md) | Make genuine human PR approval the routine engineering/release gate | [#48](https://github.com/urruegg/frontier-envisioning/issues/48), [idea](../ideas/2026-11-14-pr-gated-operating-model.md), [specification](../specs/2026-11-14-pr-gated-operating-model-design.md), [plan](../plans/2026-11-14-pr-gated-operating-model-plan.md), [ADR-0030](../adr/0030-pr-gated-engineering-automation.md); owner `@urruegg`; spec `8de16ca`, subagent plan/readiness `e8ea6bd`, #49 contracts and #50 bootstrap/full local gates verified; live adoption pending |
| [SPRINT-008](SPRINT-008-caldova-gallery-extension.md) | Extend the Caldova gallery with architecture and workshop captures | [#41](https://github.com/urruegg/frontier-envisioning/issues/41), [idea](../ideas/2026-11-13-caldova-gallery-extension.md), [design](../specs/2026-11-13-caldova-gallery-extension-design.md), [plan](../plans/2026-11-13-caldova-gallery-extension-plan.md); owner `@urruegg`; inline plan/readiness at `8be6aa8`; ten captures and full local gate verified; PR/CI and human sign-off separate |
| [SPRINT-007](SPRINT-007-agent-finops-baseline.md) | Versioned offline Agent FinOps baseline before build handover | [#35](https://github.com/urruegg/frontier-envisioning/issues/35), [decisions #36](https://github.com/urruegg/frontier-envisioning/issues/36); spec approved at `2e3c0e7`, plan/readiness at `efb3468`; owner `@urruegg`; local strict L1/L2, exact-ZIP execution and independent two-build identity verified; PR/CI, human sign-off and publication remain separate |
| [SPRINT-006](SPRINT-006-version-1.9.2.md) | Verified 1.9.2 build from the current merged product | [#33](https://github.com/urruegg/frontier-envisioning/issues/33); local verification complete, PR/CI and publication separate |
| [SPRINT-005](SPRINT-005-internal-user-documentation.md) | Internal user guide, Caldova HTML/gallery and starter prompt | [#31](https://github.com/urruegg/frontier-envisioning/issues/31); local implementation/gates verified; live PR/CI and human review separate |
| [SPRINT-004](SPRINT-004-handover-1.9-preview-finops.md) | Selective 1.9 process intake and optional acknowledged Preview FinOps | [#25](https://github.com/urruegg/frontier-envisioning/issues/25), children #28/#26/#27; D0–D5 local technical delivery complete, human-merged [PR #29](https://github.com/urruegg/frontier-envisioning/pull/29), 11 November; release/manual acceptance separate |
| [SPRINT-003](SPRINT-003-handover-1.7-intake.md) | Selective 1.7.1 feature intake, build and internal distribution | [#22](https://github.com/urruegg/frontier-envisioning/issues/22); local technical integration completed in human-merged [PR #24](https://github.com/urruegg/frontier-envisioning/pull/24), 11 November, main `907c3ca`; historical seven-skill evidence retained, current package has eight; release/manual acceptance separate |
| [SPRINT-002](SPRINT-002-anonymised-distribution.md) | Anonymised current references and validated distribution artifacts | [#20](https://github.com/urruegg/frontier-envisioning/issues/20); local strict gates, eleven-entry bundle and seven-skill offline install verification pass; internal candidate, review/clearance separate |
| [SPRINT-001](SPRINT-001-docs-governance-and-accessibility.md) | Documentation foundations, governance, accessibility and linked plural-layout cleanup | #15 human-merged with L1/L2 evidence and final sign-off; #17 human-merged ownership correction. #18 cleanup tracked; policies Proposed, protected routing migration unverified |

Sprint state records delivery, not design approval, permissions or an invented
schedule. Each ready item has a real issue and governing idea/spec/plan links.

SPRINT-007 began as an early draft row. Its full work-item record now links
the real implementation plan, written after explicit written-spec approval.
The later plan/readiness approval at `efb3468` is a separate actual decision.
The sprint now records actual source-qualified local engineering and handoff
proof, not inferred labels, human acceptance, publication or deployment.
