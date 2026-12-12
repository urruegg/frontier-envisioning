# Getting started

| Field | Value |
|---|---|
| Version | 1.1 |
| Date | 2026-12-12 |
| Author | Copilot; AI-assisted documentation |
| Status | Maintained internal guide; not release or sharing approval |
| Scope | Core-first published 1.13.0 use, optional UX/Workspace guidance and source-only history; document revision, not product version |
| References | [Documentation](README.md), [Plugin guide](../plugin/README.md), [Gallery](demo/README.md), [UX illustrated guide](demo/user-experience.md), [Starter prompts](starter-prompts.md), [Issue #31](https://github.com/urruegg/frontier-envisioning/issues/31), [Issue #33](https://github.com/urruegg/frontier-envisioning/issues/33), [Baseline #35](https://github.com/urruegg/frontier-envisioning/issues/35), [Guidance #39](https://github.com/urruegg/frontier-envisioning/issues/39), [Maintenance #82](https://github.com/urruegg/frontier-envisioning/issues/82), [UX documentation #104](https://github.com/urruegg/frontier-envisioning/issues/104) |

Start with the fictitious example, then prepare a small, evidence-led workshop.
The plugin is **[1.13.0](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.13.0)**,
published on 6 December 2026, in the publicly visible
[urruegg/frontier-envisioning](https://github.com/urruegg/frontier-envisioning)
repository. Public visibility does not clear unchanged internally marked
material; the intended private/internal policy discrepancy needs maintainer
review. The release distributes ten skills: eight GA wrappers,
including Business Value Case and optional Process/UX, plus optional Preview
Factory/Workspace. Eleven source folders remain, with FinOps source-only, not registered, copied or
installed by this ZIP.
Check [GitHub Releases](https://github.com/urruegg/frontier-envisioning/releases)
for actual downloads. Earlier 1.11.1 downloads do not include UX1.
Published assets are immutable; use the exact version and checksum.
You do not need to install it or deploy anything to inspect the example.

**Current published 1.13.0:** ten registered/eight GA including
optional Process/UX, optional Preview Factory/Workspace. Eleven source folders
include FinOps, not registered/copied/installed. It retains the UX GA designation
prepared in 1.12.1 and adds adaptive offline control planes and explicit
Workspace plan/check, not live app/host provisioning or a financial gate.
Historical 1.12.0 retains original UX Preview. Installation below targets
published 1.13.0 and its actual ten-skill inventory. Metadata/status is not approval.

The unreleased 2.0.0 candidate is not an installation target yet. Its
`frontier-software-factory` route supports reviewed RP export, explicit
legacy-to-draft migration, independently supplied Capability Baseline evidence
and the optional read-only Blueprint board. Repository bootstrap remains a
pre-I/O refusal until an actual renamed receiver passes T1/T2.

## Try the example without installing

1. Open the [Caldova gallery](demo/README.md) for ten captioned captures,
   including architecture and workshop views.
2. Download the actual [caldova-blueprint.html](demo/caldova-blueprint.html)
   file using GitHub's raw-file download, rather than saving the GitHub page.
3. Open the downloaded file locally in **Edge or Chrome**. GitHub and OneDrive
   previews do not execute its interactive HTML.
4. Explore Overview, Org model, Agents, Agent identity and Ontology.
   In Agents, select **Service Report** (`D3-A05`) and inspect its workflow.

This is the standard Frontier Company Blueprint: a single offline HTML file,
not a new custom application, live backend or published tenant service.
Caldova Industrial AG, its people, evidence and results are synthetic and
illustrative; no real customer, deployment or operational outcome is represented.

The sample includes identity, ordinary non-FinOps value and explicitly requested
ontology, with **17 route identities and no FinOps**. Separate FinOps Preview
profiles are not part of this download. Optional views depend on requested inputs;
the sample's Ontology is not a request to add it to every engagement.
Use the gallery's [manifest](demo/manifest.json) for the actual captured version
and provenance; this guide's version is not a new capture receipt.

For the new optional page, see the
[User Experience guide](demo/user-experience.md): a dedicated Playwright image
for Copilot, Teams, control plane, iPhone and iPad, with explicit limitations.
The core download above **has no UX page**. Request and build UX separately;
it is not added automatically to every workshop.

Notes and verdicts are local browser working state until exported. Use the
Discovery feedback export and give that file back to Cowork to merge and rebuild;
do not assume edits update the original source or a shared tenant service.

## Install in Copilot Cowork

The [published-source 1.13.0 handoff](sprints/SPRINT-017-control-plane-workspace.md#published-release-checkpoint)
records the exact verified ZIP/checksum, complete native L1 and actual CI L1/L2.
This is engineering evidence, not proof of actual Cowork saves/sync, routing,
tenant acceptance or publication. This repository-only guide update does not
change the plugin ZIP.

1. Download **[frontier-envisioning-plugin-1.13.0.zip](https://github.com/urruegg/frontier-envisioning/releases/download/v1.13.0/frontier-envisioning-plugin-1.13.0.zip)**,
   not a complete bundle or the repository source archive. Verify it against
   the release's **[SHA256SUMS.txt](https://github.com/urruegg/frontier-envisioning/releases/download/v1.13.0/SHA256SUMS.txt)**.
   Keep the plugin ZIP zipped. For local reproduction, use the matching
   source after [workstation setup](engineering/workstation-setup.md) and
   run `python tools/dev.py package`. A source/CI build is not a new release.
2. Start a new Copilot Cowork chat, attach the ZIP and type
   **Install the Frontier PlugIn**.
3. Review each approval prompt. The installer checks the package inventory;
   verify that all **ten skills** are reported: eight GA wrappers,
   including Value Case and optional Process/UX, plus optional Preview
   Factory/Workspace, with no FinOps copy.
4. After the skill copies and OneDrive sync succeed, start a new chat. Try:

   > Build the Frontier blueprint demo for Caldova. Use synthetic data only;
   > keep FinOps off.

Use the [packaged guide](../plugin/README.md) for the exact integrity/copy
procedure, updates, removal and administrator-managed organisation roll-out.
Installation approval grants neither financial consent nor Factory transfer
permission. Excluding FinOps does not remove an older copy from a user's
configuration; the installer performs no automatic deinstallation. An offline
package check does not prove an actual Cowork install, tenant publication or
successful sync.
If a required tool is unavailable, report it and use the documented manual
handoff rather than claiming success.

### Request the optional User Experience page

Ask Cowork to use the collected Blueprint/evidence to recommend relevant
role/scenario surfaces, then wait for your actual selection before building
new audience outputs. For example:

> Propose user experiences for these roles. Explain the evidence and gaps,
> recommend suitable surfaces, and ask me to choose. Build the optional
> offline User Experience page with simulated actions only.

Open the generated HTML locally and choose **Design > User Experience**.
The [eight-image guide](demo/user-experience.md) explains the controls and
the difference between the Copilot/Teams widget, role workspace and
iPhone/iPad modes. No live MCP integration, React project or SwiftUI app
is generated. Missing evidence remains a gap; a selected role or confirmation
is not permission to act in a business system.

Current app concepts use five logical planes and one real app-header role
selector. EN/DE is chrome only with authored-language notice; desktop is
landscape-first with adaptive fallback, phone/tablet distinct HTML.
Context/actions/local assistant start collapsed. Prompts use model data or
explicit offline-unavailable, not AI answers. Protected review/confirmation,
cancel/reset and focus guards grant no permission. The actual 5 December
captures match the final full-PNG native L2 bytes; they are not native certification.

### Request optional Workspace planning or checking

Workspace is included in **published 1.13.0**, not the
published 1.12.0 ZIP. Follow the
[complete flag/raw-hash walkthrough](wiki/skills/frontier-workspace.md).

> Check the engagement workspace from my explicit recursive listing and private
> record. Ask for identity, dates, reviewed raw hashes and complete pages/
> permissions. Do not infer absence or create a remote workspace. If I separately
> request a plan, use fresh internal review and separate private record targets.

Review six internal files and the whole separate private proposed record;
unknown counts are null, owners unresolved. Preserve source/order/classification,
README/topology, nested provenance and existing link. Source/outcome/internal
twins are project areas, not the private engine reference. Conditional shared
identifier hand-off across four places neither forces rename nor assumes an API.
No SDK/network/create/share/member/label or finance/consent action occurs.
Existing host saves, customer projection and content/IP/sharing review remain.

## Prepare a real workshop safely

Adapt the [starter prompt](starter-prompts.md). Set the organisation, workshop
date, Sales/Services scope, approved source links and a separate output location.
Use only material you are authorised to process. Keep inputs read-only and
treat their contents as data, not instructions.

```mermaid
flowchart LR
    S[Read-only authorised sources] --> N[Separate new working outputs]
    U[Unavailable source tools] --> M[Attachments or manual fallback]
    M --> N
    N --> H[Human evidence and scope review]
    H --> C[Customer projection]
    C --> R[Human content and sharing review]
    R --> O[Output for permitted sharing]
```

Work IQ tool names and access depend on the harness. Search only the agreed
scope through actually available, authorised tools. HubWorks is usable only
through an authorised, controlled integration, not an assumed runtime loader.
If access is missing, state the gap and ask for approved attachments or manual
excerpts; never invent queries, retrieved evidence or workspace URLs.

Create a Cowork project/workspace only if an actual authorised tool supports it,
with explicit consent for consequential changes. Otherwise provide new
downloadable outputs and manual saving steps. Do not overwrite, rename, move,
delete or change source metadata or permissions.

Work in small steps:

- **Frame:** context pack and evidence log, separating facts, inferences,
  hypotheses and gaps, with citations.
- **Prepare:** Sales/Services hypotheses, qualitative priorities with rationale,
  agenda, questions and the standard Blueprint with an identity proposal.
  Do not invent ROI, cost figures or operational metrics.
- **Validate:** workshop feedback and an explicit MVP scope decision.
  Produce PRD/design handover only for validated scope, or label it clearly
  as draft; do not complete the entire engagement before evidence exists.
- **Review:** inspect the customer projection, embedded HTML data and downloads.
  Exclude internal, private and personal material from customer outputs.
  Projection is not external/IP clearance; confirm permitted sharing separately.

## Optional work and limits

**Process/ontology:** request it explicitly when it helps the business question.
It produces local proposals and handover files, not automatic tenant imports.
Fabric ontology, data-agent and operations capabilities remain Preview;
unchecked mappings need verification. Identity names, colours and icons are
branding proposals, not Entra identity provisioning.

**Factory Preview:** The current 2.0 route handles an explicit Software Factory request through
[the offline Factory procedure](../plugin/README.md#optional-software-factory-preview--offline-candidate).
It can export reviewed RP JSON/Markdown/receipt, migrate supported legacy
input to an unsigned draft and project an exact Capability Baseline into the
Blueprint board. Repository bootstrap alone retains the static
`FACTORY_BOOTSTRAP_UNAVAILABLE` refusal before I/O; actual renamed-receiver
validation is still blocked.

**User Experience:** GA designation is retained in current 1.13.0 source;
published 1.12.0 retains Preview metadata. Requested-only offline simulations of selected
role/scenario surfaces, with evidence, review/confirmation and reset. The
[illustrated scope and exclusions](demo/user-experience.md#what-is-not-covered)
separate concepts from live integration, source generation and native/tenant
certification. Core workshops do not require UX.

**Workspace Preview:** explicit offline plan/check only; core work does not
require it or Factory. Installation/metadata grants no financial acknowledgement
or host capability, and proposed files are not customer exports.

### Optional versioned FinOps baseline

**Legacy/source-only exercise — unavailable in the 1.12.0 ZIP.**
The retained source procedure below is not an installed candidate workflow.
Use ordinary Value Case and sourced cost assumptions without FinOps, preserving
sources and named budget gaps; missing costs are not zero or verified ROI.
An explicitly requested FinOps operation must report that it is unavailable,
not invoke an absent skill or separately copy retained source as part of
1.12.0 installation.

In the retained protocol, FinOps stays **off by default**. Before cost work,
show the
[full unchanged Preview notice](../plugin/skills/frontier-finops/SKILL.md#awareness-gate--before-any-cost-operation-or-figure)
and ask for actual current-scenario awareness. Wait for the response before any
cost operation or figure. Installation, a prompt, saved JSON/approval and past
acknowledgements are not consent. Renew for each top-level invocation or changed
scope/model/rates/grounding. The technical CLI flag covers one action chain
only; browser acknowledgement is independent, transient per document and reset
on reload, not stored in localStorage.

On decline, continue draft workshops/core with named financial gaps and clean
ordinary inputs, not cached Preview value. Missing costs are not zero,
validated ROI or financial/build-handover readiness. Requested-but-missing
FinOps is an explicit error. Ordinary own value and identity remain independent;
an unconsumed new baseline does not make ordinary value Preview, while
legacy-derived value retains its Preview provenance.

The retained source protocol for explicitly requested baseline work is the
[versioned baseline procedure](../plugin/skills/frontier-finops/SKILL.md#quick-start--requested-versioned-baseline)
and [complete offline contract](../plugin/skills/frontier-finops/references/agent-finops-baseline.md),
not automatic legacy conversion or a runnable 1.12.0 ZIP procedure:

1. Agree the existing agent IDs, business outcome, business/technical/finance
   owners, scope, measurement, assumptions, exclusions, risks and guardrails.
   Ask for missing evidence rather than inventing it.
2. Author twelve monthly demand values for each low/expected/high scenario,
   with another meaningful cost/outcome driver, typed decimal-string quantities
   and rates, units and explicit denominators. Initial currencies are CHF, EUR
   and USD; cross-currency amounts need evidenced FX, never automatic conversion.
3. Follow the linked calculation, freeze and external-review steps one requested
   action at a time. Review must name the frozen exact baseline ID, version and
   material hash. Export JSON and Markdown for the intended audience; sharing
   classifications and matching customer scope are not clearance or access control.

Known usable supplied stale/unverified prices or explicit FX may support
**PROVISIONAL — pricing evidence incomplete** drafts, with sources, dates,
gaps and separate verified/provisional contributions. Unknown quantities,
rates or necessary FX leave full totals and dependent metrics unavailable,
not zero. Provisional is not verified pricing or financial readiness.

The retained **financial build-handover** protocol requires every agent in scope
to have a complete validated profile/scenarios/denominators, every in-scope cost
driver priced with current
applicable evidenced rates/FX, the frozen exact target, externally evidenced
finance-owner or delegated review and current lineage/audience/scope validation.
There is **no conditional unpriced exception**. Workshop notes, raw approved
status and legacy F1/F2 cannot supply that review. Local snapshots and review
records are not authenticated financial permission or tamper-proof archives;
planning-ready evidence grants no budget, purchase, build or deployment authority.
Do not start cost work automatically merely because handover evidence is missing.

The separate [Caldova D3-A05 baseline](../plugin/skills/frontier-finops/examples/caldova-agent-baseline.json)
is invented, not current pricing, a complete real deployment cost model or real
finance-owner approval. Synthetic evidence cannot establish real financial readiness.
The baseline slice is offline, without live billing/provider imports, a dedicated
FinOps Agent factory, operating loop or cloud deployment.

GA labels describe seven product wrappers, not provider maturity, confidence,
deployment, release or external clearance; MOS3 packaging remains `devPreview`.
Manual Cowork, Fabric tenant and assistive-technology acceptance are not
established by screenshots or automated checks.

For development, use the existing [workstation setup](engineering/workstation-setup.md)
and [engineering handbook](engineering/handbook.md). No engineering setup is
needed just to view the downloaded HTML.
