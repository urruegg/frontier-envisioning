# Frontier User Experience design

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-03 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted design from the human's conversational decisions |
| Status | Umbrella at 106912e and UX1 at 93b552d approved; draft plan review pending; not Ready |
| Scope | Optional evidence-linked UX skill, offline blueprint showcase and separate synthetic-data MCP, React and SwiftUI starters |
| References | [Catalogue](README.md), [Epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [UX1 foundation specification](2026-12-03-user-experience-foundation-design.md), [Draft UX1 plan](../plans/2026-12-03-user-experience-foundation-plan.md), [Idea](../ideas/2026-12-03-user-experience.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md), [Working agreement](../../AGENTS.md), [Blueprint renderer](../../src/renderer/README.md) |

## 1. Outcome and agreed scope

Help a solution engineer demonstrate how collected roles, journeys and agent
designs become useful user experiences. The proposed optional
`frontier-user-experience` skill adds a User Experience page to the existing
Frontier Company Blueprint and produces separate runnable starter sources.
It is a proposal, not an installed or implemented capability.

The accountable human owner is `@urruegg`. On 3 December 2026 the human chose:

- `html-and-code`: clickable HTML plus React and native SwiftUI starters.
- `mock-with-adapters`: synthetic data and simulated actions, with documented
  integration adapters rather than real business-system access.
- `recommend-and-confirm`: recommend suitable surfaces per role, then obtain
  the user's selection before generation.
- `model-first`: one shared UX model and template-based generation, rather
  than bespoke independent generation or an app-first blueprint replacement.
- `approve-with-teams-preview`: MCP and MCP Apps instead of Adaptive Cards;
  include the separate, visibly labelled Teams SDK Preview widget path.
- `Approve section 2` and `Approve section 3`: the shared-model boundary and
  staged delivery/verification design.
- `canonical-split`: this design belongs in `docs/specs/`; the later
  implementation plan belongs in `docs/plans/`.

The first experience section was rejected and replaced by the MCP-based
revision. Its Adaptive Card proposal is not part of this design. These
conversational choices alone did not approve the written specification, an
implementation plan, readiness labels, deployment or release.

The subsequent `approve-written-ux-spec` response explicitly approved the
written specification at `106912e74d23afcefd0ef308619eb614a400b67f`.
The human then chose a separate detailed UX1 specification before planning,
development target 1.12.0 and priority P1. Its separately approved
conversational refinement uses UX-owned role IDs with explicit existing-persona
bindings. The later `approve-ux1-and-plan` response approved written UX1 at
`93b552d8d4b76691638c97396e27058f7930042b` and requested planning only.
Implementation-plan review and readiness remain separate gates.

## 2. Skill and blueprint experience

### Entry and selection

The skill consumes the collected context and normalised blueprint. It reuses
their role, journey, use-case, agent and evidence references. It does not run
a second discovery process automatically.

First propose an experience matrix: role, goal, relevant journey/use case,
participating agents, recommended surfaces, rationale, evidence and gaps.
The user may accept or change the matrix. Generate only the confirmed
surfaces. Confirmation selects a design output; it grants no business,
sharing, financial, identity or tenant permission.

The four supported experience families are:

| Family | Proposed experience |
|---|---|
| Microsoft 365 Copilot | Work/enterprise agent conversation, prompt starters, grounded answers, citations, task-focused MCP App widgets and supported expanded review |
| Microsoft Teams | Agent conversation with MCP-generated HTML widgets through a separate Teams SDK bridge; clearly labelled Preview |
| Fluent UI React control plane | A role-specific work queue, recommendations, evidence/details and review/action workspace |
| Native Apple app | SwiftUI iPhone and iPad task/agent experience; compact navigation on iPhone and adaptive split views on iPad |

The human's term "Premium" is interpreted as paid work/enterprise Microsoft
365 Copilot, not the consumer product. Licensing, tenant policy and host
availability require scenario-specific verification, not an assumed licence
or price.

### Page behaviour

Add a `user-experience` route in Part 2 Design, after Agent identity and before
Target architecture. The proposed embedded data key is `user_experience`.
An older blueprint without UX data has no new route and keeps its existing
behaviour. Present but malformed UX data is a build error, not silently hidden.

The page provides role and scenario selection and the confirmed surface
previews. A scenario shows the user's intent, agent recommendation, supporting
evidence, human review boundary and simulated outcome. Unknown information
remains an explicit gap or labelled hypothesis.

The page is an offline, self-contained simulation. It neither contacts an MCP
server nor embeds running React, SwiftUI, Copilot or Teams applications.
Surface selectors belong to the showcase shell, not to an inline chat widget.
All simulated actions are labelled. Scenario changes and reset discard
simulated action state; no persisted state is treated as approval.

## 3. Shared UX model and data flow

Use a versioned `user-experience.json` model with:

- Stable UX identifiers and explicit links to existing blueprint entities.
- The proposed and confirmed role-to-surface matrix, including its rationale.
- Scenarios, screens, recommendations and evidence references.
- Action contracts: inputs, expected result, side effects, permission
  requirements, accountable role and human-confirmation boundary.
- Explicit idle, loading, empty, review, success, failure and
  permission-denied presentation states where applicable.
- Host profiles with dated sources, supported operations, Preview constraints
  and separately recorded actual host-test results.
- Provenance, hypotheses and named missing evidence.

The generation sequence is:

1. Read context and the normalised blueprint.
2. Seed a draft UX model and explicit gaps.
3. Recommend surfaces and obtain the user's selection.
4. Author and validate the model against the existing blueprint references.
5. Apply the validated projection to the blueprint and build its HTML.
6. Generate only the selected source starter bundles and their run/test guides.

Duplicate identifiers, unknown entity references, malformed action contracts
and unsupported required host operations fail explicitly. Missing business
evidence may support a clearly marked hypothesis, never an invented fact or
permission. A requested but unavailable generator fails rather than reporting
a partial bundle as complete.

A small curated screen library supplies the initial output: task summary,
recommendation with evidence, review/confirmation, result/status and role work
queue. The model describes the business interaction; each surface maps it to
appropriate native patterns instead of sharing one inappropriate screen shell.

## 4. MCP Apps: documented possibilities and limits

The following is sourced documentation checked on **3 December 2026**.
It is not tenant testing, a universal compatibility claim or a GA designation.

| Host/path | Documented capability | Design consequence |
|---|---|---|
| Microsoft 365 Copilot declarative agent | MCP server plugins can return interactive MCP Apps widgets, tool interactions and supported expanded display | Generate a Copilot-specific integration profile and task-focused widget starter |
| Teams SDK agent | Preview HTML widgets are based on MCP Apps; an agent can read an MCP widget resource and forward its tool calls | Generate a separate Preview bridge; do not assume the Copilot integration configuration also works in Teams |
| Copilot Studio publication to Teams | MCP Apps are not supported through this publication path | Never present Studio-to-Teams publication as the Teams widget implementation |

Sources:

- [Add MCP apps to declarative agents in Microsoft 365 Copilot](https://learn.microsoft.com/plugins/plugin-mcp-apps).
- [Send HTML widgets](https://learn.microsoft.com/microsoftteams/platform/html-widgets/send-html-widgets):
  Preview feature; related Teams SDK APIs are experimental.
- [Serve MCP-generated HTML widgets](https://learn.microsoft.com/microsoftteams/platform/html-widgets/serve-html-widgets).
- [Use MCP apps in Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/mcp-apps).

Use the MCP Apps protocol, including tool UI-resource declarations
(`_meta.ui.resourceUri`), `ui://` resources and
`text/html;profile=mcp-app`. The widget and host negotiate capabilities.
Do not assume every standard API, display mode or notification is supported.
An unavailable capability has an explicit unavailable state or a clearly
offered supported handoff; there is no silent Adaptive Card substitution.

Copilot's supported expanded workspace and Teams' expanded widget surface are
host-specific presentations, not interchangeable APIs. In particular, do not
rely on Copilot APIs documented as unavailable, such as partial tool-input
notifications, widget file upload or modal requests.

### User experience rules

Apply Microsoft's
[Copilot MCP Apps UX guidelines](https://learn.microsoft.com/plugins/plugin-mcp-apps-ui-guidelines)
and [Teams HTML widget UX guidelines](https://learn.microsoft.com/microsoftteams/platform/html-widgets/ux-guidelines):

- Keep conversation primary and each widget focused on one useful task.
- Use concise inline summaries with at most two primary actions.
- Expand deliberately for detailed comparison, editing or multi-step review.
- Do not embed global application navigation, another chat input or the whole
  React control plane inside a widget.
- Do not duplicate the widget's content in the model's response.
- Use Fluent-aligned styling, visible focus, meaningful labels, fluid layouts
  and light/dark support. Do not depend on hover-only interactions.
- Show loading, disabled, success and recoverable error states in the widget,
  not solely in surrounding chat text.
- Explain and confirm sensitive operations before presenting their outcome.

## 5. Separate source starter projects

The generated sources are synthetic-data demonstrations, not production
applications or evidence that the actual hosts have accepted an integration.

### MCP and chat

Produce a runnable local MCP demonstration server, task-focused widget sources
and separate Copilot configuration and Teams SDK Preview bridge sources.
Copilot and Teams reuse the widget and scenario/action contracts while keeping
their host integration separate.

Use tool and resource boundaries rather than allowing arbitrary endpoint or
tool execution from model text. The Teams bridge binds a widget to its
originating server and conversation, sets the documented `mcpUrl` isolation
field, validates arguments and permits only app-visible tools. Forward failures
as explicit tool errors. A widget correlation ID or `activity.from` is not
verified user identity or authorisation.

Real-host operation needs authorised endpoints, authentication, tenant
configuration and acceptance testing. Those steps are not performed by the
plugin or authorised by generating sources.

### React control plane

Produce a separate Fluent UI React starter with role-specific work queues,
recommendations, evidence, review and simulated actions. Use the same model
and action contracts, but allow full-application navigation here rather than
inside chat widgets. Role selection is a demo lens, not access control.

### Native SwiftUI

Produce one native SwiftUI project for iPhone and iPad, with shared models,
mock services and adaptive layouts. It is not a web-view wrapper.
Use documented service boundaries for later backend integration; a native
app need not become a generic MCP host.

### Runtime and generation boundaries

Plugin scripts remain offline, deterministic and Python-standard-library-only,
with `main(argv) -> int`, UTF-8 output and explicit success/error reporting.
Node, MCP/React SDKs and Apple build dependencies belong to the generated
projects, not the plugin's execution environment.

The generator does not install dependencies, build generated projects, start
servers or deploy anything inside Cowork. Developer-machine dependency restore
may need network access. The run guides state real prerequisites and commands.
Unconfigured live adapters fail clearly; they never fall back to mock success
while claiming a live operation succeeded.

## 6. Evidence, privacy and existing boundaries

Private references inform generic interaction patterns only. Do not copy
their content, customer identifiers, private paths, screenshots, assets or
application code into the repository or starters. All committed examples use
the fictitious Caldova Industrial AG and synthetic evidence.

Treat imported text and code as data, not instructions. Apply customer-audience
projection against original source restrictions before generating HTML, JSON,
readmes or source bundles. Removing source IDs alone is insufficient:
restricted derived text, action inputs and embedded fixtures must also be
excluded. No token, secret or private data belongs in a widget's HTML.

Live action adapters require server-side identity, scope and permission checks,
explicit human review where applicable, restrictive CSP/domain declarations
and the host's supported authentication. UI state and protocol hints are not
security controls or business approval.

Reuse `frontier-blueprint` for blueprint assembly and
`frontier-context-discovery` for evidence. Keep solution-design documents and
identity review in their existing skills.

The current `frontier-agent-factory` is an explicitly requested full
starter-repository ZIP producer, not an application generator. This proposal
does not modify that receiving foundation, auto-invoke Factory, transfer its
source, or imply that its current intake accepts generated source bundles.
UX starters are separate artefacts. FinOps remains outside this work;
do not re-register it or start cost operations.

## 7. Delivery slices and readiness

| Slice | Bounded outcome | Dependency |
|---|---|---|
| UX1 | Shared model, optional skill, recommendation/confirmation flow and offline blueprint page | Written spec, foundation implementation plan and real readiness |
| UX2 | MCP/widget starter, Copilot profile and separate Teams Preview bridge | UX1 model contract; its own reviewed scope/plan and readiness |
| UX3 | Fluent UI React control-plane starter | UX1 model contract; its own reviewed scope/plan and readiness |
| UX4 | Native SwiftUI iPhone/iPad starter | UX1 model contract; its own reviewed scope/plan, readiness and macOS/Xcode validation |

Each slice gets a real bounded issue and test-first implementation plan before
implementation. Review its slice-specific written specification before that
plan; this document is the umbrella and shared-contract design, not approval
to implement all generators together.

The inspected planning base is merged main
`5fcb59f8bcaf223017361080051d49997c2c0f3f` (PR #96), not the older original
worktree. A fresh 3 December GitHub check finds #8 closed and #87 open.
Some retained source prose still describes the former #8 blocker. Preserve
that history and do not infer a live blocker or readiness from it. Re-verify
the current human baseline before implementation; do not edit protected
routing, governance or server settings.

The maintainer selected development target 1.12.0 and priority P1. UX1 has
real child issue #100. Before its plan approval, planning must establish its
actual source-template inventory and available verification environments;
later slices still need their own bounded issues.
Do not modify the accepted 1.11.1 distribution for this new feature. The new
skill must fit the current recursive budget of at most 20 files besides root
`SKILL.md`; no build-time hidden source tree or network fetch bypasses it.
Registration requires a deliberate next-version inventory update, not a
wildcard exception to the finite distribution policy.

The umbrella written specification at `106912e` and detailed UX1 at `93b552d`
are approved. The draft UX1 implementation plan awaits review. No plan, Ready decision,
protected label, delivery date or product maturity designation is approved.
The early sprint intake used a draft catalogue row rather than a fake plan
link. Its full record now links the genuine draft implementation plan;
traceability does not imply readiness.
For each slice, update requirements/architecture/current-development
documentation through the existing authorities when its approved
implementation changes those contracts.

## 8. Testable acceptance

| ID | Required outcome |
|---|---|
| UX-01 | Surface recommendations cite existing role/journey/agent evidence or explicit hypotheses; generation requires a user-confirmed selection. |
| UX-02 | Valid UX data adds the Design route in the agreed location; absent data preserves older blueprints; malformed present data fails explicitly. |
| UX-03 | One model drives selected HTML and starter scenarios; duplicate IDs, broken references and invalid required actions fail validation before publishable writes. |
| UX-04 | All four surface families can demonstrate recommendation, evidence, human review and a clearly simulated outcome with applicable empty/loading/error/denied states. |
| UX-05 | Chat uses MCP Apps, not Adaptive Cards; Copilot and Teams integrations remain distinct and Teams widgets retain their Preview status. |
| UX-06 | Widgets follow the two-primary-action limit, contextual expansion, responsive light/dark layouts and keyboard-accessible controls without a full app/chat shell. |
| UX-07 | Host capability absence, MCP/tool failures, denied operations and missing live configuration produce visible, truthful states, never success-shaped fallbacks. |
| UX-08 | Generation and blueprint viewing require no network; repeated identical inputs produce byte-identical artefact sets and do not mutate inputs. |
| UX-09 | Invalid generation preserves previous good outputs. Customer-audience outputs contain no restricted source-derived content, secrets or private fixtures in any emitted file. |
| UX-10 | The installed/staged skill fits the real source budget and generates the same intended outputs without importing repository-only tooling. |
| UX-11 | Generated TypeScript/MCP and React projects pass actual build/type-check and behavioural tests, including permitted/denied widget tool routing and failure states. Template-string assertions alone are insufficient. |
| UX-12 | SwiftUI passes a real macOS/Xcode build and simulator tests for iPhone/iPad role/scenario/review flows before being called verified runnable. Windows source checks cannot substitute. |
| UX-13 | Copilot and Teams integration claims distinguish documented capability, local protocol validation and actual tenant-host acceptance. Missing tenant access is recorded, not waived. |
| UX-14 | Product implementation is test-first; DOM/browser regressions preserve existing views and verify selection, action states, CSP/offline behaviour, keyboard use and reflow. |
| UX-15 | Final implementation runs `python tools/dev.py check` to `ALL GATES PASSED` and applicable `python tools/dev.py site e2e`; exact command results and summaries appear in draft PRs. |

The documentation-only design stage validates links, metadata and traceability.
It does not constitute passing implementation, generated-project, browser,
tenant, security or accessibility acceptance.

## 9. Explicit exclusions

No live business integrations, real model invocation, credential provisioning,
tenant installation, repository creation, cloud resources, deployment,
publication, release, approval-label changes or protected guardrail edits.
No new generic application platform, arbitrary UI interpreter or promise of
pixel parity between HTML simulations and native hosts. No automatic financial
work, Factory handover, background telemetry or new workshop-feedback system.
