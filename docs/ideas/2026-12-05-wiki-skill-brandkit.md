# Solution wiki and skill identity brandkit

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted draft intake from the human request and read-only source inspection |
| Status | Proposed design; actual human approval pending; not Ready or implemented |
| Scope | Detailed versioned solution wiki, nine-skill identity reference assets and the requested 1.12.2 preparation |
| References | [Catalogue](README.md), [Draft #108](https://github.com/urruegg/frontier-envisioning/issues/108), [Documentation](../README.md), [Product requirements](../prd.md), [Solution design](../solution-design.md), [Identity skill](../../plugin/skills/frontier-agent-identity/SKILL.md), [Draft delivery catalogue](../sprints/README.md) |

## Problem and outcome

Readers need a detailed, navigable explanation of the solution and recognisable
skill identities, not scattered procedures or a misleading claim that every
proposed integration is implemented. The human requested a repository wiki,
the skill identity/icon/brandkit material and a bump to **1.12.2**.

This is a draft proposal, not the wiki itself. No plugin, asset import, version
bump, GitHub Wiki publication or repository-setting change has started.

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

Accountable owner: `@urruegg`. The human request states the desired outcome
and target version. The brandkit-scope question could not be answered because
the user was unavailable. The recommendation above is an **agent proposal**,
not a human choice or approval.

Actual design approval and written spec/plan review are still required.
No Ready/approval label, delegated implementation or product change is inferred.
This catalogue draft is not a numbered sprint file: create that linked record
only when real issue/idea/spec/plan links exist, never fake placeholder links.
