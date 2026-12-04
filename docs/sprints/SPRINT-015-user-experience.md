# SPRINT-015: Frontier User Experience

| Field | Value |
|---|---|
| Version | 0.7 |
| Date | 2026-12-04 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted linked planning and approval attribution |
| Status | UX1 and illustrated guide human-merged; #106 GA patch preparation, version assumed; no host acceptance or protected labels inferred |
| Scope | UX1 foundation for 1.12.0/P1; later MCP/chat, React and SwiftUI generators remain separate |
| References | [Catalogue](README.md), [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100), [UX documentation #104](https://github.com/urruegg/frontier-envisioning/issues/104), [GA #106](https://github.com/urruegg/frontier-envisioning/issues/106), [Epic #99](https://github.com/urruegg/frontier-envisioning/issues/99), [Idea](../ideas/2026-12-03-user-experience.md), [Approved UX1 specification](../specs/2026-12-03-user-experience-foundation-design.md), [Approved UX1 plan](../plans/2026-12-03-user-experience-foundation-plan.md), [GA supplement](../specs/2026-12-04-user-experience-ga-design.md), [GA plan](../plans/2026-12-04-user-experience-ga-plan.md), [Merged planning PR #101](https://github.com/urruegg/frontier-envisioning/pull/101), [Implementation PR #103](https://github.com/urruegg/frontier-envisioning/pull/103) |

## Outcome and work item

Implement the optional shared UX model and offline blueprint page as the first
bounded slice. The planning history below remains separate from the actual
implementation checkpoint. This is not host acceptance or release approval.

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| [UX1 #100](https://github.com/urruegg/frontier-envisioning/issues/100) | [Role-based user experience](../ideas/2026-12-03-user-experience.md) | [UX1 written specification](../specs/2026-12-03-user-experience-foundation-design.md), approved at `93b552d` | [Approved implementation plan](../plans/2026-12-03-user-experience-foundation-plan.md) | `@urruegg` accountable | Approved measured Task 0 amendment; ordered test-first tasks and reviews | Human-merged; complete native and merged CI gates passed; protected labels not inferred | [Implementation #103](https://github.com/urruegg/frontier-envisioning/pull/103), [exact merged-source handoff](https://github.com/urruegg/frontier-envisioning/pull/103#issuecomment-7413670196); human-merged planning [#101](https://github.com/urruegg/frontier-envisioning/pull/101); historical checkpoints below |
| [UX documentation #104](https://github.com/urruegg/frontier-envisioning/issues/104) | [Role-based user experience](../ideas/2026-12-03-user-experience.md) | [Approved UX1 scope](../specs/2026-12-03-user-experience-foundation-design.md) | [Documentation and screenshot tasks 7-8](../plans/2026-12-03-user-experience-foundation-plan.md) | `@urruegg` accountable | Existing UX1 implementation, synthetic Caldova fixture and actual Playwright captures | Directly requested documentation-only follow-up; no protected Ready label inferred | Current human request on 4 December: explain changes/exclusions and include a dedicated image per experience; real issue #104; no delegated implementation |
| [UX GA #106](https://github.com/urruegg/frontier-envisioning/issues/106) | [Role-based user experience](../ideas/2026-12-03-user-experience.md) | [GA designation supplement](../specs/2026-12-04-user-experience-ga-design.md) | [Direct GA preparation plan](../plans/2026-12-04-user-experience-ga-plan.md) | `@urruegg` accountable | Immutable published 1.12.0; existing UX1 scope and human-merged documentation | Direct GA request; next-unused 1.12.1 preparation version assumed; no written-plan approval or protected label inferred | Actual maintainer request recorded in the supplement; unanswered version-choice form; no delegated implementation or publication |

## GA product designation and version assumption

The maintainer explicitly requested GA for 1.12.0 and
`frontier-user-experience`. 1.12.0 is a normal published release, but its
immutable package/UI retain Preview wording. The agent requested a version
decision; the user was unavailable. #106 therefore prepares the next-unused
1.12.1 candidate without changing any 1.12.0 asset or tag. The version is an
explicit assumption for maintainer confirmation before publication.

GA is limited to the delivered offline UX1 skill. Factory and Teams host
Preview qualifiers, source-generation exclusions, projection/permissions and
manual/native/tenant acceptance boundaries are unchanged. The new supplement
and plan record direct test-first preparation, not delegated implementation,
formal approval, protected labels or release permission.

### GA preparation component evidence

The sanctioned `bump 1.12.1` ran before plugin changes. The new metadata,
finite installer/repository profiles and GA UI tests first failed genuinely.
The targeted contracts then passed 41 tests and 155 subtests; all 14 actual
UX DOM cases passed with the GA notice and unchanged local safeguards.
The new bundle notice also observed RED before its finite GA wording was added.

An actual new-version SVG-only development build matched **all 205**
non-raster Identity input hashes from the preserved 1.12.0/base profile.
Only after that proof was a separate named 1.12.1 profile added, SHA-256
`22fb96f0120a64314075b75ebc94cef871422a6ad0c0988f6d6360814ddbb9bb`.
All historical/profile and bundle selectors passed 77 tests and 226 subtests;
real full-PNG core and explicit UX builds verified 205 inputs and restored
223 assets. No previous fixture/hash changed.

The current distribution, metadata/privacy, actual extracted package and
complete self-test selector passed **77 tests and 382 subtests**. Strict
docs reported zero errors and Ruff passed. The product-document contract
initially caught missing explicit formal-approval qualifiers in the new
Status metadata; the prose was corrected, not the tests. All 30 contracts
and 357 subtests then passed with historical preservation intact.

Both real-CSP UX browser tests passed without retries, covering 20
surface/device/theme/width combinations. Five fresh light captures were
copied byte-identically into the guide; GA UX and the separate Teams Preview
qualifier were visually inspected. Core `docs-demo` was regenerated and its
fresh-build fingerprint check passed; its ten PNGs remained byte-identical.
The original published 1.12.0 ZIP still has SHA-256
`82b1cbb3ac6891ad83e8a767981088989f64a7cbdf47a285f54310608b20e74f`.
These are component results; final whole L1/L2, reviewed source and exact
candidate package evidence must be recorded in the PR before handoff.
An additional RED/GREEN pair verifies refused forged maturity cannot relabel
the installer's version-qualified notice: two tests and ten subtests passed
after binding the notice to the exact release profile. The real installable
and complete candidate bundles were built successfully; neither is publication.

## Documentation follow-up, 4 December

The human merged #103 at `158ded6`; its source tree equals tested `a8cc5b6`.
The full merged-source native check/package and automatic L1/L2 passed.
The [package handoff](https://github.com/urruegg/frontier-envisioning/pull/103#issuecomment-7413670196)
records actual commands, the unchanged ZIP hash and manual/publication limits.
The earlier implementation checkpoints below retain their original scope.

The human then requested updated user documentation and Playwright images,
explicitly a dedicated image for each experience. #104 is bounded to a guide,
five real images (Copilot, Teams, control plane, iPhone and iPad), entry links
and directly stale current-version guidance. It reuses the approved UX1
documentation/screenshot tasks; it introduces no product requirement or
delegated implementation. No new design approval or protected label is
inferred. The plugin, core generated HTML/ten captures and release records
remain unchanged. Strict documentation, actual image provenance/link checks
and the full gate must be recorded in the follow-up PR, not assumed.

The existing real-CSP UX Playwright selector passed both tests without retries
on the unchanged product: all five surface/device cases in both themes and
at 1440px/320px. Five separate light 1440px full-page captures were copied
byte-for-byte, visually reviewed and linked with individual captions/alt text.
They show Copilot, Teams Preview, the role control plane, iPhone and iPad;
browser concepts are not native/tenant acceptance. Playwright 1.64.1 and
Chromium 156.0.8078.4 were verified. Strict docs reported zero errors and the
existing documentation contract target passed 30 tests and 357 subtests.
The [new illustrated guide](../demo/user-experience.md) records provenance and
the included/not-covered boundary. Final whole-gate evidence belongs in its PR.

While this documentation follow-up was being verified, v1.12.0 was published
at 14:25:57 UTC on 4 December. Read-only GitHub release/tag inspection verified
the tag targets `158ded6` and the 859,948-byte plugin asset retains SHA-256
`82b1cbb3ac6891ad83e8a767981088989f64a7cbdf47a285f54310608b20e74f`.
The guide and entry points now link the actual release/ZIP/checksum instead
of preserving newly stale unpublished-download instructions. Only prose
changed; no immutable plugin bytes or publication settings were touched.
This observed publication is not independent proof of native/tenant or
manual Cowork acceptance. Strict docs and all 30 documentation contracts
(357 subtests) passed again after the availability correction.

## Implementation checkpoint, 4 December

The sanctioned bump introduced unreleased 1.12.0 before product edits. No
published bytes, earlier raster profiles or release records were changed.
Builders and renderer specialists implemented bounded tasks; the parent
performed direct specification/quality reviews and independent focused checks.
The original dirty worktree remains untouched.

| Component | Source/evidence at this checkpoint |
|---|---|
| Strict schema, deterministic seed and registration | `9316988`; parent target: 45 tests and 209 subtests passed |
| Projection, model CLIs and safe extent/publication | `b1f1c1e`, `a326869`; parent target: 21 tests and 143 subtests passed, one physical-symlink privilege skip |
| Blueprint integration and original-ancestry/publication corrections | `552580c`, `ec3b346`; parent review regressions: three tests and 17 subtests passed |
| Finite new-version raster proof | `fc9c2f9`; 57 tests and 137 subtests passed; all 205 inputs verified and 223 assets restored |
| Requested-only page, four families and local interaction states | `9f7faf4`; parent: all 14 DOM cases passed; desktop and narrow dark/tablet captures inspected |
| Explicit demo/site/runner and extracted-source self-test wiring | Genuine failing regressions preceded implementation; fixture/site target: 32 tests and 35 subtests passed; complete extracted self-test file: two tests passed |
| Real hosted browser proof | Full-PNG UX build and its own CSP; both light/dark tests passed without retries, including 20 surface/device/width/theme axe, reflow and screenshot combinations |
| Final procedure/installer/fixture component check | `python tools/dev.py package` and `python tools/dev.py docs --strict` passed; distribution, installer, demo, site and fixture selector: 63 tests and 229 subtests passed |

These are component results, not a whole final L1/L2 claim. The first bounded
Playwright selector used path separators as a regex and matched no tests;
the filename selector above then ran both tests. Ruff passed; ESLint reported
zero errors and six existing warnings. The physical-symlink skip does not
replace hard-link, input-preservation or existing-output cases.

The implementation PR must record the reviewed source head, full final
`python tools/dev.py check` summary, whole browser result, exact package,
same-path repeated-output proof and real screenshots. Actual Cowork discovery,
saves, equality, sync and routing remain separate human/host checks; none is
claimed here. Source generators and real Copilot/Teams/React/SwiftUI execution
are outside UX1. #8 was found closed; protected legacy-routing instructions
are not edited or treated as fresh evidence.

### Final review and sharing checkpoints

The full-branch review of `b635860...046634b` found one material audience
round-trip defect: customer UX rebuilt as internal could retain customer UX
metadata inside an internal Blueprint. The parent stopped the first final L1
run after its successful L0/docs/neutrality stages so the defect could be fixed
test-first. That stopped run is not a passed full gate. The implementation
handoff must identify the correction, fresh whole gates and reviewed head.

Correction `3649047` validates original audiences first, then aligns only a
detached retained UX output and revalidates it against the resolved Blueprint.
The actual standalone/wrapper regressions first failed, then passed:
two tests and 21 subtests. The parent independently repeated that selector:
two tests and 21 subtests passed. The new cases check emitted HTML/JSON,
sidecar/report consistency, unchanged inputs, next canonical-input acceptance
and refusal of malformed original audience mismatches. Adjacent worker checks
reported 17 tests and 175 subtests passed. The package was regenerated after
the correction; subsequent whole-gate and exact-package evidence belongs to
the implementation PR, not the stopped attempt.
The same read-only reviewer examined the correction and regressions, confirmed
the finding resolved and found no material new issue. This clears that code
blocker, not final gates, human sign-off or formal approval.

The first implementation CI run,
[47313691447](https://github.com/urruegg/frontier-envisioning/actions/runs/47313691447),
at `bdb06a4` failed: 16 failed, 1,243 passed, 12 skipped, three errors and
4,477 subtests passed. IaC and separate CodeQL passed; L2 was skipped, not run.
Its failures exposed stale current-version Factory fixtures, old runner mocks
without UX and a missing portable input-case-alias check in the wrapper.
The parent stopped the concurrent local whole run before changing source.

Current Factory fixture migration `d1d78c0` first reproduced 12 failures and
three errors, then passed all 53 tests and 92 subtests across its three files.
Historical fixtures and finite registration/validation checks remain intact.
The parent reproduced the three runner failures before updating their
deterministic UX fixture expectations. The wrapper now reuses the same
case-folded input-overlap guard as the model CLIs/standalone publisher,
without changing no-UX behaviour or weakening the Linux regression.
Related native UX/runner checks passed 51 tests and 327 subtests, with one
physical-symlink privilege skip; Ruff passed. Fresh Linux CI and final local
whole L1/L2 remain required on the corrected frozen head.

The next CI run,
[47319223276](https://github.com/urruegg/frontier-envisioning/actions/runs/47319223276),
at `4b10985` passed all 1,260 tests and 4,487 subtests, with 12 platform/explicit
integration skips and one expected archive-fixture warning. All 95 self-tests,
packaging and the full-PNG core demo passed. The gate then correctly refused
the stale tracked documentation-demo fingerprint; L2 remained skipped.
The parent stopped the concurrent local attempt before regenerating outputs.
`python tools/dev.py docs-demo` rebuilt the core HTML and captured all ten real
documentation views. Its fresh-core drift check passed; the ten PNGs remained
byte-identical. Only the generated HTML/manifest required an update. The
curated default stays core-only, not an automatic UX showcase. Fresh final
whole gates must include this regenerated source snapshot.

Read-only GitHub inspection found public visibility. Before any feature push,
the parent requested a specific sharing decision. The human selected
**"Public sharing of these customer-neutral UX1 code/docs changes is authorised"**
and stated **"it's approved and we got the approval written"**.
This is actual current source-sharing authorisation; the external written
record was not independently inspected. It is not implementation sign-off,
blanket clearance of internally marked material or permission to change
repository visibility, settings, releases or deployment.

## Current execution approval and Task 0, 3 December

At 18:09 +01:00 the human stated **"pr is approved you can proceed"**.
This approves the unchanged plan from `12a45ae`, including optional Preview UX,
not UX2-UX4 or protected actions. PR #101 was human-merged at `b635860`;
its CI head `7556dfd` has the same source tree
`8e99b97a0e3da80bc7019bcc99040ffb71a0edc7`.

The human then selected `use-exact-tree-ci-baseline`: accept the successful
full CI on that exact source and the actual local preservation target
(14 tests, 23 subtests) as the execution baseline. Final full local L1/L2
remain required. Read-only inspection verifies protected main with required
pull-request/status rules. Protected readiness/approval labels are absent;
no label or formal independent approval is invented.

The local Python 3.14 historical catalogue mismatch is not fixed or certified.
It passes unchanged on supported Python 3.11.9. The full local 3.11 attempt
passed 1,198 tests/4,117 subtests (21 skips), all 87 self-tests and build stages,
then failed seven existing DOM UTF-8 parity cases. Explicit process-local
UTF-8 settings remove the Windows stdin decoding mismatch: all 28 tests in
that affected DOM file pass unchanged. No source, expected hash or assertion
was altered. The earlier failed full run remains recorded as failed.

Execution branch `feat/100-user-experience` reuses the clean isolated worktree
at merged `b635860`; the original dirty worktree and design branch are
preserved. Use the isolated supported runtime and explicit UTF-8/no-bytecode
settings recorded in the plan. No version bump or product change has occurred
at this Task 0 checkpoint.

UX2 MCP/chat, UX3 React and UX4 SwiftUI remain scoped in umbrella #99. They
have no invented child IDs or approval. Create their own real issues,
specifications and plans when those slices enter design.

## Earlier planning decisions

On 3 December the human selected HTML plus code, synthetic mocks with adapters,
recommendation then confirmation and a shared UX model. They replaced the
original Adaptive Card direction with MCP Apps and approved the separate
Teams SDK Preview path.

`approve-written-ux-spec` approved the umbrella at
`106912e74d23afcefd0ef308619eb614a400b67f`. The human then selected
`separate-ux1-spec`, version target 1.12.0, P1 and `ux-owned-role-ids`.
`Approve UX1 foundation design` approved the refinement.
`approve-ux1-and-plan` approved the written UX1 specification at
`93b552d8d4b76691638c97396e27058f7930042b` and requested a plan only,
explicitly not implementation.

At that earlier checkpoint no plan approval or execution was inferred.
The actual later approval and amended baseline above supersede the planning
blocker, not the protected labels, release/deployment or independent-review
boundaries.

## Baseline and actual verification

Planning branch: `docs/99-user-experience-design`, isolated from merged main
`5fcb59f8bcaf223017361080051d49997c2c0f3f`. Original user work remains untouched.
Live checks found #8 closed, #87 open and PR #96 merged; historical blocker
prose is not fresh baseline evidence. Protected files/settings stay untouched.

Documentation gates passed on the written specifications: strict docs reported
0 errors, neutrality reported 709 files and 0 findings, and whitespace checks
passed. The final plan/catalogue content requires its own fresh validation.

The requested full product check is not green. Its first attempt failed from
a shared Python import collision. After isolated local dependency restoration,
the second full run reported an existing-kit failure and was stopped.
The isolated identity preservation case reproduced:
`RasterProfileError: raster profile input catalog.html hash differs`,
one failure in 36.80 seconds. Raw logs remain outside Git; #101 contains the
actual attempt summary and qualification. Expected hashes and source were
not changed to make the gate appear green.

At that planning checkpoint Task 0 blocked execution. The later actual
approval and amended measured baseline above clear that start gate.
No unrequested raster fix, weakening of retained evidence or dependency
audit fix is part of UX1.
