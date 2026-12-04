# User Experience: UX1 scope and GA designation

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-04 |
| Author | Copilot; AI-assisted documentation from the implemented UX1 scope and actual Playwright captures |
| Status | Optional GA UX1 designation in the unreleased 1.12.1 candidate; not live-host, publication or sharing approval |
| Scope | Five illustrated offline UX concepts, supported interactions and explicit exclusions; document revision, not product version |
| References | [Documentation](../README.md), [Core gallery](README.md), [Getting started](../getting-started.md), [UX skill](../../plugin/skills/frontier-user-experience/SKILL.md), [UX1 specification](../specs/2026-12-03-user-experience-foundation-design.md), [Plan](../plans/2026-12-03-user-experience-foundation-plan.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md), [Documentation #104](https://github.com/urruegg/frontier-envisioning/issues/104), [Merged implementation #103](https://github.com/urruegg/frontier-envisioning/pull/103) |

Show people how a proposed agent-assisted task could feel **before building
the application**. The optional `frontier-user-experience` skill adds a
**User Experience** page to the existing offline Blueprint when requested.
It uses the collected roles, scenarios, evidence and gaps to recommend
appropriate surfaces, then shows the surfaces the user actually selects.

The five images below are separate, real Playwright captures of the
implemented HTML: Copilot, Teams, control plane, iPhone and iPad.
**Caldova Industrial AG and all business evidence are synthetic.** The images
show design concepts, not Microsoft/Apple host sessions or deployed apps.

## What GA means here

The maintainer requested **GA for the delivered offline UX1 skill**.
The next-unused **1.12.1 candidate** expresses that designation coherently;
this version is an explicit preparation assumption, not a published release.
Its distribution has eight GA wrappers including optional UX and optional
Preview Factory. Published 1.12.0 remains a normal release with its original
UX Preview metadata and immutable package bytes.

GA does not add a live integration, runnable source project, business action,
permission grant or native/tenant certification. Teams still has its own
Preview host qualifier. The five refreshed images illustrate the candidate's
GA offline notice; the business interactions and exclusions are unchanged.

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

The role workspace separates the work queue, selected task and evidence/review
pane. It is the place for fuller app navigation and recommendations/actions,
rather than squeezing an entire application inside a chat widget.

**Boundary:** this is a Fluent UI React-aligned design target rendered in the
offline HTML. It is not a running React application and produces no React
source project, connector, authentication flow or production action endpoint.

### 4. iPhone: a compact native-style task

![Caldova iPhone native-style HTML concept with a compact work queue, meeting-brief recommendation, named agents and an inspect action](../images/user-experience/ios-iphone.png)

The sales role reviews a proposed meeting brief in a compact phone-style
task flow. It demonstrates an inspect-only scenario, not a confirmed business
change. Evidence and unresolved mobile requirements remain visible.

**Boundary:** the phone frame is a native-style HTML concept targeting
SwiftUI patterns. It is not Swift/SwiftUI execution, an iPhone simulator run,
device testing, an Xcode project or an installable iOS app.

### 5. iPad: a distinct split-view workspace

![Caldova iPad native-style HTML concept with a split-view work queue beside the selected meeting brief, recommendation and inspect action](../images/user-experience/ios-ipad.png)

The same role and brief use an iPad-style split layout: the work queue stays
beside the selected task. This is a dedicated tablet presentation, not merely
the phone frame stretched wider.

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

**[1.12.0 was published on 4 December 2026](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.12.0).**
Use the [exact ZIP and checksum](../getting-started.md#install-in-copilot-cowork).
The
[merged-source build handoff](https://github.com/urruegg/frontier-envisioning/pull/103#issuecomment-7413670196)
records the matching package, full native gate and merged CI results.
UX retains Preview metadata within that immutable release; the next candidate
aligns the maintainer's GA designation. Publication does not turn
these concepts into live integrations or certify native/tenant acceptance.

## Capture provenance and reproduction

These are **unmodified full-page screenshots**, captured on 4 December 2026
with Playwright **1.64.1** and Chromium **156.0.8078.4**. Each dedicated image
uses the light theme and a **1440 x 900 browser viewport**; full-page image
height is larger. The iPhone/iPad images show HTML device concepts in that
desktop viewport, not physical-device captures.

Product source: the unreleased **1.12.1 GA candidate** under
[#106](https://github.com/urruegg/frontier-envisioning/issues/106), based on
the unchanged UX1 functional scope and human-merged documentation `a84ba4a`.
The generated candidate template used for these captures has SHA-256
`23d9abfa7d932fa6ad2023bb00bab7680c1de219ade0882f1b64740fb0af17e2`.
The work package/PR records the final reviewed source and package hash. Fixture:
`plugin/skills/frontier-user-experience/examples/caldova-user-experience.json`.
Route: `/blueprint-user-experience.html#/user-experience`.
The real served page retains its generated Content Security Policy;
tests do not bypass it.

The two existing [Playwright tests](../../tests/e2e/user-experience.spec.mjs)
passed without retries. They cover all five surface/device cases in light
and dark at 1440px and 320px: 20 screenshot, axe and reflow combinations,
plus keyboard, review/confirmation/reset and no-external-request checks.
Only the five light 1440px images are reproduced here. Automated checks and
selected screenshots are not a complete accessibility audit or proof of
native/host acceptance.

Maintainers can regenerate all test captures with the existing runner after
[workstation setup](../engineering/workstation-setup.md):

```text
python tools/dev.py site e2e
```

Use an isolated free `SITE_PORT` and `CI=true` to prevent existing-server reuse.
The runner builds a fresh explicit full-PNG UX fixture and its hashed test site;
ordinary `demo`, `site` and `docs-demo` defaults stay core-only.
Copy the five matching images from the light UX test's `test-results` folder
without editing their pixels:

| Test output suffix | Documentation image |
|---|---|
| `ux-m365-copilot-desktop-light-1440.png` | `m365-copilot.png` |
| `ux-teams-desktop-light-1440.png` | `teams-preview.png` |
| `ux-react-control-plane-desktop-light-1440.png` | `react-control-plane.png` |
| `ux-ios-native-iphone-light-1440.png` | `ios-iphone.png` |
| `ux-ios-native-ipad-light-1440.png` | `ios-ipad.png` |

Keep the copy byte-identical to the actual test output and review the images.
Do not add these five files to the generated ten-capture core manifest or
hand-edit the generated core HTML. Update capture provenance if the product
source, fixture, tool versions or selected settings change.
