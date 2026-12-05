# SPRINT-016 — Solution wiki and skill identity reference

| Field | Value |
|---|---|
| Version | 0.4 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation-only planning |
| Status | Exact written plan approved; implementation started; final feature, image and package verification pending |
| Scope | Public customer-neutral repository wiki and separate nine-skill current-source identity reference; confirmed target 1.12.2 |
| References | [Catalogue](README.md), [Issue #108](https://github.com/urruegg/frontier-envisioning/issues/108), [Idea](../ideas/2026-12-05-wiki-skill-brandkit.md), [Specification](../specs/2026-12-05-wiki-skill-brandkit-design.md), [Plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md), [Draft PR #109](https://github.com/urruegg/frontier-envisioning/pull/109), [Design approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629), [PRD](../prd.md), [Architecture and verification](../solution-design.md) |

## Goal and owner

Explain the solution through a useful repository wiki and a distinct,
licence-evidenced illustration for each registered skill. `@urruegg` is the
accountable owner; agent authorship is not approval.

## Draft work items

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
