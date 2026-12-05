# Frontier Blueprint

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; hypotheses and names are not approvals |
| Scope | GA four-part Blueprint authoring, audience builds and feedback identity preservation |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-blueprint/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Make the proposed operating model concrete enough to challenge in a workshop,
then preserve those decisions in a reproducible next version.

![Neutral organisation reference tile illustrating the human-led journey and agent model in Frontier Blueprint](../../brandkit/assets/frontier-blueprint.png)

[SVG reference](../../brandkit/assets/frontier-blueprint.svg).
Native icon: `Organization`; documentation glyph: `organization`.
GA, not optional; reference images are separate documentation assets.

## Purpose and routing

Use “Build the Frontier blueprint for Caldova”, “Update workshop feedback” or
“Make the customer-ready version” for general Blueprint HTML.
Context retrieval belongs to [Discovery](frontier-context-discovery.md),
PRD/design documents to [Solution Design](frontier-solution-design.md),
name approval to [Identity](frontier-agent-identity.md), and UX-only modelling
to [User Experience](frontier-user-experience.md).
This is not a generic HTML generator or a full starter-repository ZIP producer.

## Inputs

- **Required for evidence-led seeding:** validated
  `working/frontier/caldova/customer-context.json` from Discovery.
  Author the resulting [`frontier-blueprint/1.0`](../../../plugin/skills/frontier-blueprint/references/blueprint-schema.md)
  hypothesis; the seed's `_todo` is not finished design.
- **Required for default kit generation:** current installed Identity sibling,
  or its current repository source in repository usage.
- **Optional, only when applicable:** reviewed identity config/palette or
  customer-authored theme, ordinary value `--value`, requested ontology
  `--ontology`, and one requested UX source.
- **For updates:** exact normalised version shown in the workshop plus its
  exported feedback and new cited evidence.

Use the [authoring guide](../../../plugin/skills/frontier-blueprint/references/authoring-guide.md)
and [canon defaults](../../../plugin/skills/frontier-blueprint/templates/blueprint-defaults.json).
The [synthetic Blueprint](../../../plugin/skills/frontier-blueprint/examples/caldova-blueprint.json)
is a demonstration, not evidence of actual customer systems or review.

## Steps and commands

From the **repository root**, after collecting/reviewing context:

```powershell
python plugin/skills/frontier-blueprint/scripts/seed_blueprint.py --context working/frontier/caldova/customer-context.json --out working/frontier/caldova/blueprint.json
```

1. Author journey stages, exact agent references, personas, use cases,
   source citations and MVP choices. Fill canvases, workflows and the seven
   declarations; distinguish authored workflow from one derived from the plan.
2. Retain the original canonical record privately. A separate internal build
   can produce the common original used by subsequent skill pages:

   ```powershell
   python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/blueprint.json --out-dir working/frontier/caldova/internal-build --audience internal --save-normalized working/frontier/caldova/blueprint.normalized.json
   ```

3. Build an unused separate customer destination and inspect the projection:

   ```powershell
   python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/blueprint.json --out-dir working/frontier/caldova/customer-build --audience customer --save-normalized working/frontier/caldova/customer-build/blueprint.normalized.json
   ```

4. Resolve errors and explain remaining warnings. Review the complete HTML,
   embedded/projected JSON and proposed identity products before permitted sharing.
5. After the workshop, merge feedback against the shown normalised version:

   ```powershell
   python plugin/skills/frontier-blueprint/scripts/merge_feedback.py --blueprint working/frontier/caldova/blueprint.normalized.json --feedback working/frontier/caldova/workshop-feedback.json --out working/frontier/caldova/blueprint.v0.2.json
   ```

   This requires the actual exported matching feedback file; add new transcript
   evidence, review scope confirmation and rebuild a new version.

Installed usage runs from `frontier-blueprint` with `scripts/…`, Identity as
`../frontier-agent-identity`, and actual absolute evidence/output paths.
Never compensate for missing installed siblings with repository imports.

## Outputs

Self-contained HTML, proposed identity ZIP/catalogue and requested normalised
JSON/report. **Vision** holds outcomes, organisation, journeys, use cases and
PRD; **Design** holds agents, identity, architecture/readiness and requested
UX/ontology; **Build** holds roadmap/Plan; **Workshops** holds attendees,
discovery, risks/evidence. Optional inputs determine the additional views.
The original canonical record is retained privately for future feedback;
the customer projection is a separate derivative, not sharing clearance.

## Caldova example

Propose a synthetic Service Report MVP: deterministic gathering of approved
service data, an agent draft, a process-owner review and a workflow-held write
to the system of record. Cite the synthetic workshop note for rework pain;
keep missing baseline time as a question. Ask the workshop whether the
proposed review/write boundary is sufficient, then merge its actual verdict.
Names remain an Identity proposal and the Plan card remains planning state.

## Review and failures

Check exact IDs, citations, human approval seams, canvases/declarations,
internal-derived records and all output files. A failed requested customer
identity build is fatal; only an explicit `--no-identity` request selects
kit-free output. Do not hide the failure as success.
Another Blueprint's feedback or unknown risk IDs require clarification.
Preserve `source_ids`, `source_key` and retired-ID history; never silently
transfer verdicts after reordering.
For privacy/publication refusal, correct legitimate authored inputs and
choose new targets; do not strip ancestry, unlink caller files or hand-edit HTML.

## Limits

HTML is an offline workshop tool, not an executing Copilot Studio workflow,
tenant app or live Plan integration. Provider availability needs dated review;
GA is not certification. Identity branding is not Entra provisioning.
Customer projection and public visibility grant no external/IP clearance.

**Back:** [Catalogue](README.md). **Next:** [Solution Design](frontier-solution-design.md)
after scope confirmation, or [Identity](frontier-agent-identity.md).
