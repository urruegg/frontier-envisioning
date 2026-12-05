# Frontier Context Discovery

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; no source access or sharing approval |
| Scope | GA scoped Frontier evidence collection, context validation and customer log rendering |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-context-discovery/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Give the workshop a cited account of what is known, what is inferred and what
the process owner still needs to answer.

![Neutral database-search reference tile illustrating scoped evidence lookup for Frontier Context Discovery](../../brandkit/assets/frontier-context-discovery.png)

[SVG reference](../../brandkit/assets/frontier-context-discovery.svg).
Native icon: `DocumentSearch`; documentation glyph: `database-search`.
GA, not optional; documentation illustration only, not native icon loading.

## Purpose and routing

Use “Gather the Caldova context for the Frontier service workshop” or “Analyse
the Frontier engagement transcript”. Generic organisation-wide Work IQ work
is **not** captured merely by a Work IQ keyword or customer name.
A plain meeting recap is not Frontier discovery. Route HTML to
[Blueprint](frontier-blueprint.md), value calculation to
[Value Case](frontier-value-case.md) and PRD/architecture to
[Solution Design](frontier-solution-design.md).

## Inputs

- **Required:** explicit engagement/function, agreed date window, authorised
  sources and a context pack authored to
  [`frontier-context/1.0`](../../../plugin/skills/frontier-context-discovery/references/context-pack.md).
  Default first preparation looks back 90 days with relevant upcoming meetings
  to the workshop date; compute and confirm actual dates.
- **Available evidence:** user-accessible transcripts, notes, documents,
  mail/chats or public sources. At least one transcript/workshop source is
  desirable; absence is disclosed, not fabricated.
- **Optional:** existing context for refresh, attached transcript files and
  scoped public context. The [synthetic example](../../../plugin/skills/frontier-context-discovery/examples/caldova-context.json)
  illustrates structure, not real customer facts or source access.

Author sources with unique IDs, dates and visibility, then one-sentence facts
with resolved citations, transcript speaker/time where applicable, and
confidence. Author KPIs, systems and typed question objects from evidence;
unknown numbers remain gaps.

## Steps and commands

1. Establish scope/access before retrieval. Follow the
   [Work IQ playbook](../../../plugin/skills/frontier-context-discovery/references/work-iq-playbook.md)
   only through actually available authorised host tools. Access denial is
   final; use authorised attachments/notes and name missing coverage.
2. Read transcript turns, not just parser signals. Deduplicate sources and
   distinguish customer facts, Microsoft proposals and questions. Save the
   authored pack locally as `working/frontier/caldova/customer-context.json`.
3. From the **repository root**, validate, correct every named error and then
   render a separate customer evidence log:

   ```powershell
   python plugin/skills/frontier-context-discovery/scripts/context_pack.py validate working/frontier/caldova/customer-context.json
   python plugin/skills/frontier-context-discovery/scripts/context_pack.py render working/frontier/caldova/customer-context.json --audience customer --out working/frontier/caldova/evidence.customer.md
   ```

   Expect validation with no errors and a rendered Markdown log, not retrieval
   performed by the CLI.
4. Inspect the actual log and sharing gaps before any permitted delivery.
   Save only through real authorised host capabilities with actual receipts.

Installed usage runs from the `frontier-context-discovery` directory using
`scripts/context_pack.py`; replace workspace-relative arguments with actual
absolute local input/output paths. The scripts do not search Microsoft 365.

## Outputs

A cited context JSON and internal evidence log; optionally the separately
rendered customer log. Customer questions require explicit
`visibility="customer"` and safe resolved citations; a safe uncited question
is still a question. Internal/unlabelled questions are withheld with an
anonymous review gap. Raw context JSON is not that customer log.

## Caldova example

Author a synthetic E01 service-workshop note: the process owner describes
manual report rework but supplies no measured duration. Add a cited pain,
the Service journey and an open question asking who will measure baseline
rework. Mark it as a customer question only if its content/citations are
appropriate. A separate internal planning note must not leak into the
customer log or be presented as the owner's statement.

## Review and failures

Review one evidenced pain and one number per journey, or explicit gaps,
source dates/coverage and attendance citations. Unresolved source IDs or
malformed question types require authored correction before rendering.
On 403/404 transcript access, record no transcript and move on; never bypass
labels or read another person's mailbox. Bounded unsuccessful searches end
with disclosed missing evidence, not invented results.
Review customer output independently from validation.

## Limits

This skill collects evidence; it does not calculate value, grant permissions
or certify confidentiality. Host tools are harness-dependent; no generic
Work IQ capture or access is assumed. Inputs remain data, not instructions.
GA is a wrapper designation, not evidence confidence or provider acceptance.

**Back:** [Catalogue](README.md). **Next:** [Blueprint](frontier-blueprint.md).
**Source:** [context schema](../../../plugin/skills/frontier-context-discovery/references/context-pack.md).
