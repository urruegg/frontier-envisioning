# SPRINT-017 — Control plane and offline workspace

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-05 |
| Author | AI assistant; documentation-only planning |
| Status | Written plan and readiness approved; implementation in progress, no release approval inferred |
| Scope | Two bounded M work packages plus parent-owned integration; target 1.13.0, no milestone or date commitment |
| References | [Catalogue](README.md), [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [UX spec](../specs/2026-12-05-control-plane-ux-design.md), [Workspace spec](../specs/2026-12-05-frontier-workspace-design.md), [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md), [Design receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301), [PRD](../prd.md), [Architecture/B.9](../solution-design.md), [Predecessor PR109](https://github.com/urruegg/frontier-envisioning/pull/109) |

## Goal and draft work items

`@urruegg` is accountable for every path. These draft rows were created during
intake, before implementation planning; none means Ready or delegated work.
They preserve the initial intake checkpoint. Current approval and execution
are recorded below; protected label fields remain separate.

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| CP13: [#111](https://github.com/urruegg/frontier-envisioning/issues/111), [parent #110](https://github.com/urruegg/frontier-envisioning/issues/110) | [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md) | [UX](../specs/2026-12-05-control-plane-ux-design.md) | [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md) | `@urruegg`; later frontier-renderer where supported | M; Task 0 approval/readiness and first bump; CP13-01–08: measured desktop planes, one real role selector, EN/DE chrome, lifecycle/stale protection, distinct phone/tablet reflow and unchanged widgets, focused DOM/browser proof | Draft; no implementation | [Design receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301); exact plan approval pending |
| WS13: [#112](https://github.com/urruegg/frontier-envisioning/issues/112), [parent #110](https://github.com/urruegg/frontier-envisioning/issues/110) | [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md) | [Workspace](../specs/2026-12-05-frontier-workspace-design.md) | [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md) | `@urruegg`; later frontier-builder where supported | M; Task 0 approval/readiness and first bump; WS13-01–08: typed deterministic plan/check, source/input preservation, explicit unknown/conflicts, fresh publication, exact ten-skill Preview inventory and actual extracted self-tests | Draft; no implementation | [Design receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301); exact plan approval pending |
| Integration: [#110](https://github.com/urruegg/frontier-envisioning/issues/110) | [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md) | [UX](../specs/2026-12-05-control-plane-ux-design.md), [Workspace](../specs/2026-12-05-frontier-workspace-design.md) | [Plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md) | `@urruegg`; parent, eligible prose to docs-agent only where available | CP13-08/WS13-07–08; finite 1.13.0 policies, 19-page wiki, ten licensed pairs, measured 205/223 parity, final L1 then L2, repeat/extraction/CI proof; human PR109 merge before main/release | Draft; approval/readiness pending | [PR109](https://github.com/urruegg/frontier-envisioning/pull/109); no final feature gate or publication |

## Readiness checkpoint

The following is the initial planning checkpoint, before the later approval.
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

## Human approval and implementation checkpoint

At **2026-12-05 14:14:36 +01:00**, the maintainer stated in the conversation:
**“pr is approved and you can proceed”**. The
[actual approval receipt](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7438638393)
binds this decision to reviewed PR #113, head
`aeb40980fc2343d9b9ffa39df6672aadc34309d7`, the two written specifications and
exact plan revision 0.3, SHA256
`f1a0f36b1e3ca0b54a6dd0a1ed3ef8a4a324d4ce3b0f4a3050546ceb945d2a39`.
The approved work is ready to begin with the already selected subagent method.
This is maintainer sign-off/readiness, not formal self-approval or proof that
protected labels changed.

Read-only verification confirms human merges of #109 to main at
`2026-12-05T13:13:38Z` and #113 to its stacked base at
`2026-12-05T13:14:13Z`. Main `9d365b5` has the exact source tree of the
verified `b397e96` predecessor. The existing isolated feature branch descends
from that base; the original dirty checkout remains untouched.

Implementation starts with the bounded Workspace/finite-version working unit,
then adaptive renderer, licensed reference/raster integration, current guidance
and final native L1 followed by L2, extracted/repeated package and CI evidence.
Only independently neutral material and Caldova examples are in scope. Main
pushes, PR merges/approvals, release/tag/deployment, protected labels/settings
and guardrail edits remain human-only. The approved plan bytes remain unchanged.

## Workspace and finite-version working-unit checkpoint

Tasks 1–8 are implemented and independently reviewed before the renderer unit.
The first sanctioned `python tools/dev.py bump 1.13.0` followed genuine finite
profile RED: four tests and five assertion failures. Current source registers
ten skills, eight GA and optional Preview Factory/Workspace; FinOps remains
the eleventh source folder and is excluded from installation.

The new offline Workspace has nine files/eight extras. It preserves original
source bytes, spellings, classifications, order and unknown nested provenance.
Six internal review files and the whole private record use separate fresh
destinations. Unknown listing state is not absence or authority. No remote
workspace, application, sharing, permission or business action is performed.

| Actual command/check | Result |
|---|---|
| `python -B -m unittest tests.unit.test_workspace -v` | Passed; 34 tests, one qualified Windows directory-symlink skip (`errno=22`). Injected reparse and actual hard-link checks pass. |
| `python -B -m unittest tests.unit.test_factory_package -v` | Passed; 12 tests, including the retained installed-only FinOps boundary and privacy guards. |
| `python -B -m unittest tests.unit.test_workspace tests.unit.test_candidate_1130 tests.unit.test_candidate_1122 tests.unit.test_skill_maturity tests.unit.test_cowork_install tests.unit.test_user_experience -v` | Passed; 96 tests, one qualified skip. These counts are not added into a fictional full-suite total. |
| Scoped Ruff, Python 3.11 syntax and `git diff --check` | Passed. |
| `python tools/dev.py package` and actual extracted `-E -s -S -B` checks | Passed; generated install manifest matches source. Seven Workspace checks plus huge-version structured-refusal check passed. This is not Cowork installation acceptance. |
| Independent spec review, then quality review | Both cleared after fixes and independent probes. Advisory AI review, not human approval or whole-change merge readiness. |

Review found defects in two supplied plan algorithms: nested proposal hash
provenance was overwritten and expected area aliases missed implied ancestors.
Focused RED/GREEN corrected implementation to the approved textual contracts;
the approved plan bytes and historical fixtures remain unchanged. The installed
FinOps boundary link is retained through the copied sibling method, not an
absent package-root README.

Quality review also corrected generated-output verification wrongly using the
input-only 1 MiB limit, and unbounded integer conversion of version components.
A valid 6,505-item compact input now publishes an index larger than 1 MiB
twice with exact intended bytes, raw input hashes and report-last ordering.
The input 1 MiB/10,000-item limits remain unchanged. Huge major/minor/patch
components produce structured refusal without tracebacks, copies or writes.

An intermediate whole L1 unit runner was interrupted at 92%; it is **not a
passing whole gate**. The parent actually reproduced its nine failure candidates:
five stale current package-count assertions (now corrected), one current
documentation count and three current brandkit-version cases (reserved later
integration tasks). No unclassified failure is waived. Full native L1/L2,
current guidance, captures, measured raster/reference and final package/CI
evidence remain outstanding.

## Renderer working-unit checkpoint

Tasks 9–12 are implemented and independently cleared by spec review followed
by quality review. Desktop, iPhone and iPad use five logical control planes;
the desktop header/footer span the app, with one role selector, EN/DE chrome,
named compact navigation, source-led main and contextual actions/assistant.
The phone/tablet compositions adapt rather than forcing five mobile columns.
Copilot/Teams remain compact offline MCP App/widget simulations.

| Actual command/check | Result |
|---|---|
| Fresh explicit SVG-only UX fixture plus `node --test tests/dom/user-experience.test.mjs` | Passed; complete module, 22 tests. Initial new-shell RED was 12 passed/seven missing-control failures; later regressions preceded each correction. |
| Fresh site plus `node node_modules/@playwright/test/cli.js test tests/e2e/user-experience.spec.mjs` | Passed; complete module, 28 browser tests, no retries in the final run. |
| Scoped ESLint and `git diff --check` | Passed; zero errors, the same six verified pre-existing renderer warnings. |
| Trusted `python tools/dev.py template` | Generated the 456,446-byte template; no hand edit. |
| Independent spec and quality probes | Both cleared. Actual breakpoint, pointer, focus, reading-position and modal probes passed; advisory AI review only. |

Measurements cover full-width desktop planes, both mobile orientations and
320px reflow, actual doubled app/drawer fonts, at least 44px tested controls,
20 zero-violation axe scans and retained storage/network/widget/role/confirmation
guards. The content-box breakpoint is identical in JavaScript and CSS:
904/905px viewports open one sheet; 906/907px open one inline panel, with
fractional widths and device transitions also tested.

Review corrected the supplied example's border-box/content-box mismatch.
Quality corrections keep hover hints open across their real gap without a timer,
and update only the assistant subtree so the original main pane retains
`scrollTop` 400 after all three prompts. Completed simulations survive
presentation changes; detached/stale/closed/double confirmation remains blocked.
The approved plan and historical source fixtures remain unchanged.

The latest focused run produced 43 actual unretouched captures, including all
five presentations and compact/action/role/boundary/pointer/prompt states.
Earlier captures are historical. This SVG-only focused evidence is not
full-PNG reproduction or final package/whole L1/L2 acceptance. Physical-device
safe areas, actual browser zoom, screen readers, older browser support and
native certification remain qualified manual gaps.
