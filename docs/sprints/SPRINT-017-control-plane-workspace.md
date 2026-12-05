# SPRINT-017 — Control plane and offline workspace

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-05 |
| Author | AI assistant; documentation-only planning |
| Status | Draft; approved design, exact plan approval and readiness pending |
| Scope | Two bounded M work packages plus parent-owned integration; target 1.13.0, no milestone or date commitment |
| References | [Catalogue](README.md), [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md), [Design receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301), [PRD](../prd.md), [Architecture/B.9](../solution-design.md), [Predecessor PR109](https://github.com/urruegg/frontier-envisioning/pull/109) |

## Goal and draft work items

`@urruegg` is accountable for every path. These draft rows were created during
intake, before implementation planning; none means Ready or delegated work.

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| CP13: [#111](https://github.com/urruegg/frontier-envisioning/issues/111), [parent #110](https://github.com/urruegg/frontier-envisioning/issues/110) | [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md) | [UX](../specs/2026-12-05-control-plane-ux-design.md) | [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md) | `@urruegg`; later frontier-renderer where supported | M; Task 0 approval/readiness and first bump; CP13-01–08: measured desktop planes, one real role selector, EN/DE chrome, lifecycle/stale protection, distinct phone/tablet reflow and unchanged widgets, focused DOM/browser proof | Draft; no implementation | [Design receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301); exact plan approval pending |
| WS13: [#112](https://github.com/urruegg/frontier-envisioning/issues/112), [parent #110](https://github.com/urruegg/frontier-envisioning/issues/110) | [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md) | [Workspace](../specs/2026-12-05-frontier-workspace-design.md) | [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md) | `@urruegg`; later frontier-builder where supported | M; Task 0 approval/readiness and first bump; WS13-01–08: typed deterministic plan/check, source/input preservation, explicit unknown/conflicts, fresh publication, exact ten-skill Preview inventory and actual extracted self-tests | Draft; no implementation | [Design receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301); exact plan approval pending |
| Integration: [#110](https://github.com/urruegg/frontier-envisioning/issues/110) | [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md) | [UX](../specs/2026-12-05-control-plane-ux-design.md), [Workspace](../specs/2026-12-05-frontier-workspace-design.md) | [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md) | `@urruegg`; parent, eligible prose to docs-agent only where available | CP13-08/WS13-07–08; finite 1.13.0 policies, 19-page wiki, ten licensed pairs, measured 205/223 parity, final L1 then L2, repeat/extraction/CI proof; human PR109 merge before main/release | Draft; approval/readiness pending | [PR109](https://github.com/urruegg/frontier-envisioning/pull/109); no final feature gate or publication |

## Readiness checkpoint

Real issues and approval receipt were read on 5 December. Design and subagent
intent are approved; exact written-plan approval is not. Linked records, owner,
scope, neutral samples, affected files, version impact and testable acceptance
are provided. Parent must obtain approval against this exact plan/digest and
verify human readiness; no Ready/approved labels have been set or inferred.
#8 is CLOSED. Closure does not prove protected routing migration; reconciliation
is separate human work, not a reopened issue or delegation prerequisite.
No control edits. No material new business decision is required.

## Verification checkpoint

Supplied predecessor evidence only: native `9d36` L1 ended ALL GATES PASSED,
1,271 tests/4,606 subtests, 22 qualified skips, 219 DOM; sequential L2 79.
Final `b397e96` CI 47509293189 passed L1/L2/IaC with 1,281 tests/4,613
subtests, 12 skips, 219 DOM, 79 browsers and CodeQL success. These are not
1.13.0 proof and need not be rerun as an old baseline.

This author writes nine planning Markdown files only; no executor/agents.
Strict docs, tests, gates, commit and publication are **NOT RUN**. Parent must
validate the allowlist, strict docs and final plan before human approval.

Parent review reported the previous strict-docs run **FAILED** because this
table's two headings did not match the exact eight-column contract. The header
is now corrected; this author has not rerun validation. Workspace now separates
project-relative source/outcome/internal twins from the private engine reference.

### Parent planning validation

On 5 December 2026 the parent reviewed both specifications, the complete plan
and the four catalogue deltas. Only nine planning Markdown files changed;
plugin/renderer/version/generated/protected sources remain unchanged.

| Command or check | Actual result |
|---|---|
| `python tools/dev.py docs --strict` | Passed; zero metadata/link/catalogue/traceability errors. This does not verify live approval. |
| `python -m unittest tests.unit.test_docs_contract -q` | Passed; 30 existing preservation/document-contract tests. |
| Planned code syntax only | Passed; 17 Python blocks parsed with `ast.parse`, seven JavaScript blocks with `node --check --input-type=module`; no planned code executed. |
| `python tools/dev.py scan` | Passed; 790 source files and 16,113 built files, zero findings. |
| `git diff --check` | Passed for tracked catalogue changes; the final staged nine-file check is required before commit. |

The first documentation check failed on the sprint headers and was corrected.
An attempted nonexistent `tests.unit.test_docs_policy` selector failed import;
the corrected existing contract selector above passes. These are planning
checks, not new-feature RED/GREEN, full 1.13.0 L1/L2 or Cowork acceptance.
Written plan/spec review and human readiness are still required before production.
