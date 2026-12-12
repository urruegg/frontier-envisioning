# ADR-0033: Package-first Software Factory handover

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-12 |
| Author | AI assistant; AI-assisted rationale |
| Status | Proposed; local implementation/review is not ADR acceptance |
| Scope | Software Factory 2.0.0 Requirements Packages, independent capability evidence and optional receiver bootstrap |
| References | [Catalogue](README.md), [Design](../specs/2026-12-11-software-factory-2-design.md), [Plan](../plans/2026-12-11-software-factory-2-plan.md), [Sprint](../sprints/SPRINT-018-software-factory-2.md), [Previous ADR](0032-offline-agent-factory-handover.md) |

## Context

Frontier Envisioning 1.x treated an explicitly requested full starter
repository as the Factory handover unit. Software Factory 2.0 also needs a
smaller, reviewable boundary: a strict Requirements Package (RP) that can be
exported and projected without a receiving repository. Engineering status must
remain separate from Envisioning decisions, so a workshop note cannot establish
implementation, release or production state.

The approved work packages selected package-first RP contracts, one naming
profile, exact WBS accountability, independent Capability Baseline evidence,
offline RP export/migration and a read-only Blueprint board. Repository
bootstrap remains selected work, but it requires an actual renamed compatible
receiver that is not available in the local evidence.

## Decision

Use reviewed RP files as the default offline handover unit:

1. Keep a strict canonical RP identity, revision, graph, ownership, readiness
   and optional exact business sign-off.
2. Export canonical JSON, deterministic Markdown and an external receipt to
   fresh destinations. Require exact source/profile bindings and per-artefact
   sharing approvals.
3. Migrate supported 1.x intake only through an explicit complete map. Produce a
   new unsigned draft and preserve old lineage without inheriting authority.
4. Report engineering through `frontier-capability-baseline/1.0`, bound to an
   exact RP revision, canonical subsystem/work package source, environment,
   phase and observed evidence.
5. Project the package and independently supplied baseline into a read-only
   Blueprint board. Missing baseline, invalid baseline and historical reports
   are distinct; freshness is not inferred.
6. Keep `frontier-software-factory` optional Preview. It is not a new runtime,
   SDK, application generator, issue creator or tenant loader.
7. Keep repository bootstrap unavailable until T1 supplies a human-renamed
   receiver/pin and T2 executes that actual receiver. No mock, old 1.x fixture
   or main/older fallback qualifies as compatibility.

## Consequences

- Envisioning and engineering evidence can be reviewed as separate, traceable
  inputs.
- A valid package is not approval to implement, release or deploy.
- RP export works independently of a template repository; bootstrap remains
  blocked rather than being simulated.
- The one naming profile prevents route-specific terminology drift across
  identity, RP output and Blueprint projection.
- Local D3 L1/L2 validation is complete; a 2.0.0 release recommendation still
  depends on the blocked T/G4b receiver evidence and human handover decisions.

## Alternatives considered

- **Full-repository ZIP only:** preserves the 1.x foundation boundary but makes
  every review depend on an external receiver.
- **Engineering notes in the Blueprint:** duplicates evidence and lets workshop
  state appear authoritative.
- **Old receiver fixture as 2.0 compatibility:** proves only retained 1.x code,
  not the renamed receiver.
- **Automatic fallback to main or an older template:** hides incompatibility and
  breaks source evidence.

## Status

**Proposed.** C0-C3/N1-N3/A1-A2/P1-P3/B1-B2/R1-R2/D1-D2 are complete in the
local reviewed branch, and local D3 L1/L2 validation passed. T1/T2, draft PR
handover and human merge remain before full 2.0.0 completion. No merge,
independent ADR acceptance, release or deployment follows from this record.
