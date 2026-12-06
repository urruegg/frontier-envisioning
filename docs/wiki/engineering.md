# Engineer and verify the documentation pipeline

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-06 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained engineering guide; exact reviewed-head evidence recorded separately |
| Scope | Existing development tooling, sanctioned generation and scope-qualified quality/release handoffs |
| References | [Wiki](README.md), [Working agreement](../../AGENTS.md), [Handbook](../engineering/handbook.md), [Testing strategy](../engineering/testing-strategy.md), [Release evidence guidance](../engineering/release-evidence-adoption.md) |

Produce evidence for the reviewed source and exact output bytes, not a
general “tests passed” statement. Use the existing development/CI loop: this wiki
adds no dependency setup, execution permission or alternate gate path.

## Use the existing toolchain

Plugin scripts are offline, deterministic **Python 3.11+ standard library**.
Repository development uses the existing Python lint/test tools and Node
DOM/browser tooling. Consult [workstation setup](../engineering/workstation-setup.md)
for the sanctioned environment; do not install new dependencies into Cowork
or execute an acquired Factory template to export it.

All commands below run from the **repository root**, not an installed skill
directory. Confirm the issue's approved scope, source revision and available
runtime before execution. Use customer-neutral Caldova
fixtures, not genuine customer material or private paths.

## Change sources, generate outputs

| Change | Existing generation path | Review |
|---|---|---|
| Blueprint renderer source | `python tools/dev.py template` | Generated template equals `src/renderer/` assembly |
| Package/install inventory | `python tools/dev.py package` | Source/package inventory, hashes, version and recursive skill budgets |
| Local package and demo | `python tools/dev.py package demo` | Actual artefacts and reports; default remains core-only |
| Tracked core documentation gallery | `python tools/dev.py docs-demo` | Generated HTML/manifest/images; no hand edits |
| Tracked skill reference | `python tools/skill_brandkit.py --check` | Reproduce all source/licence/asset bytes without rewriting them |
| Separate skill-reference preview | `python tools/skill_brandkit.py --out build/wiki-reference-preview` | New destination only; inspect all ten current SVG/PNG pairs and provenance |

Do not hand-edit the generated Blueprint template, installer inventory or
rendered HTML/images. Do not blanket-modify packaged Markdown/frontmatter
or identity-template inputs. A reader-document task does not authorise
renderer, infrastructure, workflow, control or release-record changes.

## Distinguish RED/GREEN from document review

Code/checker changes need a real failing test, a bounded implementation and
actual passing output. Prose needs completeness/routing/source review and
header, link, catalogue and traceability validation. Do not describe a prose
review as executable RED/GREEN.

For #108, actual RED/GREEN and final reviewed-head evidence are recorded in
[SPRINT-016](../sprints/SPRINT-016-wiki-skill-brandkit.md). Previous-head
counts or an unchanged-product baseline are not new-feature acceptance.
The separate brandkit catalogue/assets must really exist before their links
can pass; no stub images or fabricated validation receipts.

For #110, [SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md)
records reviewed Workspace/renderer units and reference evidence. Parent
observed three focused Task 16 selectors with four genuine RED failures:
two absent paired H3s, current inventory-test expectation nine versus actual
ten manifest entries, and the missing Workspace wiki page. The count assertion
failed before the AGENTS names comparison.
That initial prose worker did not execute the post-edit checks. The parent
subsequently passed full native L1 and all 105 browser tests at `42fccf0`;
all eight full-PNG captures match the tracked PNG bytes. The
[published-source checkpoint](../sprints/SPRINT-017-control-plane-workspace.md#published-release-checkpoint)
records human merge and 1.13.0 publication. Earlier 22 DOM/28 browser and
72 finite-reference results are component evidence, not additive suite totals.

## Run and report each gate

```powershell
python tools/dev.py doctor
python tools/dev.py docs --strict
python tools/dev.py precommit
python tools/dev.py check
python tools/dev.py site e2e
```

| Check | Evidence and limits |
|---|---|
| Strict docs | Eligible six-field metadata, local links, direct-child catalogues and sprint traceability; not live approvals or permissions |
| L0 `precommit` | Drift, lint, repository contracts and neutrality |
| L1 `check` | L0, unit/pipeline/self-tests, package/demo/reproduction and DOM checks |
| L2 `site e2e` | Existing Playwright site/browser behaviour, screenshots and relevant accessibility checks |

For an unqualified full L1 pass, `check` must end **ALL GATES PASSED**.
A local release-evidence cache miss can instead end **LOCAL CHECKS COMPLETED;
published-release verification NOT PERFORMED**; report that limitation, not
a pass. CI/fresh evidence and local/offline modes are distinct.
Use an isolated free site port and the existing CI test mode where prescribed;
do not reuse a stale served page or bypass CSP. Browser automation does not
replace manual accessibility, native-device, Cowork or tenant acceptance.
Record command, source revision, environment, exit/result, skips and exact
artefact evidence. Never substitute a previous-head count.

## Prove version and package boundaries

A sanctioned source-version bump precedes the first approved plugin change:
`python tools/dev.py bump X.Y.Z` updates version carriers. The approved #108
predecessor performed **1.12.2**; approved #110 already performed **1.13.0**.
Do not repeat a bump to evade a failure. Document revisions are unrelated
to plugin versions.

Verify the rebuilt ZIP against source bytes, repeat
build determinism, exact manifest/install inventory and extracted-package
preflight. The 1.13.0 package must contain ten skills/eight GA, optional Process/UX,
optional Preview Factory/Workspace, no FinOps and no wiki/reference assets inside the plugin
budget. Read-only preflight uses the actual extracted root, never repository
fallback imports; [installation](installation.md) describes staging and
installed equality separately.

Raster evidence requires actual input/asset parity before a specifically
named candidate profile. For #108, the 205-input/223-historical-asset
measurement is recorded in the sprint. Do not alter old hashes/pins or rename an
unknown future version into a recognised profile. Published 1.12.0 and earlier
assets remain immutable. Current 1.13.0 canonical raster handling preserves
old hashes and the Identity producer; native alpha-zero RGB differences are
qualified byte variance, not visual normalisation or permission to rewrite history.
The separate [#102 diagnosis](https://github.com/urruegg/frontier-envisioning/issues/102#issuecomment-7454640810)
shows that Windows Python 3.14 zlib-ng changes embedded PNG compression bytes,
not pixels. A pixel match is not a historical catalogue byte-reproduction pass;
use the verified classic-zlib environment pending an approved remedy.

## Maintain the native Wiki mirror

These `docs/wiki/` pages are canonical. For an approved maintenance task,
prepare reviewed Home/page, sidebar and footer content from an exact source
commit; adapt internal Wiki targets and pin repository/image links. Validate
complete page coverage, anchors and decoded images before the maintainer
publishes. Verify the actual remote commit and rendered pages afterwards.
Repository edits and successful checks alone do not prove the native Wiki
updated. Do not initialise repositories, change settings or bypass a rejected
default-branch push through another Git/API/UI route.

## Handoff to humans, not around guardrails

The maintainer reviews the exact head and passing checks, records sign-off,
merges and performs release/deployment actions through the established
process. The [release evidence guidance](../engineering/release-evidence-adoption.md)
owns current workflow usage; this wiki is not a tag-first, settings or
permission workaround. Deployment is separate from plugin publication and
unnecessary for local inspection.

[#8](https://github.com/urruegg/frontier-envisioning/issues/8) is recorded
closed; closure does not prove protected legacy session-start routing was
reconciled. Report the observed routing mismatch to the human; never edit
hooks or assume migrated routing. Proposed ADRs remain Proposed until actual
acceptance. Public repository visibility does not clear internally marked
material.

**Back:** [Wiki](README.md). **Next:** [diagnose a failed gate](troubleshooting.md).
**Authority:** [PRD](../prd.md), [solution design](../solution-design.md),
[engineering ADRs](../adr/README.md).
