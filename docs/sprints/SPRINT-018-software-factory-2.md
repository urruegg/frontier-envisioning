# SPRINT-018 - Software Factory 2.0.0

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-11 |
| Author | AI assistant; AI-assisted planning and actual decision/evidence recording |
| Status | Design published; exact implementation plan and readiness pending; no product implementation |
| Scope | Eight proposed bounded M work packages for product 2.0.0; no milestone or release-date commitment |
| References | [Catalogue](README.md), [Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), [Idea](../ideas/2026-12-11-software-factory-2.md), [Design](../specs/2026-12-11-software-factory-2-design.md), [Plan](../plans/2026-12-11-software-factory-2-plan.md), [Decision receipt](https://github.com/urruegg/frontier-envisioning/issues/119#issuecomment-7617648191), [PRD](../prd.md), [Architecture/B.9](../solution-design.md), [Working agreement](../../AGENTS.md) |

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

That request selects subagent-driven execution and clears only anonymised
product/planning records for commit/push. It cannot approve a plan that had not
yet been written or prove a readiness/approval label changed. The new exact plan
needs actual review/approval before delegated product implementation. These
draft issues are not Ready, and no protected labels have been set.

## Work items and testable acceptance

Each proposed slice is labelled M. The exact plan must split any slice whose
final code/review scope exceeds M before implementation; an epic is not itself a
delegable implementation unit. `@urruegg` is accountable for repository decisions,
not an invented business/transfer approver.

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| [SF2-C #121](https://github.com/urruegg/frontier-envisioning/issues/121) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | Exact-plan approval/readiness; wire-contract review before consumers | Draft. Pin versioned wire contracts, preserve source identities, perform first approved plugin bump and canonical registration/routing rename with RED/GREEN tests. | [Design receipt](https://github.com/urruegg/frontier-envisioning/issues/119#issuecomment-7617648191); no implementation |
| [SF2-N #124](https://github.com/urruegg/frontier-envisioning/issues/124) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C | Draft. One profile owns identity/SDLC/environment naming; test conflicts and narrow quote/history exemptions; customer violations block. | No implementation or approval label |
| [SF2-A #120](https://github.com/urruegg/frontier-envisioning/issues/120) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C, SF2-N | Draft. Exactly one PRIMARY WP per in-scope AC; contributors allowed; reject cycles/dangling links; readiness retains unknowns and blocks signed-off hand-over only where applicable. | No implementation; plugin proposes files, not issues |
| [SF2-P #125](https://github.com/urruegg/frontier-envisioning/issues/125) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C, SF2-N, SF2-A | Draft. Template-independent RP JSON/Markdown/inventory, external final digest, deterministic safe output and explicit non-destructive legacy migration without inherited authority. | No implementation; bootstrap is separate |
| [SF2-B #122](https://github.com/urruegg/frontier-envisioning/issues/122) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C, SF2-A | Draft. Exact-revision/source/as-of/environment baseline projection; absent differs from invalid; notes/export do not establish delivery or engineering status. | No implementation or live-sync claim |
| [SF2-R #123](https://github.com/urruegg/frontier-envisioning/issues/123) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-N, SF2-A, SF2-P, SF2-B interfaces | Draft. Source-edited/regenerated offline board; thirteen phases not agents, read-only reported columns, qualified gaps; Caldova DOM/browser regressions and accessibility/CSP preserved. | No renderer changes |
| [SF2-T #127](https://github.com/urruegg/frontier-envisioning/issues/127) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | SF2-C, SF2-P; human renamed compatible receiving template/pin | Blocked. Explicit bootstrap embeds the same packages; no stale/main/old-template fallback; require real receiving-validator evidence, not mocks. | Repository rename/settings/releases are human-only; not a prerequisite for the template-independent producer |
| [SF2-D #126](https://github.com/urruegg/frontier-envisioning/issues/126) | [Idea](../ideas/2026-12-11-software-factory-2.md) | [Design](../specs/2026-12-11-software-factory-2-design.md) | [Plan](../plans/2026-12-11-software-factory-2-plan.md) | `@urruegg` | All reviewed product slices; qualify optional bootstrap separately | Draft. Paired authority/current-guide updates, installed ZIP isolation, generated outputs, measured raster evidence and exact-source L1/L2/round-trip results. | No product completion, host acceptance, merge or release inferred |

## Execution and stop conditions

- The parent fixes shared contract/API boundaries before independent work.
  Each builder/renderer gets one bounded issue, exact files, RED/GREEN commands
  and a stop condition; no overlapping writes to registry/canon/builders or
  renderer source files.
- `frontier-builder` owns code/checkers, `frontier-renderer` HTML and
  `docs-agent` eligible prose. Reviewer output is advisory and never human
  sign-off or permission.
- Keep design/plan/readiness decisions and actual label fields separate.
  No `status:ready` or `approved:*` label has been applied by the parent.
- Do not change hooks, review settings, repository visibility, licences,
  release manifests or immutable evidence. Protected session-start instructions
  still name legacy routing; human #8 history is not proof of every harness.
- No tag, release, merge, approval, deployment or new application is authorised.
  Bootstrap/receiver gaps remain explicit rather than weakening checks.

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

The fresh required `python tools/dev.py check` is running against the design
baseline. Template drift, repository rules, Ruff, ESLint (six warnings, zero
errors), documentation and neutrality have passed; full-suite completion has
not yet been established. A final checkpoint must record the actual result.
Neither documentation validation nor a clean environment grants implementation
readiness. Actual receiving-template and Cowork acceptance remain separate.
