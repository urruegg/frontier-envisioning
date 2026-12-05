# Frontier Value Case

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; estimates are not budget approval |
| Scope | GA ordinary CHF benefits, owned assumptions, supported cost availability and feedback |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-value-case/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Explain what the MVP might be worth, which assumptions drive that range and
which missing costs prevent net-return claims.

![Neutral rising-data reference tile illustrating evidence-led value ranges for Frontier Value Case](../../brandkit/assets/frontier-value-case.png)

[SVG reference](../../brandkit/assets/frontier-value-case.svg).
Native icon: `DataTrending`; documentation glyph: `data-trending`.
GA, not optional; reference images are documentation assets.

## Purpose and routing

Use “Build the Caldova MVP value case” or “Update value assumptions from
workshop feedback”. This owns ordinary benefits and sourced assumptions, not
process ontology, CRM deal cases or provider cost operations.
Route ontology to [Process](frontier-process.md), HTML to
[Blueprint](frontier-blueprint.md) and PRD/design to
[Solution Design](frontier-solution-design.md).
FinOps is explicitly source-only, unregistered/uninstalled and unavailable;
it is not required for ordinary Value Case work.

## Inputs

- **Required:** reviewed normalised `frontier-blueprint/1.0`, selected use cases
  and an authored [`frontier-value/1.0`](../../../plugin/skills/frontier-value-case/references/value-method.md)
  model. Obtain the Blueprint through its real seed/author/build steps.
- **Required for figures:** sourced or explicitly hypothetical owned ranges
  for volumes, before/after time, loaded rates, realisation and other lever
  inputs. Each assumption has ID, unit, low/base/high, source/confidence,
  owner, status and workshop question.
- **Optional:** supported existing cost inputs, prior ordinary value model
  and actual matching workshop feedback. No new ordinary cost-input format
  or FinOps dependency is introduced.

Collect evidence through authorised Discovery rather than inventing numbers.
The [Caldova value example](../../../plugin/skills/frontier-value-case/examples/caldova-value.json)
is synthetic, not current pricing or measured results.

## Steps and commands

1. From the **repository root**, seed after obtaining the reviewed Blueprint:

   ```powershell
   python plugin/skills/frontier-value-case/scripts/seed_value.py --blueprint working/frontier/caldova/blueprint.normalized.json --out working/frontier/caldova/value.json
   ```

2. Author/review levers and assumption ranges. Empty volume/time stays “to
   collect”; seeded loaded rate/horizon/discount defaults are hypotheses, not
   customer evidence. Keep cash, realised capacity and risk reduction separate.
   Review sourced ordinary costs and missing coverage with the budget owner.
3. Calculate/apply through the existing Blueprint wrapper into a fresh set:

   ```powershell
   python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/blueprint.normalized.json --value working/frontier/caldova/value.json --out-dir working/frontier/caldova/value-build --audience customer --report working/frontier/caldova/value-build/report.json
   ```

4. Inspect `inputs_needed`, `cost_basis`, missing reasons, ranges and sensitivity.
   Review HTML, report and projected products before permitted sharing.
5. After an actual matching workshop export, apply ordinary verdicts:

   ```powershell
   python plugin/skills/frontier-value-case/scripts/merge_value_feedback.py --value working/frontier/caldova/value.json --feedback working/frontier/caldova/workshop-feedback.json
   ```

   This updates the authored model/changelog; review the changes and rebuild
   to recalculate. Preserve a prior copy before this in-place operation.

Installed usage runs from `frontier-value-case` with `scripts/…` and
`../frontier-blueprint/scripts/build_with_identity.py`; supply actual absolute
local files/destinations. No financial acknowledgement is required for this
ordinary, non-FinOps chain.

## Outputs

Value model and calculated/applied views in Blueprint use cases, assumption
register, benefit ranges, sensitivity and explicit missing inputs/cost reasons.
`cost_basis` is unavailable, incomplete or complete under the supported
contract, not an approval label.
Without complete supported costs, build/run cost, NPV, budget NPV, ROI,
payback and break-even are `null`, not zero. Discounted benefits are **present
value of benefits**, not NPV; benefit-only sensitivity ranks that metric.
Evidenced zero cost is different from missing cost; ROI at zero PV cost is undefined.

## Caldova example

For a synthetic report process, hypothesise 1,000 reports a year, six minutes
before versus two after, CHF 90 loaded hourly rate and 50% realisation.
Illustrative capacity value is CHF 3,000 a year before costs; author plausible
ranges and a process-owner question for each driver before calculation.
It is not cash unless a named spend actually stops. Without supported build/
run costs, do not call CHF 3,000 profit, NPV or ROI.

## Review and failures

V1 checks every MVP value tree, source/assumption labels and sensitivity;
V2 needs actual owner confirmation/adjustment of the five most sensitive
assumptions; baseline measurement remains a separate later gate.
Missing benefit inputs require collection before quoting figures.
Unknown assumption/feedback IDs require version reconciliation.
Forged completeness or cached provenance failures require legitimate source
correction and recalculation, never editing result availability.
Benefit-only success is useful but not budget readiness. Explicit FinOps
requests fail as unavailable; do not install an absent skill or use zero budgets.

## Limits

Aggregate by process/team/agent, never score individual employees. Do not
double-count capacity as cash or mix risk reduction into the budget view.
Ranges, GA designation and technical validation are not prices, authenticated
financial approval, purchase permission or sharing clearance.

**Back:** [Catalogue](README.md). **Next:** [workshop review](../method.md)
or [design with explicit value gaps](frontier-solution-design.md).
