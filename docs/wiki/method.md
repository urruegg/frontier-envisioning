# Run an evidence-led envisioning

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained technical guide; no build or sharing approval |
| Scope | Core engagement inputs, outputs, review seams and explicitly requested extensions |
| References | [Wiki](README.md), [Installed method](../../plugin/skills/frontier-envisioning/references/method.md), [Envisioning procedure](skills/frontier-envisioning.md), [PRD](../prd.md) |

Progress from **Frame → Discovery → Hypothesis → Workshop → Consolidation →
Design/Identity → explicit optional handover**. Choose the next phase from
actual artefacts and decisions, not from a fixed agent chain. A single-step
request goes directly to its appropriate [skill](skills/README.md).

## Frame the decision

Ask which journey or function is in scope, what outcome the sponsor wants,
when the workshop takes place, who can confirm the process and which sources
are authorised. Record classification, sharing constraints and evidence
access separately. Resolve competing engagement folders before reading them.

For synthetic Caldova, frame service-report preparation as a candidate:
“Can a reviewed draft reduce report rework without changing the authoritative
service record?” This is a hypothesis, not an observed improvement.
Collect the process owner, report sample, current review steps and baseline
measurement plan. Do not infer attendance, consent or a KPI value.

## Discover what is known

Use [Context Discovery](skills/frontier-context-discovery.md) for scoped
retrieval through actual authorised tools, or supplied authorised attachments.
Agree the date window; default first preparation looks back 90 days and
includes relevant upcoming meetings to the workshop date.

Produce `customer-context.json` and an evidence log with stable source IDs,
dates, visibility and cited facts. Keep statements, assessments and open
questions distinct. Validate the pack. If no transcript is available, state
that the hypothesis rests on secondary evidence and ask the owner what is
missing. Review the customer-rendered log separately; raw context is not its
customer export.

## Write a testable hypothesis

Use [Blueprint](skills/frontier-blueprint.md) to seed from context, then author
journey stages, personas, agent roles and workflows. A seed is scaffolding:
fill `_todo` from evidence or named gaps. Choose deterministic workflow
steps wherever rules suffice, and bounded agent reasoning only where needed.

For every MVP candidate, collect the trigger canvas, workflow, seven
declarations, intended outcome and approval seam. State who holds each write
connection and who reviews consequential changes. Score use cases with
reasons rather than treating matrix position as approval.

The four parts support the discussion:

- **Vision:** mission, organisation, journeys, use cases and MVP PRD scope.
- **Design:** agents, proposed identity, architecture and readiness; requested
  UX and ontology are additional views.
- **Build:** roadmap and planning board, not an executing factory.
- **Workshops:** evidenced attendees, discovery, risks and sources.

Build and inspect HTML, reports, projected JSON and identity products.
Resolve errors; explain deliberate warnings. The initial names/colours remain
proposals. [Value Case](skills/frontier-value-case.md) can add sourced benefit
ranges and owned assumptions; absent supported costs must not become zero
costs or net-return claims.

## Prepare and facilitate the workshop

Build a separate customer-audience set before presentation. Review the actual
exported files, not just visible pages; projection is not sharing clearance.
Prepare an agenda focused on mission, journey pain, MVP choice, canvases,
architecture, risks and next actions. Put the questions with greatest impact
on scope/value first and identify who can answer each.

During the session, capture corrections and explicit confirmed/adjusted/
rejected verdicts. Review PRD scope before architecture choices; assign risk
owners and mitigations. Attendee contributions require source and transcript
time evidence. Export feedback at the end of each block and before closing
the session: browser working state is not a changed canonical source.

## Consolidate without losing identity

Use the exact normalised Blueprint shown in the workshop and its feedback
export. Add transcript evidence through Discovery, merge through Blueprint
and rebuild as a new version. Preserve canonical requirement IDs and risk
source bindings, including retired-ID history. Unknown IDs or another
Blueprint's feedback are problems to resolve, not successful updates.

Record the workshop summary: agreed MVPs, rejected options, decisions, owners
and next actions. Set `meta.status=validated` only after actual customer scope
confirmation. A status field alone is neither approval nor financial readiness.
Carry unanswered questions into design with their impact and accountable role.

## Complete design and identity review

[Solution Design](skills/frontier-solution-design.md) scaffolds the PRD,
architecture, ADRs and applicable readiness Markdown from the same canonical
model. Replace gaps with cited evidence or owned open decisions. Verify
dated provider claims, declared writes, environments, access and evaluation
criteria. Definition of Ready is met or its missing items are assigned;
document production does not authorise execution.

[Agent Identity](skills/frontier-agent-identity.md) reviews brand evidence,
PO meaning/tokens, shortened names, prefix, journey colours and environments.
Rebuild names/icons rather than editing generated files. Record actual
validator/test results and the customer's naming decisions separately.

For the architecture session, send IT preparation items with owners and due
stages in advance; the method suggests about ten working days. Resolve
engineering control-plane decision D-01, landing zone and ADR choices.
Recorded readiness and Plan CSV still require receiving-team review.

## Extend only on an explicit request

| Request | Next action and required review |
|---|---|
| Process ontology/data products | [Process](skills/frontier-process.md): confirm objects, keys, source routes and mappings; local files do not create Fabric items |
| Role/scenario UX | [User Experience](skills/frontier-user-experience.md): recommend relevant surfaces, obtain actual selection, inspect a fresh offline simulation and reports |
| Full reviewed starter-repository ZIP | [Factory](skills/frontier-agent-factory.md): acquire/pin compatible source and preserve reviewed originals; no automatic invocation after a PRD |
| Engagement workspace plan/check | [Workspace](skills/frontier-workspace.md): obtain explicit listing/identity/dates/hashes and complete permissions/pages; review six internal files and the whole separate private record |

Workspace may propose one shared engagement identifier across project folders,
collaboration workspace, personal Cowork project and private engine record.
These four places are not interchangeable; internal outcome twins are project
outputs, not the private engine room. Preserve existing names/topology and
README files. Conditional host hand-off requires actual available authorised
capabilities and access review, not forced renaming or an assumed creation API.
`plan-only` does not replace Step 7 save receipts, audience projection or
customer content/sharing review.

Core work needs none of these extensions. FinOps operations are unavailable
in the shipped inventory; name budget gaps and their owners without starting
cost work. Any build, release, tenant action or external sharing is a separate
human decision, not a consequence of completing this method.

**Back:** [Wiki](README.md). **Next:** [understand data boundaries](architecture-data.md)
or [try Caldova UX and identity](ux-identity.md).
