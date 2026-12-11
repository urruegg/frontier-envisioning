# Software Factory 2.0.0 intake

| Field | Value |
|---|---|
| Version | 0.4 |
| Date | 2026-12-11 |
| Author | AI assistant; AI-assisted intake from current human decisions and repository documentation |
| Status | Draft C0 0.4 explicitly unapproved; historical plan 0.3 approved; G0/G1 open; not implemented |
| Scope | Package-first Software Factory hand-over for Frontier Envisioning 2.0.0; epic #119 planning |
| References | [Catalogue](README.md), [Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119), [Issue #121](https://github.com/urruegg/frontier-envisioning/issues/121), [Current C0 design 0.4 draft](../specs/2026-12-11-software-factory-2-design.md), [Current plan 0.4 draft; plan 0.3 historically approved](../plans/2026-12-11-software-factory-2-plan.md), [SPRINT-018](../sprints/SPRINT-018-software-factory-2.md), [PR #128](https://github.com/urruegg/frontier-envisioning/pull/128), [PRD](../prd.md), [Solution design](../solution-design.md), [Working agreement](../../AGENTS.md), [Engineering method](../engineering/copilot-and-superpowers.md) |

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
| Current authorisation | Human-merged PR #128 at `a7fa56e` and the proceed request approve historical exact plan 0.3 only. Current C0 draft 0.4 is explicitly unapproved and blocked before code pending human approval of the exact two full-file SHA256 values. |
| Distribution | Generic Caldova-only product/planning records may be committed/pushed; underlying internal inputs, real engagements and unrelated material are excluded. |

Actual 11 December request:

> okay commit and push, afterwards please start with sub agent driven implementation

Revision 0.3 recorded that publication approval and real epic tracking without
changing the product requirements. Revision 0.4 records proposed C0 selections, not C0 closure. Neither constitutes formal GitHub approval,
evidence of a protected label, receiver availability, release or deployment.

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
Exact contract fields are proposed in the unapproved appendix in spec 0.4.
Later implementation details may proceed only after explicit approval of the
normalised spec/Task0 file pair.

## Exact next gates

[Epic #119](https://github.com/urruegg/frontier-envisioning/issues/119) and
[issue #121](https://github.com/urruegg/frontier-envisioning/issues/121) govern
this work. Historical plan 0.3 is approved; current Task0/C0 and G0/G1 are open.
Task1 and all remaining product implementation stay blocked until explicit
approval of the exact full spec and plan SHA256 values.
Receiving-template rename/contract/pin coordination and actual delivery/host
evidence remain unresolved. Existing linked packages are precedents, not new approval.
The [publication discrepancy](../README.md#using-the-plugin) does not clear inputs.
The explicit commit/push instruction covers these anonymised product records,
not the underlying source or a change to repository visibility/settings.

The documentation subagent ran no commands. The intake's 11 December validation
lines are an older snapshot: `python tools/dev.py docs --strict` returned 0
errors, while the earlier full-gate attempt ended at unrelated `tools`
shadowing and the isolated diagnostic was stopped. Those details do not describe
the latest current head. [SPRINT-018 0.4](../sprints/SPRINT-018-software-factory-2.md#current-evidence-chronology)
is the current readiness/evidence source and records that the current amended C0
head still needs parent validation. C0 remains unapproved and G0/G1 remain open.
