# SPRINT-016 — Solution wiki and skill identity reference

| Field | Value |
|---|---|
| Version | 0.5 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation-only planning |
| Status | Implementation verified at 9d36b1c in native L1/L2 and CI; human review, merge and publication remain separate |
| Scope | Public customer-neutral repository wiki and separate nine-skill current-source identity reference; confirmed target 1.12.2 |
| References | [Catalogue](README.md), [Issue #108](https://github.com/urruegg/frontier-envisioning/issues/108), [Idea](../ideas/2026-12-05-wiki-skill-brandkit.md), [Specification](../specs/2026-12-05-wiki-skill-brandkit-design.md), [Plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md), [Draft PR #109](https://github.com/urruegg/frontier-envisioning/pull/109), [Design approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629), [PRD](../prd.md), [Architecture and verification](../solution-design.md) |

## Goal and owner

Explain the solution through a useful repository wiki and a distinct,
licence-evidenced illustration for each registered skill. `@urruegg` is the
accountable owner; agent authorship is not approval.

## Draft work items (initial implementation snapshot)

These initial row states are retained as history. Current completion and
acceptance evidence is in the
[implementation closeout](#implementation-and-verification-closeout).

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| W108-A: [#108](https://github.com/urruegg/frontier-envisioning/issues/108) | [Idea](../ideas/2026-12-05-wiki-skill-brandkit.md) | [Spec](../specs/2026-12-05-wiki-skill-brandkit-design.md) | [Plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md) | `@urruegg`; docs-agent and parent integration | Approved `714a20c`; AC-W108-01–03: nine dedicated skill pages plus seven guides and catalogues; actionable source-linked commands/examples/limits; strict docs/wiki checks wait for actual brandkit links | Wiki contract started; prose and final linked checks pending | [Draft #109](https://github.com/urruegg/frontier-envisioning/pull/109); [actual plan approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7434701485); no final feature evidence |
| W108-B: [#108](https://github.com/urruegg/frontier-envisioning/issues/108) | [Idea](../ideas/2026-12-05-wiki-skill-brandkit.md) | [Spec](../specs/2026-12-05-wiki-skill-brandkit-design.md) | [Plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md) | `@urruegg`; frontier-builder and parent integration | Approved `714a20c`; measured parity still required; AC-W108-04–08: nine safe distinct SVG/PNG pairs/licence/hash proof; exact 1.12.2 boundaries; unchanged inputs/old assets; final L1/L2/package/extraction/docs proof | Candidate boundary started; brandkit, raster and final verification pending | [Draft #109](https://github.com/urruegg/frontier-envisioning/pull/109); [actual plan approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7434701485); no final feature evidence |

## Actual decisions and evidence

- At **2026-12-05T07:52:42+01:00**, the human stated:
  **“I approve the design and you can proceed to implement it sub agent driven”.**
  The [actual #108 comment](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629)
  binds this to the written proposal at
  `4d9ae3e2b5e001056e7fea1b55d9351b1b19420d`. Repository-first wiki and
  current-source nine-skill reference, target **1.12.2**, are approved design
  and genuine execution intent. Subagent-driven execution is selected.
- The formal spec faithfully records that proposal. At
  **2026-12-05T09:09:53+01:00**, the human supplied the
  **explicit written-plan approval** for the presented specification/plan at
  `714a20c46b23c799cf2ff321a1678a5ad1546f99`, plan SHA256
  `effc9ea34471fb32be621062a498db431953fb92ae329600fa5f60c4193a2b74`.
  The [actual execution receipt](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7434701485)
  resolves the earlier blocker. Subagent implementation has started; this
  does not prove any protected label, formal review or final gate.
- Real #108 and Draft #109 were read during planning. #108's body and #109's
  original intake description retain their earlier pending-design snapshot;
  the later dated approval comment supersedes that state, not its history.
  PR #109 is evidence, not approval. No protected approval/Ready labels were
  observed on the fetched issue; none were changed or inferred.
- Product base `a1479f5792877ed06ebbe69d50797b026b69caa2` is human-merged UX
  GA source 1.12.1: nine registered/eight GA, optional Factory Preview,
  FinOps source-only. Published 1.12.0 keeps original UX Preview and assets.

## Readiness and dependencies

Problem, owner, linked records, neutral Caldova samples, affected paths and
testable acceptance are documented. Remaining execution prerequisites:

1. Exact written-plan approval is now recorded against the reviewed source,
   together with the prior human design and execution direction. This
   prerequisite is resolved; decision evidence does not establish label
   application.
2. Parent-owned native `wikikit-intake-baseline` has completed **exit 0**.
   Actual `python tools/dev.py check` ended **ALL GATES PASSED**:
   1,257 passed / 4,513 subtests, 22 skips and 219 DOM tests.
   Automatic CI
   [47490666421](https://github.com/urruegg/frontier-envisioning/actions/runs/47490666421)
   is now **SUCCESS**, verified by the parent: 1,267 tests / 4,520 subtests,
   12 skips, 219 DOM and 78 browser tests on the proposal head.
   No command remains running and no baseline wait/restart is needed before
   a later approved bump. Preserve parent logs. These results cover only the
   unchanged product/proposal baseline, not new wiki/brandkit acceptance,
   revised-tree QA or exact plan approval.
3. Measure all **205 Identity inputs / 223 historical assets** before adding
   the explicitly named 1.12.2 raster profile. A mismatch blocks that profile,
   not permission to repair old hashes or substitute an old repack.
4. The parent's live `gh` check verifies
   [#8](https://github.com/urruegg/frontier-envisioning/issues/8) **CLOSED at
   2026-11-28T09:46:48Z**. Protected guidance still names legacy session-start
   routing; closure does not prove migration. Any outstanding verification/
   reconciliation of protected routing is human-only, not an open #8 claim.
   No hook changes are included. Other controls and old release records stay intact.

The parent computed the prospective 1.12.2 JSON fixture digest
`baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea`
from the verified old 1.12.1 profile
`22fb96f0120a64314075b75ebc94cef871422a6ad0c0988f6d6360814ddbb9bb`.
This is record arithmetic, **not actual 205-input/223-asset parity evidence**.
The revised plan requires runtime measurement before fixture generation or
literal-pin/manual policy edits. No source-rewriting helper or duplicate
generic extraction test is planned; existing parity checks remain required.

No new brand palette/logo or host/runtime decision is required for generic
licensed reference glyphs. If actual licence/source proof fails, stop that
slice and ask the owner; do not invent provenance or substitute a fallback.

## Validation checkpoint

This worker authored planning Markdown only. No wiki, image, producer/checker,
plugin/version, package, release record, protected file or parent log changed.
No agent was launched. This tool surface exposes file reads/patches, not a
command executor: **`python tools/dev.py docs --strict` and commit are not
performed here**. Full gates/build/package actions are intentionally deferred.
The parent must run isolated Python 3.11/no-bytecode strict docs and diff checks
on the planning allowlist before committing; later implementation needs fresh
final-head verification, not the old intake results.

The 08:27 parent self-review corrections changed only these eight planning
Markdown files. No commands, commits or approval actions were performed.
Spec/file map/tasks now agree: shared typed metadata guards and one native
icon extraction; measured fixture-only stdin recipes/manual pins; existing
package/extraction tests; image RED before generator and unchanged GREEN;
skill-specific limits without blanket FinOps wording. Glyph/business scope
and the actual proposal approval remain unchanged; exact plan approval is
still pending.

The 08:41 parent checkpoint supersedes the earlier running-baseline state:
the native run is complete with the actual results above. This factual
update creates no implementation approval or acceptance and ran no commands
in this planning worker.

## Implementation and verification closeout

The earlier planning checkpoints above remain dated history. The approved
implementation is frozen at
`9d36b1cfc4aa1f0ce5965f1685d419dd04a0c523` in
[draft PR #109](https://github.com/urruegg/frontier-envisioning/pull/109).
This closeout changes documentation only, not the tested source or package.

| Acceptance | Actual result at the implementation cut |
|---|---|
| AC-W108-01 | Eighteen wiki pages: nine dedicated skill pages, seven guides and two catalogues; both reader entry points linked; topology and links passed. |
| AC-W108-02 | Every page reviewed for routing, inputs, commands, outputs, Caldova examples, failures and limits; seven schemas and eighteen actual CLI/subcommand interfaces checked. |
| AC-W108-03 | Customer-neutral technical prose; strict docs and neutrality passed; original product identifiers/hash fixtures and classifications preserved. |
| AC-W108-04 | Nine distinct 192px SVG/PNG pairs, complete Fluent MIT notice and actual source/asset manifest; browser-decoded dimensions/pixels, nine unique PNG hashes and all SVG/PNG silhouette IoUs greater than 0.9; no external requests. |
| AC-W108-05 | Complete Identity source/default/glyph/helper bytes and all ten native SKILL bodies preserved except sanctioned version lines; actual ZIP contains no wiki/reference assets and respects the existing budget. |
| AC-W108-06 | Exact 1.12.2 finite policies passed: nine registered/eight GA, optional UX, Preview Factory, absent FinOps; historical 1.12.0 Preview and unknown-future refusal retained. |
| AC-W108-07 | Actual 205/205 generated Identity inputs and 223/223 old PNG signatures/hashes verified before the new named profile; all 63 raster tests passed; old pins/releases unchanged. |
| AC-W108-08 | Full native L1, sequential native L2, exact-source CI, docs, image/source/licence and repeated/extracted package proofs passed as qualified below. |

Actual command evidence, not predicted counts:

- `python tools/dev.py check` — **exit 0, ALL GATES PASSED**:
  1,271 tests / 4,606 subtests, 22 qualified platform/explicit-integration
  skips, plugin self-test and all 219 DOM tests passed.
- `python tools/dev.py site e2e` — **exit 0, ALL GATES PASSED**:
  all **79 browser tests passed**; a checked-free port and CI mode prevented
  existing-server reuse. No retry/failure is reported.
- [CI 47502933782](https://github.com/urruegg/frontier-envisioning/actions/runs/47502933782)
  — full L1/L2/IaC passed at the same cut: 1,281 tests / 4,613 subtests,
  12 qualified skips, 219 DOM and all 79 browser tests. The retained
  overlapping-ZIP negative fixture accounts for its one warning.
  [CodeQL 47502933752](https://github.com/urruegg/frontier-envisioning/actions/runs/47502933752)
  passed.
- Combined wiki/reference/candidate/document/raster selectors — **104 tests /
  588 subtests passed**. Strict docs: **zero errors**, with no live
  approval/permission inference.
- Producer/checker and candidate code have actual RED/GREEN evidence;
  the nested new-parent failure and duplicate fixture discovery were
  corrected. The L1 reference test checks the actual tracked output.
- Two independent reference builds match **all 22 tracked file bytes**.
  Two independent package builds match every ZIP/checksum byte.
- The actual **97-member ZIP** equals source; its own extracted `-S`
  installer with no repository `PYTHONPATH` passed read-only preflight.
  Two actual extracted customer builds at identical paths match **all
  392 files**, including JSON/reports/identity ZIP; source/input bytes stayed
  unchanged. This repeat is SVG-only, not substitute raster evidence.
- The unmarked canonical example deliberately refused its E02-internal
  horizon-plan reference. The positive repeat follows the existing
  `CustomerPublication` fixture by classifying that whole block internal
  in a temporary input copy. No canonical source or privacy guard changed.
- `python tools/dev.py docs-demo` regenerated the ten current core captures.
  The five prior GA UX images remain unchanged and retain their dated
  provenance; the default gallery is still core-only.
- Final read-only integration audit — **no material finding**. This is AI
  review, not independent human approval.

Candidate package: **860,567 bytes**, SHA256
`96dc258ff8fc5c46379f51a7f0049888a24334950abb5973933260a546701b56`.
The local candidate ZIP and `SHA256SUMS.txt` are available for human hand-off.
The named input profile remains
`baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea`.

Actual Cowork installation/sync/tenant/native acceptance, source-sharing
permission, maintainer sign-off/merge and publication are **not performed
or implied**. Published 1.12.0 remains immutable. Protected instructions
still name legacy routing; #8 closure does not prove reconciliation.
