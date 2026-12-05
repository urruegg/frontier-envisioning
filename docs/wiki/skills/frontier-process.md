# Frontier Process

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; mappings and tenant readiness not certified |
| Scope | Optional GA local ontology, proposed CDM/data products and strict handoff checks |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-process/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Agree the business objects, authoritative keys and data products that proposed
agents need, before treating source-route ideas as ready infrastructure.

![Neutral task-list reference tile illustrating process steps and data-design review for Frontier Process](../../brandkit/assets/frontier-process.png)

[SVG reference](../../brandkit/assets/frontier-process.svg).
Native icon: `DataUsage`; documentation glyph: `task-list-ltr`.
Optional GA; documentation illustration only, not native icon loading.

## Purpose and routing

Use “Build the Caldova process ontology”, “Propose CDM mappings” or “Define
data products” only when requested. Route business value/ROI to
[Value Case](frontier-value-case.md), general HTML to
[Blueprint](frontier-blueprint.md) and PRD/architecture documents to
[Solution Design](frontier-solution-design.md).
Power BI report questions are not ontology design. The skill prepares local
files; it does not create Fabric tenant items.

## Inputs

- **Required:** reviewed normalised `frontier-blueprint/1.0`, system/process
  evidence and an authored `frontier-ontology/1.0` model.
  Obtain the Blueprint through [its procedure](frontier-blueprint.md).
- **Required for confirmed design:** actual owners, business keys, property
  types, relationships, supported source routes and reviewed mappings.
  Unknown tables, bindings and prerequisites remain named gaps.
- **Optional:** authorised semantic-model TMSL (`--semantic-model` with
  `--journey`), existing ontology and matching workshop feedback.

Read the [ontology method](../../../plugin/skills/frontier-process/references/ontology-method.md),
[CDM proposal map](../../../plugin/skills/frontier-process/templates/cdm-map.json)
and [dated Fabric canon](../../../plugin/skills/frontier-process/templates/fabric-iq-canon.json).
The [Caldova model](../../../plugin/skills/frontier-process/examples/caldova-ontology.json)
is synthetic; mappings labelled “to verify” are not confirmed system tables.

## Steps and commands

1. From the **repository root**, seed the model:

   ```powershell
   python plugin/skills/frontier-process/scripts/seed_ontology.py --blueprint working/frontier/caldova/blueprint.normalized.json --out working/frontier/caldova/ontology.json
   ```

2. Review/author business entities and keys, relationship ends/cardinality,
   properties with consistent types, source/binding proposals, rules,
   measures, data-product owners and realistic data-agent questions.
   Treat the seed's `_todo` as work, not completion.
3. Assess conditional routes. SAP Datasphere → ADLS Gen2 → Fabric/OneLake
   is a documented candidate, not direct support for arbitrary SAP.
   Confirm supported source family, Fabric capacity, Datasphere environment,
   Premium Outbound Integration entitlement and staging permissions.
   Entitlement is unpriced/to confirm, not licence approval; no silent
   ready-pipeline fallback or automatic route selection.
4. Use strict handoff validation after genuine gap resolution:

   ```powershell
   python plugin/skills/frontier-process/scripts/build_ontology.py --ontology working/frontier/caldova/ontology.json --blueprint working/frontier/caldova/blueprint.normalized.json --out-dir working/frontier/caldova/ontology-build --strict
   ```

   Expect local files only if checks pass. Any warning under `--strict`
   blocks writes, new directory creation and replacement of good output.
   An ordinary non-strict draft can retain legitimate warnings, but is not
   a strict handoff; do not remove warnings merely to pass.
5. When requested, use Blueprint's `--ontology` input for the extra page.
   Obtain a reviewed customer projection before sharing local products.

Installed usage runs from `frontier-process` with `scripts/…` and actual
absolute file/destination paths; the Blueprint remains its sibling.
Standalone ontology output defaults internal; `--audience customer` requests
projection, not clearance. Preserve original evidence context.

## Outputs

`ontology.ttl`, `ontology.md`, `data-products.md`, `data-agents.md` and
`ontology.normalized.json`; requested Blueprint integration adds its Ontology
page, readiness and risks. CDM mappings, OneLake medallion bindings and data
products remain proposals until actual data-owner review.
Data agents have **at most five sources each**. Semantic models own measures;
entity bindings and known Preview limitations need separate review.

## Caldova example

Model the synthetic relation “Asset has Work order” for Service. Ask which
system owns each key, who confirms quality and whether Report Agent consumes
a curated product or existing knowledge. If a candidate SAP route lacks
entitlement evidence, keep `path=unresolved`, no current item binding and
an owned prerequisite gap. A saved workshop verdict cannot make that route
currently ready.

## Review and failures

Duplicate property names with different types require an explicit corrected
model; unknown relationship ends/agents need real references.
More than five sources requires a reviewed sub-process split or suitable
ontology grounding, not raising the limit. Missing semantic-model tooling
leaves measures “to define”.
Strict warning refusal is intentional. Reserved citation collisions/malformed
route assessments fail even without strict mode.
Verify native import and keys/bindings in a separately authorised tenant review;
local Turtle does not establish successful Fabric import.

## Limits

GA describes the optional wrapper. Fabric ontology/agent/operations retain
Preview/provider caveats; mappings and source support require dated review.
Domain grouping is not security enforcement, data agents are read-only and
operations actions require human approval. No tenant, pipeline or data product
is provisioned; public citations do not clear restricted estate evidence.

**Back:** [Catalogue](README.md). **Next:** [Blueprint integration](frontier-blueprint.md)
or [review data boundaries](../architecture-data.md).
