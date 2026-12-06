# CP13 — Offline control-plane UX

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-05 |
| Author | AI assistant; faithful documentation-only formalisation |
| Status | Human written-spec/exact-plan/readiness approved; renderer reviewed, final integration pending |
| Scope | Bounded M slice: existing offline HTML desktop/iPhone/iPad showcase, not app generation |
| References | [Parent #110](https://github.com/urruegg/frontier-envisioning/issues/110), [UX #111](https://github.com/urruegg/frontier-envisioning/issues/111), [Workspace #112](https://github.com/urruegg/frontier-envisioning/issues/112), [Actual design approval](https://github.com/urruegg/frontier-envisioning/issues/110#issuecomment-7437294301), [Idea](../ideas/2026-12-05-control-plane-workspace-1130.md), [Workspace spec](2026-12-05-frontier-workspace-design.md), [Exact plan](../plans/2026-12-05-control-plane-workspace-1130-plan.md), [Sprint](../sprints/SPRINT-017-control-plane-workspace.md), [PRD](../prd.md), [Architecture/B.9](../solution-design.md), [UX1 foundation](2026-12-03-user-experience-foundation-design.md), [UX1 plan](../plans/2026-12-03-user-experience-foundation-plan.md), [GA supplement](2026-12-04-user-experience-ga-design.md), [ADR catalogue](../adr/README.md) |

## 1. Goal, authority and non-goals

**Current qualification, 5 December 2026 (AI-assisted maintenance):**
[SPRINT-017](../sprints/SPRINT-017-control-plane-workspace.md) records actual
14:14:36 +01:00 approval of PR #113 `aeb4098`, this specification and unchanged
plan 0.3 (`f1a0f36b…`). Renderer `8037dbb` has cleared advisory spec then quality
review, with focused 22 DOM/28 browser evidence. Initial approval/readiness/
predecessor statements below describe the planning checkpoint, not current
status. Final whole full-PNG L1/L2, package/CI and human hand-off remain pending;
no release, native/device/tenant or protected-label acceptance is inferred.
Approval is for the PR #113 specification snapshot, not this maintenance revision.

Make existing role/scenario experiences a coherent source-led control plane.
`@urruegg` owns acceptance. The 5 December receipt approves the neutral proposal
SHA256 `c8a8f98a34a9d66ac0ad01b1b7a5aec5b419022ba63d506908bcfb70976b1ce2`
and subagent intent, not this later exact plan, labels or production delegation.
The approved approach fits the existing HTML renderer; host adapters and
runnable React/SwiftUI/provisioning were considered and excluded.

Only `react-control-plane` and `ios-native` receive the logical shared shell.
Copilot/Teams stay compact task-focused MCP App/widget simulations, with current
Teams Preview and dated source qualifiers. No full navigation or nested chat
input enters widgets. No new application runtime, SDK, network/business call,
permission selector, telemetry, translated facts or consent storage.

The supplied verified base is `b397e96dbe8458a5892d497ff05c17aa9c52030b`,
1.12.2 candidate, PR109 still reported open. Stacked feature development is
permitted; human predecessor merge precedes main/release hand-off. Published
1.12.0 remains original UX Preview. Proposed ADRs are rationale, not approvals:
[layout](../adr/0017-repository-layout.md),
[gates](../adr/0018-quality-gates-and-release-reproduction.md),
[versioning](../adr/0019-versioning-and-releases.md).

## 2. User-visible behaviour

### Desktop five planes

1. Full-width app header: appropriate existing UX title/app name, authorised
   current logo input or an explicitly synthetic Caldova/concept mark, EN/DE
   chrome language control and the **one** working `#ux-role` demo selector.
   It uses existing UX role IDs/state. Outside app surfaces the existing
   selector remains in showcase controls; it is never duplicated.
2. Expanded left navigation: scenario destinations from the current role's
   selected work queue, familiar existing renderer icons plus labels.
   Compact rail uses separate accessible buttons, names, visible focus and
   hover/focus tooltips. It is not a claimed icon-only Fluent Nav mode.
3. Main: source-led signals/gaps, recommendation, selected task details and
   evidence, using existing authored contracts/ancestry. Missing metrics are
   explicit gaps, not inferred KPI values or confidence scores.
4. Contextual right actions/assistant: initially collapsed. User opens it via
   actions/assistant control; opening never reviews/confirms automatically.
   Existing action descriptions and model-backed prompt choices are local.
   Any free question gets an explicit offline-unavailable message, not a
   fabricated LLM answer. No history or consent persists.
5. Full-width footer: offline/simulation status, current role/scenario context
   and actual plugin version, not a permission or operational-success badge.

Header/footer span the preview's content box, not merely the centre column.
At usable desktop landscape widths nav/main/actions sit left/centre/right;
the centre has `min-width:0`, wrapping content and independent scrolling when
height is bounded. Responsive disclosure, not forced browser orientation,
tiny text, hidden page overflow or five squeezed columns, handles smaller hosts.
Evidence remains primary content even while the inspector is closed.

### Language and branding

EN/DE affects shell chrome only, including labels/tooltips and offline notices.
Authored role/scenario/action/evidence text stays unchanged, with a visible
“Business content remains in its authored language” notice in both languages.
Language does not translate evidence or imply bilingual business accuracy.
The outer Blueprint/site and compact widgets do not become German applications.
Use existing `meta.logo_data_uri` only through the existing validated/escaped
input path and separate authorised-input review; otherwise show a synthetic
mark. Never copy private screenshots or product logos as application branding.

### iPhone and iPad

The five planes are logical, not five visible mobile columns.

- iPhone: compact wrapping header, main-first vertical cards, compact
  navigation/tab or sheet access, contextual action/assistant sheet and footer.
  Respect safe-area insets; controls are at least 44 CSS px in both dimensions.
  Sheet bodies scroll and keep dismissal/keyboard access reachable.
- iPad: adaptive sidebar/content/detail with optional inspector at sufficient
  width; portrait and compact multitasking windows use progressive disclosure.
  Distinct tablet composition, not a wider phone image.
- Both: 320px reflow, 200% text zoom, portrait/landscape/window resize, light/dark,
  keyboard focus, Escape dismissal, modal focus trap/return and safe keyboard
  behaviour. These are browser-observed HTML concepts, not native certification.

### Protected interaction lifecycle

Retain inspect → review → **separate confirmation** → simulated result,
cancel/reset and synthetic normal/loading/empty/error/denied states.
The existing review token, connected-control check and
`uxReviewActive(review)` global-drawer-open guard are required. Right-plane
action launchers still use `uxReview`/`uxReviewDrawer`; do not move the token
into an unguarded inline confirmation. The global dialog is restyled only
within its UX content where necessary. There is one modal at a time.

For a mobile navigation/context sheet, close that sheet before launching the
protected review dialog; preserve the logical return trigger. Collapse/dismiss
cancels pending context/review explicitly with “local review cancelled; no
change”, never confirms. Role/scenario/surface/device changes clear review,
result, panel context and prompt response; reset also clears local context.
Review token additionally binds role/device. Detached/closed/stale/double
activation cannot create a result. Inspect-only never produces a change.
Language and nav presentation changes do not grant anything.

## 3. Data and affected files

Blueprint remains `frontier-blueprint/1.0`; UX remains
`frontier-user-experience/1.0`. Existing `meta`, roles, scenarios,
recommendations, actions, gaps, surface recommendations and host profiles
represent this slice. No new persisted field is needed. New shell/prompt/nav
presentation state is memory-only. If implementation finds a concrete
unrepresentable field, stop and raise a backward-compatible schema proposal
to the owner; do not silently version or expand the model.

Implementation files, **not changed by this documentation session**:

- `src/renderer/template.js`, `template.css`; regenerate
  `plugin/skills/frontier-blueprint/templates/frontier-blueprint-template.html`
  with `python tools/dev.py template`, never hand-edit.
- Extend `tests/dom/user-experience.test.mjs` and
  `tests/e2e/user-experience.spec.mjs`; retain existing helper files and all
  stale-control, storage, widgets and no-UX cases.
- `plugin/skills/frontier-user-experience/SKILL.md` and
  `references/user-experience-method.md`: current shell and review method.
- Parent updates `docs/demo/user-experience.md`,
  `docs/wiki/ux-identity.md`, `docs/wiki/skills/frontier-user-experience.md`,
  applicable catalogues, PRD/development decision notes, design/B.9,
  `README.md`, `docs/README.md`, `plugin/README.md`, `CHANGELOG.md`.
- Existing generators refresh `docs/demo/caldova-blueprint.html`,
  `docs/demo/manifest.json`, `docs/images/caldova/*.png` for source/version
  drift; current UX images under `docs/images/user-experience/` are copied
  byte-for-byte from actual new browser outputs. No old release evidence edits.

**Version bump: yes.** Shared first `python tools/dev.py bump 1.13.0` precedes
plugin edits; only tests may be new code beforehand. Exact inventory/policies,
licensed ten-skill reference and measured raster profile are shared integration,
defined by the Workspace spec and plan. GA remains the bounded offline UX
designation, not app/tenant/provider support.

## 4. Acceptance and verification

| Label | Testable outcome | Proof |
|---|---|---|
| CP13-01 | Header/footer span full preview; desktop nav/main/right order; collapsed inspector is initial state. | Browser rectangles at 1440px, keyboard toggle and 320px overflow check |
| CP13-02 | Exactly one real `#ux-role` per app surface; stable scenario selection and source-led main/evidence/gaps, no substituted role data or invented metrics. | DOM changed-role/data and empty-role tests |
| CP13-03 | Compact nav has names/tooltips/focus; EN/DE chrome leaves authored text unchanged with notice; authorised-input/synthetic mark only. | DOM and browser keyboard/language/data tests; human brand review |
| CP13-04 | Inspect/review/separate-confirm/cancel/reset preserve connected bounded role/scenario/surface/device token and global drawer guard. | Existing plus app-launcher stale/closed/double-activation regressions |
| CP13-05 | Local assistant opens only after user interaction; replies are model-backed or offline-unavailable; synthetic states disable changes; no new network/storage. | DOM prompt and intercepted request/storage tests |
| CP13-06 | Distinct phone/tablet logical layouts, 320px/text zoom, both orientations/window resize, light/dark, 44px controls, safe/scrollable sheets and focus return. | Browser geometry/axe/keyboard and actual dedicated captures; manual gaps recorded |
| CP13-07 | Copilot/Teams widget behaviour/qualifiers and no-UX core routes remain; no nested shell/chat inputs. | Existing widget/absence DOM and browser regressions |
| CP13-08 | Source template, current docs/captures, strict docs, final native L1 then L2 and reviewed-head CI/package proof recorded truthfully. | Parent final evidence, not predecessor baseline or screenshots alone |

Customer-neutral fixtures are the existing Caldova buying-channel requester
(`UXR-requester`, `UXS-buy`) and meeting-brief sales role (`UXR-sales`,
`UXS-brief`). Their hypotheses, evidence IDs and authored gaps stay intact.
Stale-device tests may add an explicitly synthetic surface selection in a
detached DOM fixture, never silently change business facts or real consent.

## 5. Risks, sources and remaining gates

Largest risks are disabling the drawer guard, duplicate IDs after moving role
controls, overlays covering controls, untranslated text presented as translated,
and desktop-only captures presented as device proof. Reuse existing helpers;
focused tests plus real geometry cover these risks without a new UI framework.

Public sources read on **5 December 2026**, not tenant/native testing:
[Fluent Drawer](https://fluent2.microsoft.design/components/web/react/core/drawer/usage)
(contextual inline/overlay, dialog confirmation, no stacked overlays);
[Fluent Nav](https://fluent2.microsoft.design/components/web/react/core/nav/usage)
(minimised navigation, no icon-only Nav);
[Apple Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
and [Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars)
(adaptive size/orientation/safe areas and compact navigation/split patterns).

No material new business decision remains. Current exact-plan/readiness evidence
is in the sprint; initial pending statements are historical. #8 is CLOSED; closure does not prove routing migration.
Protected reconciliation is separate human work, not an open-issue/delegation
prerequisite; no controls change. This prose author ran no validators/tests.
