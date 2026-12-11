# Software Factory 2.0.0 intake

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-11 |
| Author | AI assistant; AI-assisted intake from current human decisions and repository documentation |
| Status | Presented design approved for commit/push on 11 December; exact-plan approval/readiness pending; not implemented |
| Scope | Package-first Software Factory hand-over for Frontier Envisioning 2.0.0; epic #119 planning |
| References | [Catalogue](README.md), [Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), [Written design](../specs/2026-12-11-software-factory-2-design.md), [Draft plan](../plans/2026-12-11-software-factory-2-plan.md), [SPRINT-018](../sprints/SPRINT-018-software-factory-2.md), [PRD](../prd.md), [Solution design](../solution-design.md), [Working agreement](../../AGENTS.md), [Engineering method](../engineering/copilot-and-superpowers.md) |

## Problem, evidence and outcome

Reviewed requirements need a stable hand-over unit independent of repository
bootstrap, with explicit business scope, accountable AC coverage and reported
engineering evidence. A display-only rename or non-breaking documentation split
does not address the proposed identity, schema and state changes.

The [documented 1.13.0 baseline](../prd.md#1130-control-plane-and-workspace-candidate)
has ten registered skills, optional Preview Factory/Workspace, source-only FinOps
and offline UX. Its [Factory contract](../prd.md#factory-requirements-and-acceptance)
hands over a starter-repository ZIP, not application code.
The proposed default is instead one Requirements Package per Domain plus
declared hand-over scope, containing Feature candidates. An explicitly requested
full starter-repository bootstrap embeds the same packages.

## Actual 11 December decisions and their limits

| Decision | Recorded scope |
|---|---|
| Release target | Human-selected 2.0.0 explicitly supersedes 1.14.0; no publication date or release permission. |
| Canonical names | Packaged skill and receiving template both `frontier-software-factory`; display Software Factory hand-over; optional Preview unless separately promoted. |
| Cardinality | One `RP-YYYY-nnn` per Domain and hand-over scope, not per Feature; immutable revisions and supersession. |
| Sections 1-3 | Human approved conversational boundaries, package/baseline contracts and method/compatibility design on 11 December. |
| Section 4 / written review | Initially unavailable; superseded at 11:28:44 +01:00 by the explicit request quoted below, approving the presented design for commit/push. |
| Current authorisation | Publish the anonymised design and prepare subagent-driven implementation. Exact-plan approval and real readiness remain prerequisites to delegated code work. |
| Distribution | Generic Caldova-only product/planning records may be committed/pushed; underlying internal inputs, real engagements and unrelated material are excluded. |

Actual 11 December request:

> okay commit and push, afterwards please start with sub agent driven implementation

Revision 0.3 records this approval and real epic tracking without changing the
product requirements. It is not approval of a not-yet-written exact plan, formal
GitHub self-approval or evidence that a protected label changed.

`@urruegg` is accountable for repository decisions. Actual engagement owner roles,
business sign-off, sharing review and delivery evidence cannot be invented.
No underlying transcript or customer document has been verified for this intake.
No private source content, names, quotations or engagement paths are imported.
Synthetic examples are not consent or actual recorded sign-off.

## Adopted direction and alternatives

- Package-first hand-over separates envisioning evidence/scope/AC from receiver
  Triage, specification refinement and implementation planning.
- Domain is business scope; Subsystem is a proposed owned one-repository boundary;
  Tech Stack is orthogonal and may remain unknown to confirm.
- One naming profile supplies identity configuration and generic English SDLC
  vocabulary. Phases are records, not agents or permission.
- Exactly one PRIMARY accountable WP covers each in-scope AC; contributors remain
  possible. A separate evidence-bound baseline supplies read-only engineering state.
- Explicit migration preserves original inputs/history without inheriting sign-off.
  Bootstrap requires a newly acquired compatible pin, not a stale/main fallback.
- Superseded/mismatched revisions cannot supply current engineering status.
  Merely dated reports show as-of with freshness not assessed; no default TTL
  or new configurable policy machinery is introduced.
- Business review binds an exact revision/material inventory. Final export digests
  belong in a separate external receipt; neither inventory nor receipt hashes itself.
  Baseline/source hashes prove consistency, not authenticated authorship.

The full adopted/adapted [P1-P11 review map](../specs/2026-12-11-software-factory-2-design.md#p1-p11-adoption-and-acceptance)
and testable acceptance are in the written draft. A repository-first-only output,
display-only rename, phase-persona authority and notes-as-production-status are
not the selected design. FinOps exclusion and offline UX/Workspace remain.
Exact draft field names remain proposed until written review; these precision
clarifications do not imply further human approval.

## Exact next gates

[Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119) exists.
Detailed implementation planning and bounded issue/sprint preparation may proceed;
the completed plan needs explicit approval and a ready real issue before delegated
implementation.
Receiving-template rename/contract/pin coordination and actual delivery/host
evidence remain unresolved. Existing linked packages are precedents, not new approval.
The [publication discrepancy](../README.md#using-the-plugin) does not clear inputs.
The explicit commit/push instruction covers these anonymised product records,
not the underlying source or a change to repository visibility/settings.

The documentation subagent ran no commands. On 11 December the parent ran
`python tools/dev.py docs --strict`: 0 errors, without verifying external issues
or approval. The required `python tools/dev.py check` passed template drift,
repository rules, documentation and neutrality, but ended with three pytest
collection errors because an unrelated system `tools` package shadowed this
repository; Ruff/ESLint were unavailable. An isolated interpreter removed that
shadowing, but its product-baseline unittest run showed errors/failure and was
stopped without final totals rather than widening this design task. No full L1
pass or product-code fix is claimed.
