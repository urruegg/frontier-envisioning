# User Experience: current offline control planes

| Field | Value |
|---|---|
| Version | 0.5 |
| Date | 2026-12-06 |
| Author | Copilot; AI-assisted documentation from the implemented UX1 scope and actual Playwright captures |
| Status | Maintained published 1.13.0 offline guide; verified full-PNG source captures, not host approval |
| Scope | Five dedicated offline surfaces plus three actual compact/actions/role captures; document revision, not product version |
| References | [Documentation](../README.md), [Core gallery](README.md), [Getting started](../getting-started.md), [UX skill](../../plugin/skills/frontier-user-experience/SKILL.md), [UX1 specification](../specs/2026-12-03-user-experience-foundation-design.md), [Plan](../plans/2026-12-03-user-experience-foundation-plan.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md), [Documentation #104](https://github.com/urruegg/frontier-envisioning/issues/104), [Merged implementation #103](https://github.com/urruegg/frontier-envisioning/pull/103) |

Show people how a proposed agent-assisted task could feel **before building
the application**. The optional `frontier-user-experience` skill adds a
**User Experience** page to the existing offline Blueprint when requested.
It uses the collected roles, scenarios, evidence and gaps to recommend
appropriate surfaces, then shows the surfaces the user actually selects.

The eight images below are real unretouched Playwright captures of reviewed
HTML: five dedicated surfaces plus compact navigation, actions and role/language.
**Caldova Industrial AG and all business evidence are synthetic.** The images
show design concepts, not Microsoft/Apple host sessions or deployed apps.

## What GA means here

The maintainer requested **GA for the delivered offline UX1 skill**.
The designation was prepared in 1.12.1 and retained by 1.12.2.
Current **[1.13.0 is published](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.13.0)**, ten registered/eight GA including
optional Process/UX, with optional Preview Factory/Workspace. FinOps is the
eleventh source folder, not registered/copied/installed.
Published 1.12.0 remains a normal release with its original
UX Preview metadata and immutable package bytes.

GA does not add a live integration, runnable source project, business action,
permission grant or native/tenant certification. Teams still has its own
Preview host qualifier. Metadata/status/harness does not prove permission,
approval, deployment or a native loader.

## What changed

- **A ninth registered skill in 1.12.0:** seven existing GA wrappers plus
  optional Preview Factory and UX. The 1.12.1 candidate promotes only UX to
  GA; FinOps is still not shipped.
- **A requested-only Design page:** after Agent identity and before Target
  architecture. The [core gallery/download](README.md) stays unchanged and
  does **not** contain the UX page.
- **Role and scenario lenses:** inspect the recommendation, participating
  agents, evidence, design gaps, permission requirements and dated host guidance.
- **Selected surface previews:** compact chat widgets, a separate role
  workspace and distinct phone/tablet layouts, rather than one generic screen.
- **Safe local interaction:** inspect a brief, review a change proposal,
  separately confirm or cancel, and see an explicitly **simulated outcome**.
  Reset and lens changes clear that local review state.
- **Audience-aware outputs:** customer projection can withhold restricted UX.
  If all selected UX is withheld, there is no UX page; this is not a complete
  showcase or a claim that the source contained no scenarios.
- **Current control-plane shell:** five logical planes, one real app-header
  role selector, accessible compact navigation and initially collapsed context/
  actions/local assistant. EN/DE is chrome only with an authored-language
  notice; facts, evidence and KPIs are not translated or invented.
- **Adaptive HTML:** desktop landscape-first with fallback; phone main-first
  cards/sheets and tablet sidebar/split/inspector are distinct compositions.
  Local prompts are model-backed or offline-unavailable, not AI answers.

*Current guide maintenance: AI assistant, AI-assisted, 5 December 2026;
original authorship and published evidence retained.*

### 1. Microsoft 365 Copilot: a compact MCP App concept

![Caldova Microsoft 365 Copilot conversation concept with a compact MCP App simulation, buying-channel recommendation, named agents and two review actions](../images/user-experience/m365-copilot.png)

The purchase requester reviews a proposed buying channel in the conversation.
The task-focused widget keeps the recommendation and two primary actions
together; longer review can expand without putting full-app navigation in chat.

**Boundary:** this is HTML illustrating an MCP App experience for
work/enterprise Microsoft 365 Copilot. It is not a live Copilot client, MCP
server, licence entitlement or verified tenant integration. No Adaptive Card
is used as a fallback.

### 2. Microsoft Teams: a separate Preview widget concept

![Caldova Teams conversation concept with a visibly labelled Preview MCP widget, a buying-channel recommendation and an expanded-review control](../images/user-experience/teams-preview.png)

The same business task appears in a Teams conversation with its own visible
**Preview** qualifier. Evidence and review remain close to the task.

**Boundary:** the future integration path is the separate Teams SDK
MCP-generated HTML-widget bridge. Copilot integration does not automatically
provide that bridge. The dated guidance does not establish a supported
Copilot Studio-to-Teams MCP Apps publication path or real tenant availability.

### 3. Fluent-aligned role control plane

![Caldova Fluent-aligned control-plane concept with a role work queue, scenario recommendation, supporting evidence and a human-review pane](../images/user-experience/react-control-plane.png)

The five planes are full header, left navigation, source-led main, contextual
right actions/assistant and full footer. Header/footer span the app, with the
one real role selector in its header. The right plane starts collapsed; evidence
stays primary even while it is closed. Desktop is landscape-first with adaptive
disclosure, not forced orientation or five squeezed columns.

![Caldova desktop control plane with named compact navigation and collapsed contextual actions](../images/user-experience/control-plane-compact.png)

Compact navigation retains accessible names, focus and hover/focus tooltips;
it is not an icon-only Fluent Nav mode.

![Caldova desktop control plane with the user-opened contextual actions and local assistant](../images/user-experience/control-plane-actions.png)

The local assistant opens only on user action. Recommendation/evidence/gap
prompts use authored model data; free questions return explicit offline-
unavailable, not fabricated LLM answers. Prompt updates preserve main reading
position and create no history, network or consent store.

![Caldova Sales role in the iPhone HTML presentation with DE chrome and authored-language notice](../images/user-experience/control-plane-role.png)

This actual **1024 × 2892 Sales/iPhone/DE** capture demonstrates role/language
state, not a fabricated React-role scenario. EN/DE affects chrome/notices only;
business content remains in its authored language.

**Boundary:** this is a Fluent UI React-aligned design target rendered in the
offline HTML. It is not a running React application and produces no React
source project, connector, authentication flow or production action endpoint.

### 4. iPhone: a compact native-style task

![Caldova iPhone native-style HTML concept with a compact work queue, meeting-brief recommendation, named agents and an inspect action](../images/user-experience/ios-iphone.png)

The sales role reviews a proposed meeting brief using main-first vertical cards,
compact navigation and contextual sheets. This actual **390 × 4159** capture
is a phone HTML composition, not a desktop screenshot with a phone frame.
It demonstrates an inspect-only scenario, not a confirmed business change.

**Boundary:** the phone frame is a native-style HTML concept targeting
SwiftUI patterns. It is not Swift/SwiftUI execution, an iPhone simulator run,
device testing, an Xcode project or an installable iOS app.

### 5. iPad: a distinct split-view workspace

![Caldova iPad native-style HTML concept with a split-view work queue beside the selected meeting brief, recommendation and inspect action](../images/user-experience/ios-ipad.png)

The same role and brief use adaptive sidebar/content/detail with an optional
inspector at usable width. This **1024 × 2162** tablet HTML capture is distinct
from the phone; portrait/compact windows use progressive disclosure.

**Boundary:** this remains an HTML simulation. It does not generate an iPad
app, certify native accessibility or prove Apple platform/device acceptance.

## What is not covered

| Not included in UX1 | What that means |
|---|---|
| Live Copilot, Teams or MCP integration | No MCP server, SDK bridge, API call, agent invocation or connected business system is generated or executed. |
| React or SwiftUI source generation | The control-plane and native-style screens are design concepts, not runnable starter projects. UX2-UX4 remain later slices of [#99](https://github.com/urruegg/frontier-envisioning/issues/99). |
| Real business actions | Review/confirmation produces only local simulation. There is no write-back, actual approval or audit record in a business system. |
| Identity and permission provisioning | A role selector is a demo lens, not sign-in, RBAC, Entra provisioning, consent or a permission grant. |
| Actual service responses | Loading, empty, error and denied modes are explicitly synthetic fixtures, not observed production behaviour. |
| Native or tenant certification | Browser tests do not establish iOS-device, Xcode, Cowork-installation, licence or tenant-policy acceptance. |
| Automatic sharing clearance | Customer projection and public repository visibility do not grant external/IP clearance. Review the actual projected artefacts separately. |
| FinOps operations | FinOps is not installed by this ZIP. Ordinary value work remains separate; missing costs are not zero. |

The generated HTML stays offline. There are no new network/tool calls or
persisted business approvals. The UI offers simulation choices; it does not
silently replace unavailable host capabilities with Adaptive Cards.

Review uses a connected role/scenario/surface/device token and the global
open-drawer guard. Close mobile context/navigation before protected review;
keep one modal, focus trap/return, Escape, separate confirmation and cancel.
Collapse/dismiss cancels pending context with no change; reset/lens changes
clear review/results/prompts. Detached/stale/closed/double activation cannot
produce a result. Selection and local confirmation grant no permission.

Public shell sources read on **5 December 2026**:
[Fluent Drawer](https://fluent2.microsoft.design/components/web/react/core/drawer/usage),
[Fluent Nav](https://fluent2.microsoft.design/components/web/react/core/nav/usage),
[Apple Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
and [Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars).
They do not refresh **3 December** MCP/Teams host guidance in the
[method](../../plugin/skills/frontier-user-experience/references/user-experience-method.md).
Teams Preview and Studio-to-Teams limitations remain unchanged.

## Request and review your own experience

After following [installation](../getting-started.md#install-in-copilot-cowork),
adapt this request in Cowork:

> Using the collected Blueprint and evidence, propose user experiences for
> the relevant roles and scenarios. Recommend only suitable surfaces and
> explain the trade-offs and gaps. Ask me to select the surfaces before
> building the optional offline User Experience page. Keep all actions
> simulated; do not generate or deploy MCP, React or SwiftUI applications.

For a demonstration, explicitly request synthetic Caldova data. For real
work, use only authorised evidence; never copy private reference examples.
The [skill procedure](../../plugin/skills/frontier-user-experience/SKILL.md)
defines the original Blueprint/model inputs, fresh output destinations and
customer projection. A stored example selection is not the user's consent.

Open the generated HTML locally and choose **Design > User Experience**.
Try the role/scenario/surface controls, expand a chat task, inspect evidence,
cancel and confirm a simulated proposal, and reset. Switch iPhone/iPad modes
and try the labelled synthetic error/denied states. No service is contacted.
Review the reports and embedded data separately before permitted sharing.

**Current [1.13.0 was published on 6 December 2026](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.13.0).**
Use the [exact ZIP and checksum](../getting-started.md#install-in-copilot-cowork);
its reviewed-source and release receipts are in
[SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md#published-release-checkpoint).

**Historical [1.12.0 publication, 4 December 2026](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.12.0).**
Use the [exact ZIP and checksum](../getting-started.md#install-in-copilot-cowork).
The
[merged-source build handoff](https://github.com/urruegg/frontier-envisioning/pull/103#issuecomment-7413670196)
records the matching package, full native gate and merged CI results.
UX retains Preview metadata within that immutable historical release; 1.13.0
aligns the maintainer's GA designation. Publication does not turn
these concepts into live integrations or certify native/tenant acceptance.

## Capture provenance and reproduction

These **unmodified full-page light screenshots** were captured on
**5 December 2026**, Playwright **1.64.1**, Chromium **156.0.8078.4**,
from reviewed source **`42fccf0f03e1b9899bce86408b3fae8c04b443e2`** in
the final full-PNG sequential native L2 run.
The generated template SHA256 is
`12d842edeab3959ba731f7961223437d9c8a2e3aa1dbb137c879af4c78ea0b53`.
All eight final native L2 images equal the previously copied focused renderer
R2 captures byte for byte, so no image replacement or editing was needed.
The earlier focused source `8037dbb` is a historical checkpoint. Neither
run is physical-device testing or native/host certification. Fixture:
`plugin/skills/frontier-user-experience/examples/caldova-user-experience.json`.
Route: `/blueprint-user-experience.html#/user-experience`.
The real served page retains its generated Content Security Policy;
tests do not bypass it.

The complete focused module passed **22 DOM and 28 browser tests**, without
retries in the final browser run. Source-qualified measurements cover desktop
planes, 320px reflow, both mobile orientations, actual doubled app/drawer fonts,
at least 44px tested controls, 20 zero-violation axe scans, keyboard/modal/focus,
stale tokens, prompt reading position and retained request/storage/widget guards.
The final source passed full native L1 (1,318 tests/4,740 subtests, 23
qualified skips and 227 DOM tests) followed by all 105 native browser tests;
[CI and exact package evidence](../sprints/SPRINT-017-control-plane-workspace.md#verified-candidate-hand-off)
are recorded separately. Actual browser zoom, screen readers, physical-device
safe areas and older browsers remain manual gaps. Focused counts are not added
to the full-suite totals; no release or tenant acceptance is implied.

| Image | Actual pixels | SHA256 |
|---|---|---|
| `m365-copilot.png` | 1440 × 2215 | `fd40698d2395778d269fa6a7af243fbf8a57a8fb91b323042d641696be4c78ef` |
| `teams-preview.png` | 1440 × 2215 | `3d7c12920758fee13c184f93fab5b3c429edef333e267a1651517db06d081a6e` |
| `react-control-plane.png` | 1440 × 2198 | `9e45888bdb0802821559fd97f54359a6e2355da8d7ba6d316f973ac8151b600f` |
| `ios-iphone.png` | 390 × 4159 | `74ff5e894cc957870e7784b0d81466f324dd93d45d8f8d0c7faadef14dce2786` |
| `ios-ipad.png` | 1024 × 2162 | `1845944e64e680d4090f1a97a023afa32e203771be9c275e88d6fd34c839f489` |
| `control-plane-compact.png` | 1440 × 2198 | `31e274be82c33b1e7da6a18713e272e8c012678717a163b771405fa3f95b2044` |
| `control-plane-actions.png` | 1440 × 2198 | `962dfcfb70664e55dc5036d4129027a5cb9342d52d0a325bacfa2880afc2cd20` |
| `control-plane-role.png` | 1024 × 2892 | `d0b925d5b5867304c929c28947ede29f547b37fa416ae600fe7a529b82567837` |

Maintainers can regenerate all test captures with the existing runner after
[workstation setup](../engineering/workstation-setup.md):

```text
python tools/dev.py site e2e
```

Use an isolated free `SITE_PORT` and `CI=true` to prevent existing-server reuse.
The runner builds a fresh explicit full-PNG UX fixture and its hashed test site;
ordinary `demo`, `site` and `docs-demo` defaults stay core-only.
Parent final full-PNG recapture remains future work. Copy only actual selected
outputs without crop, retouch or substituted branding; update provenance to
that actual run rather than claiming these focused images came from it:

| Test output suffix | Documentation image |
|---|---|
| `ux-m365-copilot-desktop-light-1440.png` | `m365-copilot.png` |
| `ux-teams-desktop-light-1440.png` | `teams-preview.png` |
| `ux-react-control-plane-desktop-light-1440.png` | `react-control-plane.png` |
| `ux1130-renderer-ios-native-iphone-light-390.png` | `ios-iphone.png` |
| `ux1130-renderer-ios-native-ipad-light-1024.png` | `ios-ipad.png` |
| `ux1130-renderer-control-plane-compact-light.png` | `control-plane-compact.png` |
| `ux1130-renderer-control-plane-actions-light.png` | `control-plane-actions.png` |
| `ux1130-renderer-control-plane-role-light.png` | `control-plane-role.png` |

Keep the copy byte-identical to the actual test output and review the images.
Do not add these eight files to the generated ten-capture core manifest or
hand-edit the generated core HTML. Update capture provenance if the product
source, fixture, tool versions or selected settings change.
