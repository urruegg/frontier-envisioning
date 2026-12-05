# Review Caldova identity and requested UX

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained technical walkthrough; captures reused, not newly taken |
| Scope | Synthetic customer branding and explicitly requested offline UX1, with dated simulation images |
| References | [Wiki](README.md), [Identity procedure](skills/frontier-agent-identity.md), [UX procedure](skills/frontier-user-experience.md), [Illustrated guide and capture provenance](../demo/user-experience.md), [Skill reference brandkit](../brandkit/README.md) |

Test whether people recognise the proposed agent and understand its review
boundary before building an application. Caldova Industrial AG, its brand,
roles and business evidence are synthetic. This exercise creates local
proposals, not customer approvals, live apps or Entra identities.

## Prerequisites and working locations

Use the existing Python 3.11+ tooling and a local browser. Commands below run
from the **repository root**. In Cowork use the installed
`frontier-agent-identity` or `frontier-user-experience` directory, with the
Blueprint skill as its sibling; see the dedicated pages for path translation.
Do not import repository tools into installed skills.

For UX, first use [Discovery](skills/frontier-context-discovery.md) and
[Blueprint](skills/frontier-blueprint.md) to obtain, author, review and
normalise `working/frontier/caldova/blueprint.normalized.json`. Keep this
original private and without embedded UX. Example paths below describe
inputs you must actually collect or generate; they are not supplied files or
completed run evidence. Choose unused output directories for this exercise.

## Review identity before treating it as a brand

For real work, obtain the customer's brand guide or customer-authored Office
theme, record source evidence, and review colours with the brand owner.
A Microsoft deck about a customer is not their brand authority. Without
brand evidence, proposed Blueprint colours must be disclosed and N-5 stays
open. For this demonstration, inspect the existing synthetic
[identity config](../../plugin/skills/frontier-agent-identity/examples/caldova-agent-identity.json)
and [palette](../../plugin/skills/frontier-agent-identity/examples/caldova-palette.json).
Their source notes and “reviewed” wording are fictional, not actual consent.

Discuss the meaning of PO, area tokens, natural shortened domains, prefix,
journey colours and DEV/TEST/PROD stages (N-1–N-6). For example, compare
Service Report's proposed names across environments; the production name has
no environment suffix, and schema/solution/connection names stay
environment-neutral. Check glyph meaning and at least 4.5:1 contrast.

After reviewing the synthetic proposal, build a fresh kit:

```powershell
python plugin/skills/frontier-agent-identity/scripts/make_kit.py --config plugin/skills/frontier-agent-identity/examples/caldova-agent-identity.json --palette plugin/skills/frontier-agent-identity/examples/caldova-palette.json --out build/wiki-caldova-identity --zip "Caldova - agent identity package v1.0"
```

Expect a kit folder, catalogue, generated documents and a ZIP beside the
folder. Read actual validator/test output; do not infer success from file
creation. Icons include 192px/32px colour and 32px outline variants;
cards are 1200 × 630. Card/visual PNG availability depends on existing
conversion support; SVG remains available, and icons use stdlib rendering.
`make_kit.py` replaces its output folder, so never point it at reviewed work.
Keep names marked proposal until actual process-owner confirmation.

This customer kit is separate from the neutral black/white 192px
[skill-reference illustrations](../brandkit/README.md). Those licensed Fluent
tiles are documentation, not a new Frontier palette, Microsoft product logos
or custom icons loaded by Cowork.

## Request UX, recommend and select

Use an explicit request such as:

> For the collected Caldova roles and scenarios, recommend suitable surfaces
> with evidence, limitations and gaps. Ask me to choose before building the
> offline UX page. Keep every action simulated.

Do not infer this request from an ordinary Blueprint demo. Create a new draft:

```powershell
python plugin/skills/frontier-user-experience/scripts/seed_user_experience.py --blueprint working/frontier/caldova/blueprint.normalized.json --out working/frontier/caldova/user-experience.authored.json
```

Expect a new `status=draft` model with scope/action/permission gaps. It does
not choose surfaces or merge existing work. Author exact journey/persona
bindings and canonical agent/use-case references; preserve stable UX IDs.
For a buying-channel review, distinguish inspecting evidence from proposing
a change, name participating agents and specify confirmation requirements.
For a sales meeting brief, an inspect-only task may be sufficient.

Present relevant recommendations and trade-offs, not all surfaces by default.
Obtain the user's **actual design selection** and record proposed/selected/
declined entries. The fixture's selections are not consent. Keep dated host
profiles and gaps; permission requirements describe prerequisites rather
than granting access.

## Use one UX input source and fresh outputs

Apply the authored model to the original canonical Blueprint:

```powershell
python plugin/skills/frontier-user-experience/scripts/apply_user_experience.py --blueprint working/frontier/caldova/blueprint.normalized.json --model working/frontier/caldova/user-experience.authored.json --out-dir working/frontier/caldova/ux-applied --audience customer
python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/ux-applied/blueprint.json --out-dir working/frontier/caldova/ux-build-from-applied --audience customer --save-normalized working/frontier/caldova/ux-build-from-applied/blueprint.normalized.json --report working/frontier/caldova/ux-build-from-applied/build-report.json
```

Apply writes audience-controlled `blueprint.json`, a retained UX model when
applicable and `report.json`; it writes no HTML. The wrapper then creates HTML,
default proposed identity products and, where UX is present, UX reports/
retained sidecar. Keep the apply report: if it withheld all UX, the applied
Blueprint subsequently renders as core-only.

Alternatively, skip apply and build **original Blueprint + external model**
directly into another new directory:

```powershell
python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/blueprint.normalized.json --user-experience working/frontier/caldova/user-experience.authored.json --out-dir working/frontier/caldova/ux-direct-build --audience customer --save-normalized working/frontier/caldova/ux-direct-build/blueprint.normalized.json --report working/frontier/caldova/ux-direct-build/build-report.json
```

These are alternatives: never provide embedded UX and `--user-experience`
together. Every UX destination must be new for either audience. Reports
describe retained records only. An all-withheld result has no UX block, page
or model sidecar; original extent is unavailable, not zero. Missing/malformed
requested UX is an error, not a successful core-only fallback.
On `PUBLICATION_INCOMPLETE`, preserve and inspect the reserved partial output,
choose a new destination and do not consume it as success.

## Inspect the actual local experience

Open the generated HTML in Edge or Chrome, not a non-executing file preview.
When selected UX survives, choose **Design > User Experience**. Check:

1. Role/scenario/surface lenses show the right evidence and agents; no role
   borrows another role's scenario when its selection is empty.
2. Chat remains primary, with at most two primary inline actions and
   contextual expanded review rather than full-app navigation.
3. Inspect changes no business data. A change proposal goes through review,
   **separate confirmation**, cancel and an explicitly simulated result.
4. Reset and role/scenario/surface/device changes clear prior confirmation
   and results. Loading, empty, error and denied states are labelled synthetic;
   inappropriate change actions are disabled.
5. iPhone compact task navigation and iPad split view remain distinct.
   No live tool/network call or new persisted consent/approval store is implied.

## Five dated simulations

These **unmodified existing Playwright images were captured on 4 December
2026 from the 1.12.1 GA candidate**, as recorded in the
[dedicated guide](../demo/user-experience.md#capture-provenance-and-reproduction).
They illustrate existing UX1 behaviour, not a new 1.12.2 capture, real host
session or native certification.

![Synthetic Caldova buying-channel recommendation in a Microsoft 365 Copilot conversation with a compact task widget and two review actions](../images/user-experience/m365-copilot.png)

**4 December 2026 — HTML simulation:** work/enterprise Microsoft 365 Copilot
MCP App concept. The documented declarative-agent MCP Apps host path does
not mean this HTML is a live Copilot client or MCP server.

![Synthetic Caldova buying-channel task in a Teams conversation with an explicitly Preview-labelled widget and expanded review](../images/user-experience/teams-preview.png)

**4 December 2026 — HTML simulation:** Teams' experimental Preview SDK
MCP-generated widget bridge is separate from Microsoft 365 declarative-agent
MCP Apps. This is not a supported Copilot Studio-to-Teams MCP Apps publication
path or evidence of tenant availability.

![Synthetic Caldova role control plane separating the task queue, recommendation, evidence and human-review pane](../images/user-experience/react-control-plane.png)

**4 December 2026 — HTML simulation:** Fluent UI React-aligned control-plane
design target, not a React application or generated React source project.

![Synthetic Caldova iPhone-style compact meeting-brief task with evidence, named agents and an inspect-only action](../images/user-experience/ios-iphone.png)

**4 December 2026 — HTML simulation:** compact iPhone native-style concept,
not SwiftUI execution, an Xcode simulator or a physical-device capture.

![Synthetic Caldova iPad-style split workspace with a work queue beside the selected meeting brief and inspect-only recommendation](../images/user-experience/ios-ipad.png)

**4 December 2026 — HTML simulation:** dedicated iPad split-view concept,
not a stretched phone image, iPad app or native-device acceptance.

## Review the share set, not just the screen

Inspect projected JSON, embedded HTML data, apply/build reports and every
requested identity product. Retain authored originals privately; never send
the whole working folder as the customer set. All-withheld UX is a privacy
outcome, not a complete showcase. Actual source/classification/IP review and
permission to share are separate from successful generation.

Current 1.12.2 retains optional GA offline UX; published 1.12.0 remains original
UX Preview. Product maturity does not certify providers, hosts, native apps
or tenant policy. UX1 generates no MCP/React/SwiftUI app sources, performs no
business write and provisions no identity. Public visibility is not clearance.

**Back:** [Wiki](README.md). **Next:** [UX review/failures](skills/frontier-user-experience.md)
or [engineering evidence](engineering.md).
