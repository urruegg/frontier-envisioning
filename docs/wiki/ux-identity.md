# Review Caldova identity and requested UX

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-06 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained technical walkthrough; full-PNG source captures verified, not native/host certification |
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

For app surfaces inspect five logical planes: full header with the **one**
real role selector, named navigation, source-led main, initially collapsed
right context/actions/local assistant and full footer. Compact navigation
uses accessible buttons/names/focus/tooltips, not an icon-only Fluent Nav mode.
EN/DE changes chrome only with an authored-language notice; evidence/KPIs
are unchanged. Desktop is landscape-first with adaptive fallback.
Phone main-first cards/sheets and tablet sidebar/split/inspector are distinct
HTML compositions, not running React/SwiftUI.

Local assistant prompts use model data or explicitly say offline-unavailable;
no fabricated AI answer or persistent history. Preserve connected role/device
review tokens, global open-drawer guard, separate confirmation, cancel/reset,
one modal and sheet closure before review. 320px/doubled-font/44px/focus tests
are browser evidence, not manual device/zoom/screen-reader certification.
Public Fluent/Apple shell sources read 5 December do not refresh 3 December
MCP/Teams host facts; Teams Preview/widget limits remain.

## Eight dated simulations

These **unmodified Playwright images were captured on 5 December
2026 from reviewed 1.13.0 source**, as recorded in the
[dedicated guide](../demo/user-experience.md#capture-provenance-and-reproduction).
The original focused `8037dbb` SVG-only checkpoint is historical. All eight
final full-PNG native L2 captures at `42fccf0` equal the tracked image bytes;
the full browser suite passed 105 tests. Neither run is a real host session
or native certification. Exact dimensions/hashes/template are in that guide.

![Synthetic Caldova buying-channel recommendation in a Microsoft 365 Copilot conversation with a compact task widget and two review actions](../images/user-experience/m365-copilot.png)

**5 December 2026 — HTML simulation:** work/enterprise Microsoft 365 Copilot
MCP App concept. The documented declarative-agent MCP Apps host path does
not mean this HTML is a live Copilot client or MCP server.

![Synthetic Caldova buying-channel task in a Teams conversation with an explicitly Preview-labelled widget and expanded review](../images/user-experience/teams-preview.png)

**5 December 2026 — HTML simulation:** Teams' experimental Preview SDK
MCP-generated widget bridge is separate from Microsoft 365 declarative-agent
MCP Apps. This is not a supported Copilot Studio-to-Teams MCP Apps publication
path or evidence of tenant availability.

![Synthetic Caldova role control plane separating the task queue, recommendation, evidence and human-review pane](../images/user-experience/react-control-plane.png)

**5 December 2026 — HTML simulation:** Fluent UI React-aligned control-plane
design target, not a React application or generated React source project.

![Synthetic Caldova desktop control plane with named compact navigation and collapsed context](../images/user-experience/control-plane-compact.png)

**5 December — 1440px HTML:** compact accessible navigation, not native Fluent loading.

![Synthetic Caldova desktop control plane with opened contextual actions and local assistant](../images/user-experience/control-plane-actions.png)

**5 December — 1440px HTML:** user-opened local context; prompts do not execute tools.

![Synthetic Caldova Sales role in iPhone HTML mode with DE chrome and authored-language notice](../images/user-experience/control-plane-role.png)

**5 December — 1024 × 2892 HTML:** actual Sales/iPhone/DE state, not a React-role capture.

![Synthetic Caldova iPhone-style compact meeting-brief task with evidence, named agents and an inspect-only action](../images/user-experience/ios-iphone.png)

**5 December 2026 — 390 × 4159 HTML:** compact iPhone native-style concept,
not SwiftUI execution, an Xcode simulator or a physical-device capture.

![Synthetic Caldova iPad-style split workspace with a work queue beside the selected meeting brief and inspect-only recommendation](../images/user-experience/ios-ipad.png)

**5 December 2026 — 1024 × 2162 HTML:** dedicated iPad split-view concept,
not a stretched phone image, iPad app or native-device acceptance.

## Review the share set, not just the screen

Inspect projected JSON, embedded HTML data, apply/build reports and every
requested identity product. Retain authored originals privately; never send
the whole working folder as the customer set. All-withheld UX is a privacy
outcome, not a complete showcase. Actual source/classification/IP review and
permission to share are separate from successful generation.

Current 1.13.0 retains optional GA offline UX; published 1.12.0 remains original
UX Preview. Product maturity does not certify providers, hosts, native apps
or tenant policy. UX1 generates no MCP/React/SwiftUI app sources, performs no
business write and provisions no identity. Public visibility is not clearance.

**Back:** [Wiki](README.md). **Next:** [UX review/failures](skills/frontier-user-experience.md)
or [engineering evidence](engineering.md).
