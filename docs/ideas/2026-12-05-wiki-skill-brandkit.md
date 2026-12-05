# Solution wiki and skill identity brandkit

| Field | Value |
|---|---|
| Version | 0.6 |
| Date | 2026-12-05 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted draft intake from the human request and read-only source inspection; AI assistant (formal planning and actual approval checkpoint) |
| Status | Approved implementation verified at 9d36b1c; documentation closeout and human hand-off; no publication implied |
| Scope | Detailed versioned solution wiki, nine-skill identity reference assets and the requested 1.12.2 preparation |
| References | [Catalogue](README.md), [Draft #108](https://github.com/urruegg/frontier-envisioning/issues/108), [Formal specification](../specs/2026-12-05-wiki-skill-brandkit-design.md), [Detailed plan](../plans/2026-12-05-wiki-skill-brandkit-plan.md), [SPRINT-016](../sprints/SPRINT-016-wiki-skill-brandkit.md), [Actual design approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629), [Draft PR #109](https://github.com/urruegg/frontier-envisioning/pull/109), [Documentation](../README.md), [Product requirements](../prd.md), [Solution design](../solution-design.md), [Identity skill](../../plugin/skills/frontier-agent-identity/SKILL.md), [Delivery catalogue](../sprints/README.md) |

## Problem and outcome

Readers need a detailed, navigable explanation of the solution and recognisable
skill identities, not scattered procedures or a misleading claim that every
proposed integration is implemented. The human requested a repository wiki,
the skill identity/icon/brandkit material and a bump to **1.12.2**.

This is the written proposal, not the wiki itself. Its original intake was
unapproved; the later actual approvals are recorded below. Implementation
now follows the approved plan. GitHub Wiki publication and setting changes
are not included.

## Read-only findings

- Main `a1479f5` contains nine registered skills: eight GA including optional
  UX, plus optional Preview Factory. The latest published release is still
  1.12.0; metadata/installation/provider/GA states must be distinguished.
- GitHub Wiki is enabled. No versioned `docs/wiki` exists in the source
  repository. Enabled settings do not establish published wiki content.
- The supplied local folder is the historical 1.11.0 identity-skill Cowork
  repack. **18 of its 21 files already match** the current identity skill.
  No file is missing. Differences are `SKILL.md`,
  `kit/scripts/identity_docs.py` and `references/identity-method.md`.
  Keep the newer implementation, not a wholesale older-folder replacement.
- The incoming README claims historical Cowork acceptance; that is retrieved
  source data, not independently verified acceptance of the current package.
- Caldova examples are fictitious. They do not supply an approved Frontier
  corporate logo, palette or font policy. Microsoft product-logo terms and
  Fluent glyph licences remain separate.

## Recommended design: two reviewable slices

### A. Authoritative repository wiki

Keep the wiki under `docs/wiki`, linked from the root and documentation entry
points. Proposed chapters:

1. Solution overview, users and outcome-driven method.
2. Installation, first workshop and safe starter requests.
3. Workshop journey, evidence, decisions and handover.
4. Architecture, data contracts and prompt/context/harness/agent boundaries.
5. Skill catalogue and a dedicated page for each of the nine registered skills:
   purpose, routing, inputs, outputs, commands, example, failure guidance and limits.
6. UX and identity walkthroughs with actual synthetic examples.
7. Engineering, quality gates, versioning and human release/deployment handoffs.
8. Troubleshooting and what is not covered.

PRD, solution design and ADRs retain authority. Link them rather than copying
their full policy/history. Include only customer-neutral public technical
content and synthetic Caldova examples; do not copy internal analyses or real
engagement material or infer sharing clearance from public visibility.

### B. Separate skill-identity reference/brandkit

Use current trusted metadata/assets/tools, not code executed from Downloads.
Propose a repository-level catalogue, source/licence manifest and a dedicated
icon/reference entry per registered skill, outside the packaged skill folder.
Preserve native Cowork icon-name metadata and the 20-extra-file skill budget.

Verify licences and brand sources before copying or deriving assets. Do not
repurpose Microsoft product logos as Frontier branding or relabel Caldova
colours as approved corporate branding. If an asset/glyph/brand source is
missing or unclear, report the gap rather than inventing provenance or using
a success-shaped fallback. Exported documentation icons do not prove custom
native-harness icon loading.

Keep current identity producer code, customer defaults, privacy fixes,
templates and examples intact. Keep UX GA, Factory/Teams host Preview and
source-only FinOps. No new MCP/React/SwiftUI app, Entra provisioning, live
business action or deployment is part of this work.

## Approaches and trade-offs

| Approach | Trade-off |
|---|---|
| Recommended: versioned repository wiki and brandkit | Reviewed together in normal PRs; local links/source checks; clear version provenance; no settings or direct wiki push needed. |
| Optional GitHub Wiki mirror from that reviewed source | Familiar Wiki tab, but needs a single-source export and human publication; no competing copy or automatic settings change. |
| GitHub-Wiki-only or historical-repack-only | Weaker review/version traceability or incomplete solution guidance; not recommended. |

## Version and verification boundary

The requested target is 1.12.2, not an assumed version. After actual design,
written-spec and plan review, use the sanctioned bump before plugin edits.
Extend exact finite GA/package/raster profiles without changing old hashes;
measure generated inputs before permitting new-version raster replay.
Preserve all published assets/tags and existing stricter controls.

Validate wiki navigation/metadata/source links, the nine-skill asset manifest,
licences, safe SVG/PNG output, unchanged producer inputs and package scope.
Use genuine RED/GREEN for any checker/code change, then full
`python tools/dev.py check`, appropriate browser/image checks, repeated exact
package proof and a draft PR with actual results. Installation, sync, host
acceptance and publication remain separate.

## Approval and readiness

Accountable owner: `@urruegg`. At the original intake, the brandkit-scope
question could not be answered because the user was unavailable; the text
above was then an agent recommendation. Preserve that dated intake history.

At **2026-12-05T07:52:42+01:00**, the human stated:
**“I approve the design and you can proceed to implement it sub agent driven”.**
The [actual #108 approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629)
binds this to the existing written proposal at
`4d9ae3e2b5e001056e7fea1b55d9351b1b19420d`. Repository-first wiki and
separate current-source nine-skill reference, target **1.12.2**, are approved;
subagent-driven execution is selected. Formalisation and the new detailed
plan are linked above. This is not approval of an unwritten detailed plan:
the parent must obtain explicit exact-plan approval and human readiness
before any delegated implementation.

At **2026-12-05T09:09:53+01:00**, the human supplied the
**explicit written-plan approval** in response to the committed review target.
The [actual execution receipt](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7434701485)
binds approval to `714a20c46b23c799cf2ff321a1678a5ad1546f99` and plan SHA256
`effc9ea34471fb32be621062a498db431953fb92ae329600fa5f60c4193a2b74`.
The earlier plan-approval blocker is resolved. The original frozen plan
remains a planning snapshot; this receipt supplies the later human decision.
Final source, image and package evidence is recorded in the
[sprint closeout](../sprints/SPRINT-016-wiki-skill-brandkit.md#implementation-and-verification-closeout).

[SPRINT-016](../sprints/SPRINT-016-wiki-skill-brandkit.md) now provides the
real issue/idea/spec/plan/owner/acceptance links. Draft #109 is evidence,
not approval. No Ready/approval label, actual host/brand acceptance, product
change, merge or publication is inferred. The parent's live `gh` check
verified [#8](https://github.com/urruegg/frontier-envisioning/issues/8)
**CLOSED at 2026-11-28T09:46:48Z**. Protected guidance still names legacy
session-start routing; issue closure does not prove migration. Human
verification/reconciliation of that protected routing remains separate;
no hook changes are part of this slice.

The parent now reports automatic
[CI 47490666421](https://github.com/urruegg/frontier-envisioning/actions/runs/47490666421)
**SUCCESS**: 1,267 tests / 4,520 subtests, 12 skips, 219 DOM and 78 browser
tests. That proposal-head result is not verification of this revised plan or
future implementation. The parent-owned native `wikikit-intake-baseline`
has now completed **exit 0**: actual `python tools/dev.py check` ended
**ALL GATES PASSED**, with 1,257 passed / 4,513 subtests, 22 skips and
219 DOM tests. No command remains running and this baseline need not be
awaited or restarted before a later approved bump. These are unchanged
product/proposal-baseline results, not new wiki/brandkit acceptance.
Exact written-plan approval remains pending.

The revised plan keeps the approved scope and glyph mapping. It uses shared
repository metadata helpers, fixture-only measured raster recipes, existing
package/source parity checks and genuine pre-generation image RED; no new
one-version source-rewriting tool or duplicate generic parity test is planned.
