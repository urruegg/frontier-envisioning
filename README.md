# Frontier Envisioning

| Field | Value |
|---|---|
| Version | 0.15 |
| Date | 2026-12-04 |
| Author | Urs Rüegg; Copilot AI-assisted maintenance |
| Status | Maintained internal reader guide; not release approval |
| Scope | Using and evaluating the 1.12.0 UX1 candidate; earlier value/customer and release evidence preserved; document revision, not product version |
| References | [Documentation](docs/README.md), [Getting started](docs/getting-started.md), [Plugin guide](plugin/README.md), [Issue #31](https://github.com/urruegg/frontier-envisioning/issues/31), [Issue #33](https://github.com/urruegg/frontier-envisioning/issues/33), [Issue #35](https://github.com/urruegg/frontier-envisioning/issues/35), [Maintenance #82](https://github.com/urruegg/frontier-envisioning/issues/82) |

**Turn scoped business evidence into a Frontier Company Blueprint and a focused workshop.**

Frontier Envisioning is a Copilot Cowork plugin for Microsoft Innovation Hub
solution engineers. It helps frame opportunities across business journeys,
for example Sales and Services, test hypotheses with people and prepare a
validated MVP for design handover.

*Value/customer prose maintenance: AI assistant, AI-assisted, 30 November 2026; original authorship retained.*

*UX1 reader guidance maintenance: AI assistant, AI-assisted, 4 December 2026; original authorship and historical evidence retained.*

**1.12.0 is an unreleased development candidate.** It retains the offline
Envisioning Agent Factory producer for an explicitly requested starter-repository
handover and adds the optional User Experience model and interactive offline
Blueprint page. Nine skills are registered: seven existing GA wrappers,
including Business Value Case and optional Process, plus optional Preview
Factory and UX. Ten source folders remain;
FinOps is source-only, not registered, copied or installed in this Cowork ZIP.
Require full L1/L2 and exact-package evidence for the reviewed candidate;
actual host acceptance is a separate check.
The [historical 1.11.1 checkpoint](docs/solution-design.md#cowork-1111-verification-checkpoint-28-november-2026)
keeps partial native CI and later local fixes separate; full L1/L2, fresh CI,
repeated package proof and rebuilt-ZIP host acceptance were not established by
that note. Historical `7ad10f1` CI does not validate this candidate.
Published **1.11.1** (30 November 2026), **1.11.0** (27 November 2026)
and earlier **1.10.0** evidence are unchanged. Check
[GitHub Releases](https://github.com/urruegg/frontier-envisioning/releases)
for actual publication and downloads; candidate metadata is not publication.
The repository is publicly visible. That visibility does not clear unchanged
internally marked material or grant customer redistribution or IP permission.
The intended private/internal policy discrepancy still needs maintainer review.
The human reports conditional Caldova-only sharing for this branch, not blanket
classification or external/IP clearance. Genuine customer content stays in the
customer Cowork tenant; raw internal reports remain local.
Maintainer: [@urruegg](https://github.com/urruegg) · [Maintainer profile (LinkedIn)](https://www.linkedin.com/in/urs-ruegg/).

## See it, try it, use it

1. **See the outcome:** [Caldova gallery and offline HTML](docs/demo/README.md).
   Caldova Industrial AG is fictitious; the example is synthetic and not deployed.
2. **Try the HTML without installing:** [download and open it locally](docs/getting-started.md#try-the-example-without-installing).
   GitHub and OneDrive previews do not execute the interactive HTML.
3. **Use it in Cowork:** follow [getting started](docs/getting-started.md), then
   adapt a [starter prompt](docs/starter-prompts.md).

**New in 1.12.0:** [User Experience illustrated guide](docs/demo/user-experience.md)
has a dedicated Playwright image for **Copilot, Teams, control plane, iPhone
and iPad**, plus what changed and what is not covered.
These are offline simulations, not live integrations or app source generators.
The curated core demo/gallery default is unchanged. Explicitly request
[role-based user experiences](plugin/README.md#optional-user-experience-preview--offline-blueprint-page);
the procedure needs an authored model and actual surface selection, not an
automatic extra page on every demo.

[![Caldova Blueprint Overview showing the proposed mission, Frontier phases and illustrative business outcomes](docs/images/caldova/overview.png)](docs/demo/README.md)

*Overview preview — proposed mission, Frontier phases and illustrative business
outcomes, not operational results.
The [ten-capture gallery](docs/demo/README.md) also shows Org model, Agents,
Agent identity, Target architecture, requested Ontology and workshop views.*

## What you get

| Output | Purpose |
|---|---|
| Context pack and evidence log | Cited facts, inferences, hypotheses and gaps from scoped, authorised sources |
| Frontier Company Blueprint | One offline HTML file across Vision, Design, Build and Workshops; not a new custom app or published tenant service |
| Workshop preparation and feedback | Agenda, questions, scope decisions and exported feedback for the next version |
| Agent identity proposal | Names, colours, icons and identity cards; branding, not Entra identity provisioning |
| Value and design handover | Ordinary value evidence and assumptions; PRD, solution design, ADRs and IT readiness once MVP scope is validated, or clearly labelled drafts |
| Optional Envisioning Agent Factory Preview | Offline producer: full pinned starter-repository ZIP with reviewed ordinary files, preserved IDs and explicit intake gaps; local/reference-receiver checks completed, real-host health pending |
| Optional User Experience Preview | Evidence-linked role/scenario model and selected interactive offline Blueprint page: Copilot/Teams task simulations, role control-plane workspace and iPhone/iPad native-style modes; no runnable app sources |

### Candidate skill inventory

The 1.12.0 candidate registers **nine skills in the same plugin**: seven existing
GA wrappers and optional Preview Factory and UX. UX1 is governed by the
[approved foundation specification](docs/specs/2026-12-03-user-experience-foundation-design.md)
and [approved plan](docs/plans/2026-12-03-user-experience-foundation-plan.md)
for [#100](https://github.com/urruegg/frontier-envisioning/issues/100);
the human approvals occurred on 3 December 2026. Earlier package acceptance
does not certify the next rebuilt ZIP or the later generators in
[#99](https://github.com/urruegg/frontier-envisioning/issues/99).
FinOps source and regression tests remain outside this distribution; see the
[release boundary](plugin/README.md#finops-not-included-in-1110).

| Skill | Availability and purpose |
|---|---|
| `frontier-envisioning` | GA — engagement orchestration |
| `frontier-context-discovery` | GA — scoped context and evidence |
| `frontier-blueprint` | GA — interactive blueprint and workshops, with requested optional views |
| `frontier-solution-design` | GA — PRD, design, ADRs and readiness |
| `frontier-agent-identity` | GA — proposed branding and identity kit |
| `frontier-value-case` | GA — ordinary value evidence and assumptions |
| `frontier-process` | GA — optional process/ontology proposals |
| `frontier-agent-factory` | Registered optional Preview candidate — Envisioning Agent Factory |
| `frontier-user-experience` | Registered optional Preview — evidence-linked UX model and selected offline page |

```mermaid
flowchart LR
    E[Scoped evidence] --> H[Business hypotheses]
    H --> B[Blueprint and workshop]
    B --> F[Feedback and scope decision]
    F --> D[Validated MVP design handover]
    D -->|Explicit starter-repository request only| R[Optional offline Factory Preview handover]
    F --> H
    H -->|On request| O[Process and ontology proposal]
    O --> B
    H -->|Explicit UX request only| U[Optional offline UX model and page]
    U --> B
    B -->|Unavailable FinOps request| N[Clear error: FinOps is not bundled]
    B --> G[Ordinary value and sourced cost assumptions with explicit budget gaps]
    G --> F
```

## Install the plugin

**The 1.12.0 download is not yet published.** Published 1.11.0 is a different,
immutable package; the [release listing](https://github.com/urruegg/frontier-envisioning/releases)
does not make the new candidate available.
For pre-publication testing, use a maintainer-provided candidate, build from
the approved checked-out 1.12.0 source after
[workstation setup](docs/engineering/workstation-setup.md) with
`python tools/dev.py package`, or obtain the plugin ZIP from a matching
successful CI run's `build-<commit>` artefact if retained. The source-build
output is `dist/frontier-envisioning-plugin-1.12.0.zip`.
Upload only the exact verified `frontier-envisioning-plugin-1.12.0.zip` to
Cowork, not the complete bundle or the outer CI artefact ZIP. After human publication, select the exact
1.12.0 release rather than a generic latest download.

Earlier local package/installer/receiver checks and reviewed CI are
recorded in the [plugin guide](plugin/README.md#engineering-evidence-and-remaining-checks).
This guide maintenance changes package bytes: the maintainer must regenerate
and verify the new ZIP before testing or publication. Earlier package hashes
are not proof of that ZIP. Keep the ZIP zipped.
In a new Copilot Cowork chat, attach it and type
**Install the Frontier PlugIn**. Review the installation approval prompts.
Start a new chat after sync. See the [packaged guide](plugin/README.md) for
integrity checks, updates, removal and administrator-managed roll-out.
These instructions are not evidence of an actual Cowork installation.

## Know the boundaries

- **Independent optional extensions:** ordinary core, value, identity,
  blueprint, design and process work does not require Factory, UX or FinOps.
  Factory is only for an explicit starter-repository/ZIP/handover request,
  not a new default after a PRD or an automatic cost operation.
- **Factory is source handover, not a business runtime.** The offline producer
  preserves a compatible full foundation and reviewed inputs; it creates no
  SDK, application, tenant loader, remote repository or deployed resource.
  Read the [candidate procedure and input limitation](plugin/README.md#optional-agent-factory-preview--offline-candidate).
  Actual Cowork discovery, installation, acquisition and export are not performed.
- **UX is an offline design preview, not an app generator.** When selected
  valid data survives, its page appears in Design after Agent identity and
  before Target architecture. Inspect actual role/scenario/surface controls,
  evidence, gaps and permission/host qualifiers; review → separate confirmation
  → local simulated result does not execute business actions. Role selectors
  and design flags prove no permissions, ownership, approval or tenant state.
  Teams stays Preview with a separate bridge, not Studio-to-Teams widget
  publication. "Premium" means work/enterprise Microsoft 365 Copilot, not
  consumer licensing assurance. UX2 MCP/chat, UX3 React and UX4 SwiftUI source
  projects remain later slices; no SDKs are installed into Cowork.
  See the [UX procedure](plugin/skills/frontier-user-experience/SKILL.md).
- **Fresh UX outputs, separate sharing review.** Build from the original
  canonical Blueprint plus external authored UX, or an applied embedded-UX
  Blueprint alone, never both. New output destinations are required.
  All-withheld customer UX is a privacy result, not a complete showcase:
  no UX page/model sidecar, retained-only reporting and unavailable original
  extent, not zero. Absent unrequested UX preserves core; malformed or
  missing requested capability fails. Static diagnostic guidance must not
  expose private values/paths. Partial publication has no success receipt:
  inspect and retain the new directory, then choose another; no delete,
  force, overwrite or rollback. Review actual customer outputs before
  permitted sharing; selection/projection is not clearance.
- **FinOps is not included in this finite 1.12.0 distribution.** The retained
  [distribution boundary](plugin/README.md#finops-not-included-in-1110)
  excludes FinOps cost modelling, Copilot Credits and FinOps-derived validation.
  Ordinary benefit-only calculation succeeds with explicit cost gaps. Annual
  benefit ranges are before costs; discounted benefits are present value of
  benefits, not NPV. Unsupported build/run costs, NPV, budget NPV, ROI, payback
  and break-even stay unavailable (`null`), never zero. Benefit-only sensitivity
  ranks present value of benefits. No agents/no model does not mean free.
  Existing supported cost contracts remain; no new cost-input format is added.
  Excluding FinOps does not remove an older copy from a user's configuration;
  the 1.11.0/1.11.1 installer performs no automatic deinstallation.
- **Financial provenance and refusals remain.** Retained source-compatibility
  rules require complete, priced baselines and exact frozen-target owner review
  for financial build handover; unpriced or synthetic evidence cannot pass.
  The ZIP cannot perform absent owner validation, even with acknowledgement.
  Continue ordinary drafts with named gaps, never claim financial readiness or
  financial/deployment permission.
- **Evidence before confidence.** GA is the maintainer's product designation,
  not provider GA, result confidence, deployment, release or external clearance.
  Fabric ontology/data-agent/operations remain Preview, proposed mappings need
  checking and MOS3 packaging remains `devPreview`.
- **Read-only inputs, reviewed outputs.** Work IQ/tool availability depends on
  the authorised harness. HubWorks requires a controlled, authorised integration;
  it is not a universal runtime loader. Review customer projections, embedded
  data and downloads before any permitted sharing.
- **Customer derivation, not raw working-folder export.** Customer Blueprint
  projection precedes both identity seed and apply, including supplied
  configuration, palette, brand and theme. The complete customer artefact set
  is certified privately before destination copies; raw value/cost/evidence
  inputs remain private. Customer questions need explicit customer visibility
  and safe citations; an uncited question is not a fact. Requested customer
  identity failure is fatal unless kit-free output was explicitly selected.
  Native publication limitations and incomplete-output handling are in the
  [packaged data-handling guide](plugin/README.md#data-handling): unsupported
  publication refuses; later I/O failure may leave safe partial targets with
  no success receipt. Preserve them for inspection and choose a new target,
  never guess ownership and delete files.

## Engineering and records

Use the [documentation catalogue](docs/README.md) for engineering guides and
historical evidence, [workstation setup](docs/engineering/workstation-setup.md)
for dependencies, and [AGENTS.md](AGENTS.md) and
[CONTRIBUTING.md](CONTRIBUTING.md) for repository work.
[Requirements](docs/prd.md) and [solution design](docs/solution-design.md)
remain authoritative. [Gallery maintenance](docs/demo/README.md#regenerate-and-check)
explains sample regeneration and CI drift checks.

## Licence

MIT, see [LICENSE](LICENSE). Copyright (c) 2026 Urs Rüegg. Microsoft product icons are trademarks of Microsoft and are used under Microsoft's icon terms; see [plugin/THIRD-PARTY-NOTICES.md](plugin/THIRD-PARTY-NOTICES.md).
