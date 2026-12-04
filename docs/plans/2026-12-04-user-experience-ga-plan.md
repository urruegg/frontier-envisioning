# User Experience GA patch preparation

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-04 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted direct preparation |
| Status | Direct GA request; next patch version assumed; no delegated execution or release permission |
| Scope | Test-first maturity/packaging alignment for an unreleased 1.12.1 candidate, not new UX capabilities |
| References | [Catalogue](README.md), [#106](https://github.com/urruegg/frontier-envisioning/issues/106), [Idea](../ideas/2026-12-03-user-experience.md), [GA supplement](../specs/2026-12-04-user-experience-ga-design.md), [Approved UX1 plan](2026-12-03-user-experience-foundation-plan.md), [SPRINT-015](../sprints/SPRINT-015-user-experience.md) |

## Authority and assumptions

The maintainer explicitly requested GA for the release and User Experience.
The [supplement](../specs/2026-12-04-user-experience-ga-design.md) records the
actual request and unanswered version-choice form. Preserve published 1.12.0;
use next unused 1.12.1 only as a preparation assumption. Do not claim new
written-plan approval or delegate implementation. Human-only boundaries remain.

## 1. Test the exact promotion contract first

Extend existing `tests/unit/test_cowork_install.py`,
`tests/unit/test_skill_maturity.py` and `tests/dom/user-experience.test.mjs`:

- exact new finite nine-skill distribution, eight GA and Factory Preview;
- optional GA UX with false financial acknowledgement, installed equality and
  rejection of forged maturity/optional/typed fields;
- historical 1.12.0 still Preview, not silently reclassified;
- visible GA offline notice, unchanged simulation safeguards and Teams Preview.

Run the focused Python/DOM selectors and record real failures before code.
No tests for unchanged trivial language behaviour.

## 2. Bump and align the shared validation boundary

Run `python tools/dev.py bump 1.12.1` before editing `plugin/`.
Do not pass a publication date or change fixed archive timestamps needlessly.
Update `tools/fe_lib.py`, `tools/check_repo.py`, `tools/build_package.py` and
`plugin/install/prepare_install.py` using an exact named profile, preserving
old profiles and all cache/budget/input-integrity constraints. Keep output
schemas, offline/stdlib limits, optionality and acknowledgement semantics.

Change only UX maturity/procedure/routing wording and the current renderer
notice. Leave Factory and Teams host Preview markers intact. Regenerate the
template and install inventory with existing commands, never hand edits.
Update current self-test/package expectations without changing historical tests.

## 3. Prove Identity inputs before new-version raster replay

Build a new explicit SVG-only development demo. Compare every generated
non-raster input with the preserved named 1.12.0 profile/base inventory.
Only if all 205 match, add a separate named 1.12.1 profile and focused
tamper/unknown-future-version tests. Leave every previous fixture/hash intact.
Then build the full-PNG core and explicit UX examples and verify all assets.
SVG-only output is not final full-PNG acceptance.

## 4. Synchronise current guidance and real captures

Update current SKILL bodies/descriptions, `AGENTS.md` section 1 inventory
only, plugin/root guides, PRD/design GA supplement and unreleased changelog.
Preserve historical product/approval/release records and old hash fixtures.
GA covers only existing UX1; future generators and host/native acceptance
stay excluded. The 1.12.0 download stays the immutable current published ZIP.

Run the real hosted UX Playwright tests on the new full-PNG fixture; replace
the five guide images only with their own unmodified actual captures.
Regenerate the separate core `docs-demo` HTML/manifest/ten captures as required.
Document actual candidate/source/tool provenance.

## 5. Verify, package and hand off

Run focused RED/GREEN contracts, then sequentially:

```text
python tools/dev.py check
python tools/dev.py site e2e
python tools/dev.py docs --strict
git --no-pager diff --check
```

Repeat package generation with identical arguments and compare actual bytes;
verify complete extracted inventories and read-only installer output.
Open a draft PR with the repository template and actual full summaries,
screenshots, version assumption and manual/host gaps. Provide the candidate
ZIP separately from published 1.12.0. No merge, approvals, protected labels,
release/tag, settings/guardrail edit, manual workflow or deployment.
