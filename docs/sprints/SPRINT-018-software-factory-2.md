# SPRINT-018 - Software Factory 2.0.0

| Field | Value |
|---|---|
| Version | 0.7 |
| Date | 2026-12-12 |
| Author | AI assistant; AI-assisted planning and actual decision/evidence recording |
| Status | C0-C3/N1-N3/A1-A2/P1-P3/B1-B2/R1-R2/D1-D2 and final local D3 validation complete; T1/T2 blocked on an actual renamed receiver; PR handover pending; no merge, release or deployment |
| Scope | Eight proposed bounded M work packages for product 2.0.0; no milestone or release-date commitment |
| References | [Catalogue](README.md), [Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), [Issue #121](https://github.com/urruegg/frontier-envisioning/issues/121), [Idea](../ideas/2026-12-11-software-factory-2.md), [Design](../specs/2026-12-11-software-factory-2-design.md), [Plan](../plans/2026-12-11-software-factory-2-plan.md), [Decision receipt](https://github.com/urruegg/frontier-envisioning/issues/119#issuecomment-7617648191), [PR #128](https://github.com/urruegg/frontier-envisioning/pull/128), [PRD](../prd.md), [Architecture/B.9](../solution-design.md), [Working agreement](../../AGENTS.md) |

## Outcome and authority

Make reviewed Requirements Packages the default offline hand-over unit, rename
the optional Preview skill/template to `frontier-software-factory`, and separate
Envisioning decisions from read-only reported engineering evidence. All examples
use Caldova Industrial AG. FinOps exclusion, offline UX/Workspace scope and
human-only controls remain unchanged.

The maintainer approved the presented anonymised design at 11:28:44 +01:00 on
11 December: "okay commit and push, afterwards please start with sub agent driven
implementation". The parent recorded the actual request in the
[decision receipt](https://github.com/urruegg/frontier-envisioning/issues/119#issuecomment-7617648191).
Design/intake/catalogues were committed and pushed as
`28a4e65515dd4d945e03984b2f73431b3f6d01a8` on
`docs/119-software-factory-2`; `ls-remote` verified the same remote head.

That request selected subagent-driven execution and cleared only anonymised
product/planning records for commit/push. It could not approve a plan that had
not yet been written. Later, the human merged planning
[PR #128](https://github.com/urruegg/frontier-envisioning/pull/128) from
`a7fa56e` and said “okay pr approved and you can proceed”, approving exact plan
0.3. The maintainer then human-merged
[PR #129](https://github.com/urruegg/frontier-envisioning/pull/129) for the exact
C0 fingerprint and confirmed the instruction to proceed. This closes G0/G1 for
the bounded work without applying a protected label. The issues are not described as having
`status:ready` or `approved:*` unless separately verified; those labels are not
changed here.

The approved exact-plan baseline is revision **0.3**, SHA256
`78df0159395e97da46210cbe7933c592d323b55f2f1d5459028241e8b01b292a`.
It supersedes draft 0.2 at `ca112e1` with a scope-faithful correction:
bootstrap is optional for plugin users, but its implementation and actual
receiver validation remain part of the requested full 2.0.0 delivery.
Template-independent work may proceed only after its own approval/readiness;
that lane alone cannot satisfy all P1-P11 or justify a full-release recommendation.
The 0.3 plan was subsequently human-authorised, and C0 revision 0.4 was
approved by the exact C0 fingerprint record. This does not constitute formal
GitHub review of implementation commits,
because PR authors cannot self-approve, and does not prove receiver
availability, release or deployment.

## Work items and testable acceptance

Each proposed slice is labelled M. The exact plan must split any slice whose
final code/review scope exceeds M before implementation; an epic is not itself a
delegable implementation unit. `@urruegg` is accountable for repository decisions,
not an invented business/transfer approver.

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| [SF2-C #121](https://github.com/urruegg/frontier-envisioning/issues/121) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | Approved C0 fingerprint and bounded C1–C3 order | Implemented locally with TDD/reviews: 2.0 version, `frontier-software-factory` registration and strict RP contract/projection. Not merged or released. | [Merged PR #128](https://github.com/urruegg/frontier-envisioning/pull/128), [merged C0 PR #129](https://github.com/urruegg/frontier-envisioning/pull/129), focused/package/precommit evidence |
| [SF2-N #124](https://github.com/urruegg/frontier-envisioning/issues/124) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C | Implemented locally: one profile, identity consumer, scoped terminology check and profile-backed Blueprint method phases; spec/quality review completed. Not merged. | N1–N3 commits and focused/profile/privacy/package evidence |
| [SF2-A #120](https://github.com/urruegg/frontier-envisioning/issues/120) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C, SF2-N | A1/A2 implemented locally and reviewed: global qualified WBS accountability, split links, readiness and immutable sign-off. Not merged; plugin still proposes files, never issues. | A1/A2 commits, cross-slice focused tests and package evidence |
| [SF2-P #125](https://github.com/urruegg/frontier-envisioning/issues/125) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C, SF2-N, SF2-A | P1–P3 implemented locally and reviewed: offline RP export, exact published-tree/privacy/financial safety and explicit legacy migration without inherited authority. Bootstrap remains SF2-T. Not merged. | Export/migration focused suites, race/privacy/FinOps evidence and package passes |
| [SF2-B #122](https://github.com/urruegg/frontier-envisioning/issues/122) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C, SF2-A | B1/B2 implemented locally and reviewed: qualified baseline JSON/Markdown and independent Blueprint state projection; notes/export cannot establish engineering state. Not merged. | B1/B2 commits, 68+ B2 focused/shared PRD tests, package and type-safe cache evidence |
| [SF2-R #123](https://github.com/urruegg/frontier-envisioning/issues/123) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-N, SF2-A, SF2-P, SF2-B | R1/R2 implemented locally and reviewed: read-only evidence board, exact environment/source/revision projection, Caldova demo, DOM and browser cases. Not merged. | Renderer commits from `8de7910` through `4937019`, focused DOM/browser evidence and generated-template updates |
| [SF2-T #127](https://github.com/urruegg/frontier-envisioning/issues/127) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | Actual renamed compatible receiving template and pin | **Blocked.** T1 needs a human-renamed receiver and reviewed compatible pin; T2 needs that actual receiver's execution, not the retained 1.x fixture or a mock. Bootstrap therefore remains an explicit pre-I/O refusal. | No stale/main/old-template fallback; full 2.0.0 delivery cannot be recommended |
| [SF2-D #126](https://github.com/urruegg/frontier-envisioning/issues/126) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | Reviewed product slices; T tracked as a separate blocker | D1/D2 implemented locally and reviewed: current guidance, ADR, package isolation and finite measured 2.0 demo/raster profile. Final D3 local L1/L2 validation passed; draft PR handover remains. | D2 commits through `0928af8`; final local L1/L2 evidence below; receiver execution remains SF2-T |

## Execution and stop conditions

- The parent fixes shared contract/API boundaries before independent work.
  Each builder/renderer gets one bounded issue, exact files, RED/GREEN commands
  and a stop condition; no overlapping writes to registry/canon/builders or
  renderer source files.
- `frontier-builder` owns code/checkers, `frontier-renderer` HTML and
  `docs-agent` eligible prose. Reviewer output is advisory and never human
  sign-off or permission.
- Keep design/plan/readiness decisions and actual label fields separate.
  Plan 0.3 and C0 fingerprint approval are evidenced above. No `status:ready` or `approved:*`
  label is applied or inferred by this documentation change.
- Do not change hooks, review settings, repository visibility, licences,
  release manifests or immutable evidence. Protected session-start instructions
  still name legacy routing; human #8 history is not proof of every harness.
- No tag, release, merge, deployment, protected approval label or new
  application is authorised. C0/G1 closure does not weaken the blocked
  bootstrap/receiver checks or later D3 evidence gates.

## Validation checkpoints

Before design commit `28a4e65`, isolated Python 3.11 ran
`python tools/dev.py docs scan --strict`: documentation **0 errors**, neutrality
**0 findings** across 811 files. `git diff --check` passed.

Earlier default Python attempts failed at test collection because an unrelated
system `tools` package shadowed this repository. A diagnostic isolated run was
stopped after failures, without final totals. Those attempts were not waived.
The parent has now restored the repository's pinned development requirements in
a session-only Python 3.11 environment and ran `npm ci`; no global packages,
dependency manifests or product code were changed.

The first restored-tooling `python tools/dev.py check` completed:

| Step | Actual result |
|---|---|
| Template, repository rules, Ruff, documentation, neutrality | Passed; ESLint had six existing warnings and zero errors. |
| Python unit/pipeline tests | 1,318 passed, 4,740 subtests passed, 23 qualified skips; 2,273.85 seconds. |
| Plugin self-test, package, full Caldova demo and documentation-demo drift | Passed; packaged source remains 1.13.0 with SHA256 `eed1aa6c4d43b1d92975bd619f37b860d05b69dfd5d227d6d480156acc887687`. |
| Published-release comparison | Not performed: no retained offline evidence; not release-reproduction acceptance. |
| DOM | Failed: 220 passed and seven ontology parity failures, ending `GATE FAILED: DOM tests failed`. |

The parity diff showed UTF-8 bytes read through Python 3.11's Windows legacy
stdin encoding. With only process-local `PYTHONUTF8=1` added, `stdin` reports
`utf-8` and `python tools/dev.py dom` passed **227/227**, zero failures/skips,
ending **ALL GATES PASSED**. No production or test source was changed.

This focused success does not retroactively turn the failed full run into a
pass. The parent must rerun the full command with the corrected environment
and record its exact summary in the next implementation PR. PR #128 is human-
merged planning evidence, not current execution evidence.
The plan's pending-baseline wording records its drafting checkpoint; this sprint
and the PR own subsequent execution evidence.

The approved Task0/C0 fingerprint was merged in PR #129 and authorises the
bounded implementation lane. It is not implementation review, host acceptance
or permission to release. Sprint and catalogue content are not substitutes
for the frozen contract.

The 23 Python skips were eight native Windows symlink-privilege cases, seven
Linux-only cases, five unrequested retained receiver integrations, two superseded
owner-dispatch cases and one unavailable retained-release-evidence case.
Current documentation checks and a clean environment do not replace C0
fingerprint approval, later gate evidence, protected labels or receiving-
template/Cowork acceptance.

## Current evidence chronology

SPRINT-018 revision 0.7 is the current status record. Earlier draft-time
blocked-C0 paragraphs are historical snapshots, superseded for readiness by
the human-merged planning and C0 fingerprint PRs #128/#129.

C0-C3, N1-N3, A1-A2, P1-P3, B1-B2 and R1-R2 are complete in the local branch
with focused TDD, specification and quality review evidence. D2 completed the
installed-package/raster integration at the 2.0.0 candidate profile. D1 is the
current documentation and generated-install update. T1/T2 remain blocked:
there is no actual renamed receiving template, compatible pin and executed
receiver evidence. D3 final local integrated validation is complete; a draft PR
handoff and human merge remain. This does not close T1/T2.

The 12 December local D1 validation is limited to strict documentation,
package generation and `git diff --check`, as requested for this documentation
slice. Parent validation returned:

- `python tools/dev.py docs --strict`: **0 errors**, `ALL GATES PASSED`.
- `python tools/dev.py package`: **ALL GATES PASSED** for `2.0.0`; SHA256
  `cee5aa3f9b51198cd04d6a536d040afa98f8ce242c518b9f22b7be2b0cbac6b8`.
- `git diff --check`: **clean** before the D1 commit.

No full gate, receiver, host, release, deployment or protected-label claim is
made here.

Final local D3 validation on `feat/121-software-factory-contracts` passed:

- `python tools/dev.py check`: all local L1 gates completed; 1,537 Python
  tests passed with 23 qualified skips and 5,045 subtests passed; plugin
  self-test, package, Caldova demo, documentation-demo verification, DOM and
  neutrality passed. Published-release comparison was correctly not performed
  because no retained offline 2.0.0 release evidence exists.
- `python tools/dev.py site e2e`: the showcase build and all 105 Chromium
  Playwright tests passed; the command ended `ALL GATES PASSED`.
- The current 2.0.0 package SHA256 is
  `2d21da6a245a74daa2593f0a7faa627f4858e7211f8306f2ad2958097ffcc4eb`.

This is final local implementation evidence only. It is not a human merge,
formal GitHub review of implementation commits, receiver execution, release,
host, tenant or deployment approval.
