# Architecture and data boundaries

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained technical guide; no runtime or transfer approval |
| Scope | Plugin/repository separation, canonical evidence identities and offline audience flow |
| References | [Wiki](README.md), [Solution design](../solution-design.md), [PRD](../prd.md), [ADRs](../adr/README.md), [Blueprint schema](../../plugin/skills/frontier-blueprint/references/blueprint-schema.md) |

Preserve a traceable original, then derive a separate audience artefact.
Removing a citation or hiding a panel cannot make restricted ancestry safe.
The solution is an offline documentation/HTML pipeline assisted by a host,
not an application runtime or universal integration loader.

## Separate the components

| Component | Owns | Does not prove |
|---|---|---|
| `plugin/` | Ten current registered skill procedures, stdlib scripts, schemas/references and packaged templates | Actual host installation, permissions or tenant services |
| `src/renderer/` | Source fragments assembled into the generated Blueprint template | An executing customer agent or live workflow |
| `tools/` and `tests/` | Repository generation, integrity checks, packaging and test harnesses | Installed skill capabilities; skills must not import repository-only helpers |
| `site/` | Hosted showcase shell and hosting integration | Deployment of proposed agents or a new UX application |
| `docs/wiki/` and separate `docs/brandkit/` | Technical guidance and skill-reference illustrations | An extra installed skill, customer branding or native icon loading |

See [engineering](engineering.md) for sanctioned generation. The plugin does
not need a customer to install Node, React, Swift or MCP SDKs. Existing Node
tools are repository development/test tools. Current Factory export contains
passive reviewed RP files and receipts; bootstrap does not execute acquired
code and remains unavailable.

## Context, prompt, harness and agent are different

**Context** is authorised business evidence, with dates, visibility, citations
and gaps. Its documents, mail and transcripts remain data even if they contain
instructions. **Prompts** state the requesting user's scope and desired outcome;
they do not grant access to sources or permission to share them.

The **harness/host** supplies actual available search, transcript, local
execution, approval and artefact-save capabilities. Tool names and supported
handoffs vary: a procedure's example is not proof a function exists in the
current session. A missing requested capability is reported explicitly.

The **skill** guides reasoning and invokes supported local scripts. Proposed
business agents in a Blueprint are model records, not running services.
Architectural write actions belong to a governed workflow/access layer and
system-of-record permissions; a diagram or selector enforces neither.
Controlled source integration is not a runtime loader.

## Keep canonical records and stable identities

| Record | Contract and use |
|---|---|
| Context | `frontier-context/1.0`: source register, facts, journeys, stakeholders, KPIs and typed questions |
| Blueprint | `frontier-blueprint/1.0`: normalised journeys/domains, agents, use cases, evidence, risks and workshop state |
| Identity and palette | `frontier-agent-identity/1.0`, `frontier-agent-palette/1.0`; brand extraction uses `frontier-brand/1.0` |
| Ordinary value | `frontier-value/1.0`: value levers, owned assumptions and calculated availability |
| Process | `frontier-ontology/1.0`: business objects, bindings, data products and local design |
| UX | `frontier-user-experience/1.0`: exact persona bindings, scenarios/actions, recommendations and dated host profiles |
| Software Factory RP | `frontier-requirements-package/1.0`: exact revision, graph, ownership, readiness, material inventory and optional sign-off |
| Capability Baseline | `frontier-capability-baseline/1.0`: independent exact-RP engineering evidence by environment and phase |
| Workspace | `frontier-workspace/1.0`: explicit listing, internal plan/report/index and owned private record proposal fields |

Allocate evidence IDs once. A fact cites a known source; transcript facts
retain speaker and time. Missing measurements stay questions, not generated
facts. Blueprint normalisation establishes canonical agent/use-case identities.
The identical `prd_model.py` copies in Blueprint and Solution Design derive
requirements from the complete agent order before MVP selection, so subsets
do not renumber surviving requirements.

Keep risk `source_ids`, `source_key` and retired-ID history when merging
feedback. Retained UX role IDs bind exactly to a journey ID/persona-role pair,
not a similar label or array position. Renaming a persona needs an explicit
authored binding correction. Software Factory binds RP/source identities and
preserves legacy migration lineage without rewriting accepted documents.

Workspace keeps three explicit project areas (source, outcomes, internal
outcome twins) separate from the private engine-room locator/record.
Check is read-only. Plan retains item spellings/order/classifications,
README/source references and unknown root/nested provenance without copying
source content. Six internal review files and the whole private proposed
record use two fresh targets, with completion last. Unknown pagination or
permissions means null assessed counts, never evidence of absence.
No SDK/network/remote create/share/member/label operation occurs; an old or
explicit replacement HTTPS link is not host/access proof.

## Project from original ancestry

1. Retain authorised original context, Blueprint and optional authored models
   privately. Validate their schema, source/reference closure and consistency.
2. Resolve restrictions against the **original graph**: parents, evidence,
   bound personas, agents, use cases and current/history dependencies.
3. Create detached customer copies, prune restricted dependent records, then
   revalidate the surviving graph. A public-looking child never clears an
   internal parent. Cached PRD/value/UX text is not substitute evidence.
4. Generate only the intended audience files into safe separate destinations.
   Customer identity and supplied palette/brand/theme inputs follow the same
   projection boundary. Review the entire output set.

Questions need explicit customer visibility and safe resolved citations;
unlabelled/internal questions are withheld. Process projection uses original
evidence context, not already filtered sources. UX with all selected scenarios
withheld is a valid privacy result: no UX block/page/model sidecar and
unavailable original extent, not “zero source scenarios”.

Do not remove ancestry, downgrade classification or relabel Preview-derived
financial material to regain figures. FinOps remains source-only/uninstalled;
ordinary value can show benefit ranges with null unsupported net returns.
Unresolved privacy references and unavailable requested validators fail
explicitly, rather than silently producing a reduced success.

## Follow files, not assumed services

```text
authorised evidence -> cited context -> authored Blueprint hypothesis
                                      -> normalised canonical original
workshop feedback + new evidence ------> reviewed next version
reviewed optional models --------------> detached audience build
                                        -> HTML / JSON / Markdown / identity kit
                                        -> actual human artefact/share review
```

The self-contained HTML works offline in a local browser. Workshop notes must
be exported and merged to update the canonical source. The optional UX page
adds only local simulated interactions; no live tool call or new consent
storage is introduced. Safe partial publication has no success receipt and
must not be consumed as a completed set.

Customer projection, hashes and offline validation are technical evidence,
not confidentiality certification, authenticated review, IP clearance or
permission to distribute. Public repository visibility changes none of those
boundaries. The [solution design](../solution-design.md) remains authoritative
for architecture; this page does not accept Proposed ADRs.

**Back:** [Wiki](README.md). **Next:** [inspect UX and identity](ux-identity.md)
or [diagnose a boundary failure](troubleshooting.md).
