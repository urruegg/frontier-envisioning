# Frontier Solution Design

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; scaffolding is not readiness approval |
| Scope | GA canonical-ID PRD, design, ADR and applicable readiness Markdown |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-solution-design/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Give the build team a clear statement of what to build, how it should work,
why the architecture was chosen and which decisions remain open.

![Neutral connected-plug reference tile illustrating interfaces and architecture decisions in Frontier Solution Design](../../brandkit/assets/frontier-solution-design.png)

[SVG reference](../../brandkit/assets/frontier-solution-design.svg).
Native icon: `BranchFork`; documentation glyph: `plug-connected`.
GA, not optional; the illustration is distinct from the native icon.

## Purpose and routing

Use “Write the Caldova MVP PRD” or “Create solution design and ADRs”.
“Scaffold a design repository” means Markdown documents here, not a complete
foundation ZIP. Clarify “Set up a repo” before doing either.
Route a specifically requested reviewed full starter ZIP to
[Factory](frontier-software-factory.md), HTML to [Blueprint](frontier-blueprint.md)
and context retrieval to [Discovery](frontier-context-discovery.md).
This skill does not generate application code or create live repositories.

## Inputs

- **Required:** latest reviewed normalised `frontier-blueprint/1.0` and agreed
  MVP agent IDs/flags. Prefer `meta.status=validated`; otherwise label design
  “Draft for validation” and list unconfirmed assumptions.
- **Supporting evidence:** context, actual feedback/transcript, owned decisions,
  workflow/write envelopes and available identity naming.
- **Optional:** `--mvp` explicit subset and truthful `--author`; no finance
  acknowledgement flag belongs to this scaffold.

Obtain `working/frontier/caldova/blueprint.normalized.json` through
[Blueprint](frontier-blueprint.md), not an invented JSON file. For customer
deliverables use a reviewed customer-projected record and keep originals
private. Read [design rules](../../../plugin/skills/frontier-solution-design/references/design-rules.md)
and the [dated reference architecture](../../../plugin/skills/frontier-solution-design/references/frontier-reference-architecture.md).

## Steps and commands

1. Confirm the document intent, exact Blueprint version and MVP scope.
2. From the **repository root**, scaffold into a separate design directory:

   ```powershell
   python plugin/skills/frontier-solution-design/scripts/scaffold_design_docs.py --blueprint working/frontier/caldova/blueprint.normalized.json --out-dir working/frontier/caldova/design
   ```

   Installed usage runs from `frontier-solution-design` using
   `scripts/scaffold_design_docs.py` and actual absolute local paths.
3. Complete each `[To complete]` using cited evidence or an explicit D-/TD-
   decision with a real accountable role. A scaffold does not supply reviews.
4. Record build choice, workflow/agent pattern, declared write envelope,
   connection holder, human seam, identity/environment, DLP, evaluation and KPI.
   Verify provider availability against dated authoritative sources; keep
   unverified capabilities marked “verify”.
5. Review the actual Markdown and source bindings, then deliver only through
   authorised artefact mechanisms after separate audience/sharing review.

The actual CLI accepts `--blueprint`, `--out-dir`, `--mvp` and `--author`.
It is not a Factory exporter or a full repository/archive builder.

## Outputs

`prd.md`, `solution-design.md`, `adr/ADR-000n-*.md`, and `it-readiness.md`
when readiness data is present. Blueprint page/download and scaffold use
identical canonical `prd_model.py` copies: full-model allocation precedes MVP
selection, so subsets preserve surviving requirement IDs.
PRD owns requirements, design owns architecture and ADRs own rationale.
Open decisions and readiness gaps remain visible, with owners and next actions.

## Caldova example

For the synthetic Service Report MVP, write a requirement for an evidence-linked
draft and an acceptance check that a missing source prevents finalisation.
Design deterministic retrieval and a workflow-held write with process-owner
review. An ADR compares a single agent plus workflow with a more complex
multi-agent design. Leave retention policy, approved connection and evaluation
dataset as owned gaps until actual evidence/review settles them; do not assert
tenant configuration from a diagram.

## Review and failures

“No MVP agents” requires explicit scope selection or corrected reviewed flags.
Missing transcript evidence remains an unconfirmed requirement, not fabricated
customer agreement. Check stable IDs, seven declarations, system-of-record
authority, evaluation/refusals and consistency with identity/readiness.
Unknown provider support becomes an owned technical decision.
Do not copy internal evidence into customer Markdown or infer readiness from
the generated file count.

## Limits

This is document scaffolding and completion, not implementation, live repository
setup, tenant provisioning or deployment. Canon ADRs arrive as proposals;
metadata and computed readiness do not approve execution. GA is a wrapper
designation, not provider/host acceptance or sharing clearance.

**Back:** [Catalogue](README.md). **Next:** [Identity review](frontier-agent-identity.md)
or, only when explicitly requested after reviewed design,
[Factory](frontier-software-factory.md).
