---
name: frontier-dev-loop
description: Build, test and verify changes in the Frontier Envisioning repository with its quality gates L0 to L3 (python tools/dev.py). Use when asked to run the tests, check a change, fix a failing gate or CI run, rebuild the template, package or demo, or before declaring any task done in this repository.
---
# Frontier dev loop

## Gates

| Gate | Command | Runs where | Contents |
|---|---|---|---|
| L0 | `python tools/dev.py precommit` | pre-commit, CI | template drift, Python compile, repository rules, ruff, ESLint, customer neutrality |
| L1 | `python tools/dev.py check` (`ci` = strict) | CI job `L1 quality gate` | L0, unit and pipeline tests, current-profile plugin self-test, package, Caldova demo, release reproduction, DOM tests, scan of built archives |
| L2 | `python tools/dev.py site e2e` | CI job `L2 browser tests`, deploy to dev | showcase site with hosting headers, Playwright on Chromium, screenshots |
| L3 | Actions > release > Run workflow (person) | Owner-dispatched `release` workflow on matching-version `main` | strict L1/L2, independent plugin comparison, source-bound manifest, pinned SBOM, checksums and isolated publication |

The maintainer reviews and merges the exact source, then confirms `version`,
`manual_checks` and `publish` in the adopted owner workflow. Automation verifies,
tags and publishes; agents never dispatch or publish. Four downloads are the
plugin ZIP, manifest, SBOM ZIP and checksum file, with three payload checksum
rows. Reproduction outputs and the optional local complete bundle are separate.
Do not revive tag-first publication, private `release-approval`, native
attestation or a manual draft-publish ceremony. The
[evidence binding](../../../docs/engineering/release-evidence-adoption.md)
was adopted at `14f2c48`; it is not another per-release human task.

## Loop

1. `python tools/dev.py doctor` once per machine; `python tools/dev.py setup` installs pytest, ruff, PyYAML, happy-dom, ESLint and Playwright.
2. While working: `python tools/dev.py test` (fast) and the specific step you touch: `template`, `selftest`, `package`, `demo`, `dom`.
3. Before you finish: `python tools/dev.py check`. Quote the summary block in the pull request.

## Fixing failures

- **Template drift**: edit `src/renderer/*`, run `python tools/dev.py template`, commit the generated template.
- **Stale `plugin-install.json`**: `python tools/dev.py package`, commit the file.
- **Release reproduction failed**: compare source hashes, archive metadata/order, converter availability and generated data before assuming a product change. Preserve release records and report unresolved differences. Bump only for an approved shipped-product change, never merely to skip the baseline check.
- **Historical raster profile failed**: the received 1.4/1.5/1.6 records must expect the original identity ZIP hash. Inspect the reported generated-input difference; all 205 non-raster inputs are checked before replaying 223 PNGs. Never loosen hashes, enable arbitrary future versions or copy the golden ZIP over a changed build.
- **Neutrality finding**: replace the content with Caldova data. Never add the term anywhere else.
- **Repository rules**: the message names the file and the rule (versions, skill frontmatter, licence, JSON/YAML, workflow pins, secrets).
- **DOM test failed**: run `node --test tests/dom/blueprint.test.mjs` with `BLUEPRINT_HTML` pointing at `build/demo/...html` and read the assertion; selectors live in the test file.
