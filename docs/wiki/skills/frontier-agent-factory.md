# Frontier Agent Factory

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained Preview skill guide; no acquisition or transfer approval |
| Scope | Explicit offline full starter-repository ZIP from pinned source and reviewed originals |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-agent-factory/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Hand a receiving team a complete pinned foundation with preserved reviewed
documents and honest intake gaps, not newly generated application code.

![Neutral add-bot reference tile illustrating the reviewed starter handover of Frontier Agent Factory](../../brandkit/assets/frontier-agent-factory.png)

[SVG reference](../../brandkit/assets/frontier-agent-factory.svg).
Native icon: `Box`; documentation glyph: `bot-add`.
Optional Preview, `requires_preview_ack=false`; documentation illustration only.

## Purpose and routing

Use “Prepare a full Caldova starter-repository ZIP from these reviewed MVP
artefacts”. Do not invoke it automatically after a PRD.
PRD/design/ADRs go to [Solution Design](frontier-solution-design.md), HTML to
[Blueprint](frontier-blueprint.md), and scoped Work IQ evidence to
[Discovery](frontier-context-discovery.md).
“Set up a repo” needs clarification: document scaffolding or full offline ZIP?
Live repository setup, application code, tenant operations and deployment are
not this skill.

## Inputs

- **Required:** an authored `frontier-agent-factory-request/1.0` request,
  genuine pinned compatible template ZIP, authoritative reviewed original
  documents and separately reviewed customer-safe baselines.
- **Required recorded evidence:** exact scope/owners, latest-source discovery
  and acquisition, original-to-factory solution/agent/requirement maps,
  classification, metadata/file sharing and transfer review.
- **Optional:** applicable prior accepted records and additional reviewed
  artefacts; missing roles/gaps must be declared truthfully.

Read the [handover contract](../../../plugin/skills/frontier-agent-factory/references/handover-contract.md),
[fixed template profile](../../../plugin/skills/frontier-agent-factory/references/template-profile.json)
and [synthetic Caldova request](../../../plugin/skills/frontier-agent-factory/examples/caldova-handover.json)
before authoring. The latter's receipts/approvals and tiny fixture checksum
are not real approval, acquisition or authentic upstream bytes.
Declare all eight receiver roles per solution; PRD/design cannot be N/A.
The retained `finops` role is compatibility metadata, not an installed cost
engine or a reason to invent zero budgets/false N/A.

## Steps and commands

1. Confirm the explicit full-ZIP request and selected reviewed MVP scope.
   Freeze authored PRD/design/ADRs and original IDs; never re-scaffold them.
2. Through an **actually available authorised host capability**, discover
   the uniquely latest stable release of
   [urruegg/frontier-agent-factory](https://github.com/urruegg/frontier-agent-factory)
   with complete pagination. Retain only actual `id`, `tag_name`,
   `published_at`, `draft`, `prerelease` per enumerated release; resolve only
   the selected stable tag to its immutable commit and acquire actual bytes.
   Incompatible latest blocks export; never choose older/main fallback.
   Only healthy complete discovery with no stable candidate permits an
   explicitly approved immutable **unreleased-bootstrap** commit.
3. Freeze the actual receipt, archive/wrapper and review chronology.
   Record real originals under `working/frontier/caldova/factory/originals`
   and baselines under `…/baselines`, using the contract's
   `docs/intake/records/<id>/artifacts/…` baseline layout.
   Author `request.json`; source/baseline hashes must be absent because the
   producer computes them. A valid needs-clarification starter still requires
   genuine acquisition, owners and transfer evidence.
4. From the **repository root**, with those inputs actually prepared:

   ```powershell
   python plugin/skills/frontier-agent-factory/scripts/export_factory.py --request working/frontier/caldova/factory/request.json --template working/frontier/caldova/factory/template.zip --source-root working/frontier/caldova/factory/originals --baseline-root working/frontier/caldova/factory/baselines --out working/frontier/caldova/factory/caldova-starter.zip
   ```

   Installed usage runs from `frontier-agent-factory` with
   `scripts/export_factory.py`, trusted bundled helpers and actual absolute
   local paths. The producer is offline Python 3.11+ stdlib, not an acquirer.
   Keep the fresh output distinct from inputs/outside both roots.
5. Parse actual success stdout and inspect the actual ZIP before authorised
   delivery. Report source pin, ZIP hash and intake disposition separately
   from receiving validation, host acceptance and tenant readiness.

There is no execute/network/force/skip-profile/drop option. Ordinary
non-financial export has no finance-acknowledgement requirement; a flag cannot
supply missing financial owner validation.

## Outputs

Full pinned foundation, with policies/workflows/locks/licences/modes preserved,
plus `START_HERE.md`, `handover/manifest.json` and intake records/artefacts.
Frozen reviewed inputs reproduce deterministic ZIP bytes; no acquired member
is executed. Needs-clarification is a review starter, not accepted build scope.
Explicit invalid acceptance fails rather than downgrading.
The receiving team validates originals/baselines/intake and resolves gaps;
export does not run that toolchain or authenticate reviews.

## Caldova example

For a synthetic Service Report MVP, preserve its reviewed PRD/design and
canonical requirement map in a full foundation review starter. Declare an
unresolved approved-connection gap rather than inventing tenant readiness.
The example JSON demonstrates shape only: obtain genuine source/transfer
evidence for the actual handover before running export. Do not copy its
fictional bootstrap approval or claim its fixture represents today's release.

## Review and failures

Source ZIP limits: **32 MiB compressed, 64 MiB decoded, 4,096 members**;
receiver files **16 MiB each**, intake JSON **1 MiB**, and **one shared
64 MiB originals-plus-baselines budget**. Final repository: **128 MiB
expanded, 4,096 members**, including generated files. Source ZIP compression
supports STORE/DEFLATE only.
Unsafe paths, collisions, links/reparse points, corruption, missing helpers
and unsupported files fail without replacing the previous good ZIP.
Ordinary `.md`, `.txt`, `.json`, `.pdf`, `.docx`, `.xlsx`, `.pptx`, `.csv`
are supported; HTML/ZIP/Turtle needs an actually reviewed JSON/Markdown
equivalent, not renaming or silent omission.
`FACTORY_BLUEPRINT_FINANCIAL_CONTEXT` refuses a derived Blueprint context;
obtain legitimate compatible originals/projections upstream, never strip it.
Unknown/incomplete discovery is not evidence of no release.

## Limits

Preview remains distinct from provider/host maturity. Export grants no
repository, tenant, transfer, IP, budget or deployment permission and starts
no governed work units. Receiver prerequisites are Python 3.12+ and Node 24
LTS; this producer does not install them. First receiver host profile is
GitHub.com/GitHub Enterprise Cloud, not native Azure DevOps or GHES certification.
Public visibility and M365 read access are not transfer clearance.

**Back:** [Catalogue](README.md). **Next:** receiving-team review under the
[contract](../../../plugin/skills/frontier-agent-factory/references/handover-contract.md),
or [troubleshooting](../troubleshooting.md).
