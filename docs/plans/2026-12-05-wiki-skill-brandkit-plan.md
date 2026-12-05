# Solution wiki and skill identity reference implementation plan

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted test-first planning, not implementation |
| Status | Draft exact plan; human approval and readiness pending; no delegated implementation authorised by this file |
| Scope | Approved repository wiki/current-source nine-skill reference and confirmed 1.12.2 candidate preparation; no runtime expansion or publication |
| References | [Catalogue](README.md), [Issue #108](https://github.com/urruegg/frontier-envisioning/issues/108), [Idea](../ideas/2026-12-05-wiki-skill-brandkit.md), [Design](../specs/2026-12-05-wiki-skill-brandkit-design.md), [SPRINT-016](../sprints/SPRINT-016-wiki-skill-brandkit.md), [Draft PR #109](https://github.com/urruegg/frontier-envisioning/pull/109), [Actual design approval](https://github.com/urruegg/frontier-envisioning/issues/108#issuecomment-7433777629), [Working agreement](../../AGENTS.md), [PRD](../prd.md), [Solution design](../solution-design.md) |

> **For agentic workers:** After explicit approval of this exact plan and human
> readiness evidence, use available Superpowers subagent-driven-development,
> test-driven-development and verification-before-completion; otherwise use
> AGENTS section 3. Checkboxes are future work, not claimed results.

**Goal:** Deliver useful public technical wiki guidance and nine distinct
licensed skill-reference illustrations, preserving the current product.

**Architecture:** Keep wiki and reference assets under `docs/`, outside the
plugin. A repository-only stdlib producer/checker reuses trusted Fluent paths
and unchanged raster helpers; exact finite candidate policies add only 1.12.2.
No renderer/site/runtime dependency is introduced.

**Tech stack:** Markdown, JSON, Python 3.11 stdlib/unittest; existing
Node/@playwright/test Chromium for independent image decoding and L2.

## Approval, evidence and execution boundary

The human's **2026-12-05T07:52:42+01:00** approval of the existing proposal
at `4d9ae3e2b5e001056e7fea1b55d9351b1b19420d` selects the repository-first
design and subagent-driven execution. It does **not** approve this later plan.
The target **1.12.2** is confirmed, not an assumed next patch.
Parent must obtain exact-plan approval/readiness before dispatch. Do not set
Ready/approval labels, infer their application, launch workers from this
planning task or treat Draft #109 as approval.

Base `a1479f5792877ed06ebbe69d50797b026b69caa2` is already human-merged UX
GA source 1.12.1; latest published 1.12.0 still has original UX Preview.
Keep nine registered/eight GA/optional UX, Factory Preview and source-only
FinOps. The Downloads repack has 18/21 identical files and no missing file;
the three differing older files are not imports. Do not run its repack code.

Planning allows only these eight Markdown files:

```text
docs/ideas/2026-12-05-wiki-skill-brandkit.md
docs/ideas/README.md
docs/specs/2026-12-05-wiki-skill-brandkit-design.md
docs/specs/README.md
docs/plans/2026-12-05-wiki-skill-brandkit-plan.md
docs/plans/README.md
docs/sprints/SPRINT-016-wiki-skill-brandkit.md
docs/sprints/README.md
```

This worker has no command-execution tool. Strict docs, diff check and commit
are **not performed here**; parent must validate/commit the allowlist.
No full gates, build/package, assets, version or parent-owned logs change
during planning. Parent owns the native `wikikit-intake-baseline` and automatic CI
[47490666421](https://github.com/urruegg/frontier-envisioning/actions/runs/47490666421),
now **SUCCESS** as verified by the parent: 1,267 tests / 4,520 subtests,
12 skips, 219 DOM and 78 browser tests on the proposal head. The native
baseline has now completed **exit 0**: actual `python tools/dev.py check`
ended **ALL GATES PASSED**, with 1,257 passed / 4,513 subtests, 22 skips
and 219 DOM tests. No command remains running. No wait or restart of that
baseline is needed before a later approved bump; preserve its parent-owned
logs. These unchanged product/proposal-baseline results do not establish
new wiki/brandkit acceptance, revised-tree QA or exact plan approval.
The parent's live `gh` check verifies
[#8](https://github.com/urruegg/frontier-envisioning/issues/8) **CLOSED at
2026-11-28T09:46:48Z**. Protected instructions still name legacy session-start
routing; closure does not prove migration. Human verification/reconciliation
of that protected routing remains separate; no hook changes are in this slice.

## Exact file map and disjoint future workers

| Worker | Create / modify | Responsibility / dependency |
|---|---|---|
| docs-agent | `docs/wiki/README.md`, `overview.md`, `installation.md`, `method.md`, `architecture-data.md`, `ux-identity.md`, `engineering.md`, `troubleshooting.md`; `docs/wiki/skills/README.md` and nine `skills/<registered-name>.md` | Wiki prose only after Task 0; consumes approved spec and Task 1 page contract; final linked-doc GREEN waits for Task 5 brandkit catalogue; no terminal/code/plugin/protected edits |
| frontier-builder | New `tools/skill_brandkit.py`, `tests/unit/test_skill_brandkit.py`, `tests/unit/test_wiki_108.py`, `tests/unit/test_candidate_1122.py`, `tests/unit/test_demo_raster_1122.py`, `tests/e2e/brandkit.spec.mjs`; generated `docs/brandkit/README.md`, `manifest.json`, `fluent-license.txt`, `assets/README.md` and 18 asset files | Producer/checker/finite profile tasks; image test RED in Task 4 precedes generation; Task 2 bump precedes plugin edits; measured fixture-only recipe/manual pin in Task 6; no new generic parity test or source-rewriting tool |
| frontier-builder | `tools/fe_lib.py`, `tools/check_repo.py`, `tools/build_package.py`, `tools/build_release.py`, `tools/demo_raster.py`, `plugin/install/prepare_install.py`; new `tests/fixtures/caldova-raster-1.12.2-inputs.json`; synthetic selectors in `tests/unit/test_cowork_install.py`, `tests/unit/test_user_experience.py`, `tests/unit/test_demo_raster.py`, `test_demo_raster_17.py`, `test_demo_raster_19.py`, `test_demo_raster_110.py`, `test_demo_raster_1101.py`, `test_demo_raster_111.py`, `test_demo_raster_1111.py`, `test_demo_raster_1120.py` (all raster test paths under `tests/unit/`) | Only named 1.12.2 policy/current finite expectations, not broad future-version permission or altered historical pins |
| frontier-builder via sanctioned bump/package | `plugin/.claude-plugin/plugin.json`, `plugin/package/manifest.json`, ten `plugin/skills/*/SKILL.md` version lines, `plugin/skills/frontier-blueprint/scripts/build_blueprint.py` version constant, `plugin/README.md`, `CHANGELOG.md`, generated `plugin/install/plugin-install.json` | Version-only skill edits; no native icon/producer/privacy changes |
| Parent integration | Root `README.md`, `docs/README.md`, `docs/prd.md`, `docs/solution-design.md`, `plugin/README.md`, `CHANGELOG.md`, these eight planning records | Navigation, candidate authority/evidence and truthful closeout; coordinate builder ownership of shared guides before editing |
| Parent, existing generation only | `docs/demo/caldova-blueprint.html`, `docs/demo/manifest.json`, `docs/images/caldova/*.png` if candidate version drift requires `docs-demo` | Preserve default core-only set; current generated drift repair, not old release rewriting |

Registered filenames are exactly: `frontier-envisioning`,
`frontier-context-discovery`, `frontier-blueprint`, `frontier-solution-design`,
`frontier-agent-identity`, `frontier-value-case`, `frontier-process`,
`frontier-agent-factory`, `frontier-user-experience`.
No FinOps page/pair. No `src/renderer`, site source, customer Identity producer,
customer defaults, product logos, `releases/**`, controls/licences/workflows or
hooks. No renderer worker is required by this design.

Future steps are single 2–5 minute actions where practical; image generation
and actual whole gates may take longer. RED/GREEN records use real output
from that implementation, not predicted counts. Stop on unexpected failures.
Commit each completed slice with exact staged files, `Refs #108` and
`Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>`;
never use `git add .`, amend parent work or bypass hooks.

## Task 0: Parent verifies approval, baseline and isolated runtime

- [ ] Present the formal spec and exact plan fingerprint; obtain explicit
  plan approval and human readiness on real #108. Record source/time/head
  separately from labels. Missing approval, inaccessible issue or a blocking
  decision means stop, no dispatch.
- [ ] Read AGENTS, docs/plugin/tools path instructions, PRD A.12/A.13,
  solution design B.9, referenced ADRs and current #108/#109.
  Compare actual branch/head with the approved revision; inspect existing
  worktree changes and retain the successful proposal-head CI and completed
  native baseline checkpoints. Do not await or restart that completed
  baseline; explicit plan approval/readiness remains the execution gate.
- [ ] In PowerShell use the supplied isolated runtime, without reading
  credentials or altering global setup:

```powershell
Set-Location C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning-ux-design
Remove-Item Env:PYTHONHOME -ErrorAction SilentlyContinue
$env:PATH = "C:\Users\urruegg\.copilot\session-state\d6c06184-9563-41fb-b115-9db8f209a74d\files\ux1-python311\Scripts;" + $env:PATH
$env:PYTHONPATH = (Get-Location).Path
$env:PYTHONNOUSERSITE = "1"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
python -B -c "import sys; assert sys.version_info[:2] == (3, 11); print(sys.executable, sys.version)"
git branch --show-current
git rev-parse HEAD
git status --short
```

Expected: isolated 3.11; `docs/108-wiki-brandkit-intake`; actual reviewed
planning head (proposal head before this planning commit is `4d9ae3e2b5e001056e7fea1b55d9351b1b19420d`).
Do not use global 3.14 (#102 historical parity). No new dependency setup:
existing Node/Playwright are sufficient for chosen checks.
- [ ] After approval only, capture baseline file maps in memory/local ignored
  evidence and dispatch the two bounded disjoint workers. Parent retains
  authority prose/integration/quality and review; no model/tool broadening
  or universal handoff assumption.

## Task 1: Builder establishes the wiki contract; docs-agent writes pages

**Create:** `tests/unit/test_wiki_108.py`. **Create prose:** exact wiki files
in the file map. **Read:** spec section 3 and current nine SKILL procedures.

- [ ] Add this actual contract test (all helpers/imports defined here):

```python
import re
import unittest
from pathlib import Path

from tests.unit._util import ROOT, load

NAMES = (
    "frontier-envisioning", "frontier-context-discovery", "frontier-blueprint",
    "frontier-solution-design", "frontier-agent-identity", "frontier-value-case",
    "frontier-process", "frontier-agent-factory", "frontier-user-experience",
)
GUIDES = (
    "overview", "installation", "method", "architecture-data",
    "ux-identity", "engineering", "troubleshooting",
)


class Wiki108(unittest.TestCase):
    def test_pages_metadata_navigation_and_skill_contracts(self):
        checker = load("tools/check_docs.py")
        wiki = ROOT / "docs/wiki"
        expected = {"README.md", "skills/README.md"}
        expected |= {name + ".md" for name in GUIDES}
        expected |= {"skills/" + name + ".md" for name in NAMES}
        actual = {p.relative_to(wiki).as_posix() for p in wiki.rglob("*.md")}
        self.assertEqual(actual, expected)
        for relative in sorted(expected):
            path = wiki / relative
            text = path.read_text(encoding="utf-8")
            with self.subTest(page=relative):
                self.assertEqual(checker.metadata_errors(text), [])
                self.assertEqual(checker.link_errors(ROOT, path, text), [])
                self.assertNotIn("docs/analysis", text)
                self.assertNotIn("../../../analysis/", text)
                if relative.startswith("skills/frontier-"):
                    for heading in (
                        "Purpose and routing", "Inputs", "Steps and commands",
                        "Outputs", "Caldova example", "Review and failures", "Limits",
                    ):
                        self.assertIn("## " + heading, text)
                    name = path.stem
                    source = ROOT / "plugin/skills" / name / "SKILL.md"
                    self.assertNotEqual(text, source.read_text(encoding="utf-8"))
                    self.assertIn(f"../../../plugin/skills/{name}/SKILL.md", text)
                    self.assertIn("Caldova", text)
                    self.assertIn("../../brandkit/README.md", text)
                for script in re.findall(r"(?:plugin/skills/|tools/)[\w./-]+\.py", text):
                    self.assertTrue((ROOT / script).is_file(), script)
        catalogue = (wiki / "skills/README.md").read_text(encoding="utf-8")
        for name in NAMES:
            self.assertIn(f"({name}.md)", catalogue)
        self.assertNotIn("(frontier-finops.md)", catalogue)
        for entry in (ROOT / "README.md", ROOT / "docs/README.md"):
            self.assertIn("wiki/README.md", entry.read_text(encoding="utf-8"))
```

- [ ] Run `python -B -m unittest tests.unit.test_wiki_108 -v`.
  Expected RED: missing wiki pages (and later entry links), not a fabricated
  prose syntax failure.
- [ ] Docs-agent writes `docs/wiki/README.md`, `overview.md`,
  `installation.md`, `method.md` using the spec's page contract; each page
  has six fields immediately after H1 and navigates back/forward.
- [ ] Write `architecture-data.md`, `ux-identity.md`, `engineering.md`,
  `troubleshooting.md`. Link authority instead of copying history/policy.
  Explain schemas, projection and original ancestry; current/source/published
  versions, all-withheld UX, confirmation/reset and missing siblings.
- [ ] Write `skills/README.md` and the nine dedicated skill pages with the
  seven exact headings in the test. Read each corresponding current
  SKILL/reference, do not summarise from memory or duplicate its README.
  Split prose into one page per step; include sources, native/reference
  distinction, typed maturity/optionality and each skill's actual limits.
  Inventory/catalogue/overview/value guidance must explicitly exclude
  source-only FinOps; do not require that sentence in every skill page.
- [ ] Populate command walkthroughs from these actual interfaces. Repository
  examples run from root; installed examples state the exact sibling working
  directory. Explain prerequisite authored/reviewed inputs and unused
  destinations, never imply these examples authorise sharing:

| Page | Actionable command/host procedure and expected result |
|---|---|
| Envisioning | Actual scoped request “Prepare the Frontier envisioning for Caldova”; read engagement artefacts, choose phase and invoke relevant skill; no standalone orchestrator CLI |
| Discovery | `python plugin/skills/frontier-context-discovery/scripts/context_pack.py validate working/frontier/caldova/customer-context.json`; `python plugin/skills/frontier-context-discovery/scripts/context_pack.py render working/frontier/caldova/customer-context.json --audience customer --out working/frontier/caldova/evidence.customer.md`; valid cited pack/customer log, restricted questions withheld; retrieval only through actual authorised host tools |
| Blueprint | `python plugin/skills/frontier-blueprint/scripts/seed_blueprint.py --context working/frontier/caldova/customer-context.json --out working/frontier/caldova/blueprint.json`; author evidence-led hypothesis; `python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/blueprint.json --out-dir working/frontier/caldova/customer-build --audience customer --save-normalized working/frontier/caldova/customer-build/blueprint.normalized.json`; self-contained HTML/Identity products and projected JSON |
| Design | `python plugin/skills/frontier-solution-design/scripts/scaffold_design_docs.py --blueprint working/frontier/caldova/blueprint.normalized.json --out-dir working/frontier/caldova/design`; canonical-ID Markdown PRD/design/ADRs/readiness, gaps need actual evidence/review |
| Identity | `python plugin/skills/frontier-agent-identity/scripts/make_kit.py --config plugin/skills/frontier-agent-identity/examples/caldova-agent-identity.json --palette plugin/skills/frontier-agent-identity/examples/caldova-palette.json --out build/wiki-caldova-identity --zip "Caldova - agent identity package v1.0"`; synthetic proposal kit with validation/tests, not Frontier corporate brand |
| Value | `python plugin/skills/frontier-value-case/scripts/seed_value.py --blueprint working/frontier/caldova/blueprint.normalized.json --out working/frontier/caldova/value.json`; author sourced assumptions; `python plugin/skills/frontier-blueprint/scripts/build_with_identity.py --data working/frontier/caldova/blueprint.normalized.json --value working/frontier/caldova/value.json --out-dir working/frontier/caldova/value-build --audience customer --report working/frontier/caldova/value-build/report.json`; inspect `cost_basis`/missing reasons and unavailable net returns, not default zero |
| Process | `python plugin/skills/frontier-process/scripts/seed_ontology.py --blueprint working/frontier/caldova/blueprint.normalized.json --out working/frontier/caldova/ontology.json`; author/review, `python plugin/skills/frontier-process/scripts/build_ontology.py --ontology working/frontier/caldova/ontology.json --blueprint working/frontier/caldova/blueprint.normalized.json --out-dir working/frontier/caldova/ontology-build --strict`; Turtle/design outputs or strict no-write refusal for gaps; at most five sources/data agent |
| Factory | Read `references/handover-contract.md`, `references/template-profile.json`, synthetic `examples/caldova-handover.json`; `python plugin/skills/frontier-agent-factory/scripts/export_factory.py --request working/frontier/caldova/factory/request.json --template working/frontier/caldova/factory/template.zip --source-root working/frontier/caldova/factory/originals --baseline-root working/frontier/caldova/factory/baselines --out working/frontier/caldova/factory/caldova-starter.zip`; these inputs require genuine pinned acquisition and reviewed originals/request, not copied synthetic approvals; no Downloads execution |
| UX | `python plugin/skills/frontier-user-experience/scripts/seed_user_experience.py --blueprint working/frontier/caldova/blueprint.normalized.json --out working/frontier/caldova/user-experience.authored.json`; author/recommend and obtain actual selection; `python plugin/skills/frontier-user-experience/scripts/apply_user_experience.py --blueprint working/frontier/caldova/blueprint.normalized.json --model working/frontier/caldova/user-experience.authored.json --out-dir working/frontier/caldova/ux-applied --audience customer`; or original Blueprint/external model directly to wrapper, never both sources; retained bundle/report or explicit withholding |

Factory flags above were inspected in current source; Task 5's exact help
selector checks later drift. Each command's authored inputs require the
preceding evidence/review steps. An example path or synthetic receipt is not
current acquisition, permission or approval.
- [ ] Parent links root README `docs/wiki/README.md` and docs README
  `wiki/README.md`. Review every page against spec section 3: meaningful
  example and failure limits, safe classification, no real engagement copy,
  no custom runtime-icon/Entra/GA/provider/permission claims.
- [ ] Review all prose/source/navigation requirements now. Final
  `python -B -m unittest tests.unit.test_wiki_108 -v` and
  `python tools/dev.py docs --strict` GREEN waits for the real Task 5
  brandkit catalogue and its local links; run them after both slices exist
  in Tasks 5/8. Do not report missing not-yet-generated reference targets
  as passed links or use fictional executable tests for prose.
- [ ] Commit only wiki/test/entry-point slice with #108 trailer after integration.

## Task 2: Builder writes candidate tests RED, then sanctioned first bump

**Create:** `tests/unit/test_candidate_1122.py`.
**Modify only via bump:** listed version carriers.
**Read/test:** current installer/maturity/budget gates.

- [ ] Add complete tests using the existing synthetic installer fixture:

```python
import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.unit._util import ROOT, load
from tests.unit.test_cowork_install import CoworkInstall


class Candidate1122(unittest.TestCase):
    names = (*CoworkInstall.names, "frontier-user-experience")
    make_package = CoworkInstall.make_package
    write_json = CoworkInstall.write_json
    invoke = CoworkInstall.invoke

    def setUp(self):
        CoworkInstall.setUp(self)
        self.package = self.base / "candidate"
        self.spec = self.make_package(self.package, version="1.12.2")
        row = self.spec["skills"][-1]
        row["maturity"] = "ga"
        path = self.package / row["folder"] / "SKILL.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "  maturity: preview", "  maturity: ga"), encoding="utf-8")
        row["files"] = self.installer.tree_hashes(path.parent)
        self.write_json(self.package / "install/plugin-install.json", self.spec)

    def test_exact_candidate_preflight_and_typed_tamper(self):
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        self.assertEqual(sum(r["maturity"] == "ga" for r in result["skills"]), 8)
        self.assertEqual(result["installation"], "not-verified")
        self.assertEqual(result["copy_calls"], [])
        self.assertIn("User Experience is optional GA", result["preview_notice"])
        self.assertEqual(result["skills"][-1]["maturity"], "ga")
        original = self.spec["skills"][-1]
        for key, value in (("maturity", "preview"), ("optional", False),
                           ("optional", 1), ("requires_preview_ack", True),
                           ("requires_preview_ack", 0)):
            with self.subTest(key=key, value=value):
                self.spec["skills"][-1] = dict(original, **{key: value})
                self.write_json(self.package / "install/plugin-install.json", self.spec)
                code, result = self.invoke()
                self.assertNotEqual(code, 0)
                self.assertFalse(result["verified"])
        self.spec["skills"][-1] = original

    def test_finite_inventory_and_recursive_budget(self):
        self.assertIn("1.12.2", self.installer.FINITE_SKILLS)
        shipped = sorted(self.installer.RELEASE_SKILLS_1120)
        source = shipped + ["skills/frontier-finops"]
        for version in ("1.12.1", "1.12.2"):
            self.assertEqual(self.installer.skill_inventory_errors(
                version, shipped, source, source_tree=True), [])
            for listed, disk in ((shipped[:-1], shipped), (source, source),
                                 (shipped, shipped + ["skills/unknown"])):
                self.assertTrue(self.installer.skill_inventory_errors(
                    version, listed, disk, source_tree=False))
        skill = self.package / "skills/frontier-agent-identity"
        for index in range(21):
            p = skill / "nested" / f"{index}.txt"
            p.parent.mkdir(exist_ok=True)
            p.write_bytes(b"synthetic")
        self.assertTrue(self.installer.skill_file_errors(
            skill, self.installer.tree_hashes(skill), "candidate"))


class CandidatePolicy1122(unittest.TestCase):
    def test_named_candidate_documentation_notice_preserves_ga_and_old_versions(self):
        bundle = load("tools/build_release.py")
        self.assertEqual(bundle.skill_notice("1.12.2"), bundle.SKILL_NOTICE_1121)
        self.assertIn("eight GA", bundle.skill_notice("1.12.2"))
        self.assertIn("optional Preview Envisioning Agent Factory", bundle.skill_notice("1.12.2"))
        self.assertIn("FinOps is not included", bundle.skill_notice("1.12.2"))
        self.assertEqual(bundle.skill_notice("1.12.0"), bundle.LEGACY_SKILL_NOTICE)
        self.assertEqual(bundle.skill_notice("1.12.3"), bundle.LEGACY_SKILL_NOTICE)

    def test_named_ga_not_future_inheritance(self):
        lib = load("tools/fe_lib.py")
        fields = {"maturity": "ga", "optional": True, "requires_preview_ack": False}
        for version in ("1.12.1", "1.12.2"):
            self.assertEqual(lib.maturity_errors(
                "frontier-user-experience", dict(fields, version=version)), [])
        for version in ("1.12.0", "1.12.3", "1.13.0"):
            self.assertTrue(lib.maturity_errors(
                "frontier-user-experience", dict(fields, version=version)))

    def test_1122_raw_quote_source_and_packager_budget_gate(self):
        package = load("tools/build_package.py")
        checker = load("tools/check_repo.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / "plugin", root / "plugin")
            (root / "tools").mkdir()
            shutil.copyfile(ROOT / "tools/build_package.py", root / "tools/build_package.py")
            shutil.copyfile(ROOT / "tools/zip_stream.py", root / "tools/zip_stream.py")
            load("tools/bump_version.py").bump(root, "1.12.2")
            skill = root / "plugin/skills/frontier-agent-identity"
            path = skill / "SKILL.md"
            path.write_text(path.read_text(encoding="utf-8").replace(
                '  optional: "false"', "  optional: false"), encoding="utf-8")
            with mock.patch.object(checker, "ROOT", root), \
                    mock.patch.object(checker, "PLUGIN", root / "plugin"), \
                    mock.patch.object(checker, "SKILLS", root / "plugin/skills"):
                report = checker.Report()
                checker.check_skills(report)
            self.assertTrue(any("quoted true/false" in e for e in report.errors))
            with mock.patch.object(package, "PLUGIN", root / "plugin"), \
                    contextlib.redirect_stdout(io.StringIO()) as output:
                code = package.main(["--dist", str(root / "out")])
            self.assertEqual(code, 1, output.getvalue())
            self.assertIn("quoted true/false", output.getvalue())
            self.assertFalse((root / "out").exists())
            path.write_text(path.read_text(encoding="utf-8").replace(
                "  optional: false", '  optional: "false"'), encoding="utf-8")
            (skill / "nested").mkdir()
            (skill / "nested/over-budget.txt").write_bytes(b"synthetic extra")
            with mock.patch.object(checker, "ROOT", root), \
                    mock.patch.object(checker, "PLUGIN", root / "plugin"), \
                    mock.patch.object(checker, "SKILLS", root / "plugin/skills"):
                report = checker.Report()
                checker.check_skills(report)
            self.assertTrue(any("20" in e for e in report.errors))
            with mock.patch.object(package, "PLUGIN", root / "plugin"), \
                    contextlib.redirect_stdout(io.StringIO()) as output:
                code = package.main(["--dist", str(root / "out")])
            self.assertEqual(code, 1, output.getvalue())
            self.assertIn("20", output.getvalue())
            self.assertFalse((root / "out").exists())
```

The separately run existing installer tests exercise staging/hash/installed errors;
the new tests above exercise actual exact-1122 policy/typed refusal. Before
the real bump these copied-root tests can call bump safely. After the real
bump, change the test's copied-root bump call to conditional:

```python
if json.loads((root / "plugin/.claude-plugin/plugin.json").read_bytes())["version"] != "1.12.2":
    load("tools/bump_version.py").bump(root, "1.12.2")
```

- [ ] Run
  `python -B -m unittest tests.unit.test_candidate_1122.Candidate1122.test_exact_candidate_preflight_and_typed_tamper tests.unit.test_candidate_1122.Candidate1122.test_finite_inventory_and_recursive_budget tests.unit.test_candidate_1122.CandidatePolicy1122 -v`.
  Expected RED: 1122 UX rejected as Preview, absent finite profile/raw-quote
  enforcement and `maturity_errors` rejecting 1122 GA.
- [ ] Only after Task 0 approval, run `python tools/dev.py bump 1.12.2`.
  Expected: printed updated version carriers, no publication date/timestamp
  change. Do not hand-edit generated installer or customer producer.

## Task 3: Builder minimally extends exact finite candidate policies GREEN

**Modify:** `plugin/install/prepare_install.py`, `tools/fe_lib.py`,
`tools/check_repo.py`, `tools/build_package.py`, `tools/build_release.py`;
synthetic current-version tests listed in the file map.

- [ ] In installer after 1121 retained declarations add, and add the exact
  finite dictionary entry (all older entries unchanged):

```python
RELEASE_SKILLS_1122 = RELEASE_SKILLS_1121
RETAINED_SOURCE_1122 = RETAINED_SOURCE_1121
```

```python
"1.12.2": (RELEASE_SKILLS_1122, RETAINED_SOURCE_1122),
```

- [ ] Replace both installer UX maturity expressions, not other fields:

```python
("ga" if version in {"1.12.1", "1.12.2"} else "preview")
```

The second assignment becomes exactly:

```python
ux_maturity = "ga" if version in {"1.12.1", "1.12.2"} else "preview"
```

- [ ] Change the single `tools/fe_lib.py` GA exception to:

```python
if name == "frontier-user-experience" and fields.get("version") in {"1.12.1", "1.12.2"}:
    expected = "ga"
```

- [ ] In `tools/check_repo.py` and `tools/build_package.py` replace only the
  named raw-quote/budget set `{"1.11.1", "1.12.0", "1.12.1"}` with
  `{"1.11.1", "1.12.0", "1.12.1", "1.12.2"}`.
  No changed traversal/cache/20-extra-file/typed-field code.
- [ ] In `tools/build_release.py` `skill_notice()` add only this mapping,
  retaining the old notice constants/default behaviour and producing no bundle:

```python
"1.12.2": SKILL_NOTICE_1121,
```
- [ ] In `tests/unit/test_cowork_install.py` synthetic `make_package`
  maturity conditional use `version in {"1.12.1", "1.12.2"}` rather than
  `version == "1.12.1"`. Retain all historical 1120 test bodies.
- [ ] In `tests/unit/test_user_experience.py` update only the current finite
  gate test's loop and diagnostic expectation, and the formerly future
  inventory refusal. The exact new expressions are:

```python
for version in ("1.11.1", "1.12.0", "1.11.0", "1.12.1", "1.12.2"):
```

```python
self.assertEqual(diagnostic in errors, version in {"1.11.1", "1.12.0", "1.12.1", "1.12.2"})
```

```python
self.assertNotIn("1.12.3", installer.FINITE_SKILLS)
```

Keep the original 1120 Preview/1121 GA contract assertions and all cache/
budget diagnostics. The new CandidatePolicy1122 test provides exact 1122
coverage without reclassifying old releases.
- [ ] Run
  `python -B -m unittest tests.unit.test_candidate_1122 tests.unit.test_cowork_install tests.unit.test_skill_maturity tests.unit.test_user_experience.UserExperiencePolicy tests.unit.test_release_tools.ReleaseDocuments -v`.
  Expected GREEN: exact candidate, old Preview, hash/staging/typed/budget
  cases pass. Regenerate with `python tools/dev.py package`; expected nine
  skills, no FinOps, refreshed generated inventory. Commit exact policy/
  bump/test/generated inventory files with #108.

## Task 4: Builder writes the reference producer/checker tests RED

**Create:** `tests/unit/test_skill_brandkit.py`,
`tests/e2e/brandkit.spec.mjs`. **Future API:** build, check, expected_files,
json_bytes, NATIVE/GLYPHS (defined in Task 5).

- [ ] Add complete tests, including real source/library and mutation refusal:

```python
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.unit._util import ROOT, load


class SkillBrandkit(unittest.TestCase):
    def setUp(self):
        self.mod = load("tools/skill_brandkit.py")

    def test_real_nine_sources_repeat_distinct_and_safe(self):
        files = self.mod.expected_files(ROOT)
        manifest = json.loads(files["manifest.json"])
        self.assertEqual(manifest["schema"], "frontier-skill-brandkit/1.0")
        self.assertEqual(set(self.mod.NATIVE), {r["name"] for r in manifest["skills"]})
        self.assertEqual(len(manifest["skills"]), 9)
        self.assertEqual(len({r["glyph"] for r in manifest["skills"]}), 9)
        for extension in ("svg", "png"):
            assets = [b for n, b in files.items() if n.endswith("." + extension)]
            self.assertEqual(len(assets), 9)
            self.assertEqual(len({hashlib.sha256(b).hexdigest() for b in assets}), 9)
        self.assertEqual(files, self.mod.expected_files(ROOT))
        self.assertIn(b"Copyright (c) 2020 Microsoft Corporation", files["fluent-license.txt"])
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "reference"
            self.mod.build(ROOT, out)
            self.assertEqual(self.mod.check(ROOT, out), [])
            before = {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}
            with self.assertRaisesRegex(ValueError, "exists"):
                self.mod.build(ROOT, out)
            self.assertEqual(before, {p.relative_to(out): p.read_bytes()
                                     for p in out.rglob("*") if p.is_file()})

    def test_unknown_missing_licence_grid_and_injected_path_fail_before_outputs(self):
        original = json.loads((ROOT / self.mod.GLYPH_PATH).read_bytes())
        for kind in ("missing", "source", "licence", "grid", "empty", "script", "number"):
            with self.subTest(kind=kind):
                lib = copy.deepcopy(original)
                if kind == "missing":
                    del lib["glyphs"]["rocket"]
                elif kind == "source":
                    lib["glyphs"]["rocket"]["source"] = "unverified"
                elif kind == "licence":
                    lib["sources"]["fluent"]["license"] = "unknown"
                elif kind == "grid":
                    lib["viewBox"] = 25
                else:
                    lib["glyphs"]["rocket"]["filled"] = {
                        "empty": [], "script": ['M0 0"><script/>'], "number": ["M0"],
                    }[kind]
                with self.assertRaises(ValueError):
                    self.mod.render_assets(lib)

    def test_shared_metadata_guards_and_explicit_native_icon(self):
        name = "frontier-envisioning"
        text = (ROOT / "plugin/skills" / name / "SKILL.md").read_text(encoding="utf-8")
        version = load("tools/fe_lib.py").frontmatter(text)["metadata.version"]
        parsed = self.mod.skill_metadata(text, name, version)
        self.assertEqual(parsed["native_icon"], "Rocket")
        self.assertEqual(parsed["maturity"], "ga")
        self.assertIs(parsed["optional"], False)
        self.assertIs(parsed["requires_preview_ack"], False)
        for old, new in (
            ('  optional: "false"', "  optional: false"),
            ('  optional: "false"', '  optional: "1"'),
            ('  optional: "false"', '  optional: "true"'),
            ('  requires_preview_ack: "false"', '  requires_preview_ack: "true"'),
            ("  maturity: ga", "  maturity: preview"),
            ("  icon: Rocket", "  icon: Unknown"),
            ("  icon: Rocket", "  icon: Rocket\n  icon: Rocket"),
            ("  icon: Rocket", ""),
            (f'  version: "{version}"', '  version: "0.0.0"'),
        ):
            with self.subTest(old=old, new=new):
                with self.assertRaises(ValueError):
                    self.mod.skill_metadata(text.replace(old, new), name, version)

    def test_cli_does_not_mask_programmer_key_or_type_errors(self):
        for error in (KeyError("programmer defect"), TypeError("programmer defect")):
            with self.subTest(error=type(error).__name__), \
                    mock.patch.object(self.mod, "expected_files", side_effect=error):
                with self.assertRaises(type(error)):
                    self.mod.main(["--check"])

    def test_asset_manifest_licence_and_unknown_files_tamper_are_not_repaired(self):
        files = self.mod.expected_files(ROOT)
        target_names = (
            "manifest.json", "fluent-license.txt",
            "assets/frontier-envisioning.svg", "assets/frontier-envisioning.png",
        )
        for name in (*target_names, "missing", "extra"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                out = Path(directory)
                for relative, data in files.items():
                    p = out / relative
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_bytes(data)
                if name == "missing":
                    (out / "assets/frontier-envisioning.png").unlink()
                elif name == "extra":
                    (out / "unexpected.txt").write_bytes(b"unknown")
                else:
                    (out / name).write_bytes(b"tampered")
                before = {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}
                self.assertTrue(self.mod.check(ROOT, out))
                self.assertEqual(before, {p.relative_to(out): p.read_bytes()
                                         for p in out.rglob("*") if p.is_file()})
```

- [ ] Run `python -B -m unittest tests.unit.test_skill_brandkit -v`.
  Expected RED: `tools/skill_brandkit.py` missing. Tests are real functions,
  not instructions saying “add tests”.
- [ ] Before writing/running the generator, add this actual image test.
  It reads only the real `docs/brandkit` outputs; no artificial path override
  or negative-test configuration is introduced:

```javascript
import { test, expect } from "@playwright/test";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { createHash } from "node:crypto";

test("nine reference pairs decode with distinct non-empty pixels", async ({ page }, info) => {
  const root = path.resolve("docs/brandkit");
  const manifest = JSON.parse(await readFile(path.join(root, "manifest.json"), "utf8"));
  expect(manifest.skills).toHaveLength(9);
  const hashes = new Set();
  const requests = [];
  await page.route("**/*", route => { requests.push(route.request().url()); return route.abort(); });
  await page.setContent('<main aria-label="Skill reference"></main>');
  for (const skill of manifest.skills) {
    const pair = [];
    for (const kind of ["svg", "png"]) {
      const bytes = await readFile(path.join(root, skill[kind].path));
      expect(createHash("sha256").update(bytes).digest("hex")).toBe(skill[kind].sha256);
      const uri = `data:image/${kind === "svg" ? "svg+xml" : "png"};base64,${bytes.toString("base64")}`;
      const result = await page.evaluate(async ({ uri, name }) => {
        const image = new Image();
        image.alt = `${name} documentation illustration`;
        image.src = uri;
        await image.decode();
        const canvas = document.createElement("canvas");
        canvas.width = canvas.height = 192;
        const ctx = canvas.getContext("2d");
        ctx.drawImage(image, 0, 0);
        const pixels = Array.from(ctx.getImageData(0, 0, 192, 192).data);
        document.querySelector("main").append(image);
        const dark = [];
        for (let i = 0; i < pixels.length; i += 4) {
          if (pixels[i] < 128 && pixels[i + 3] === 255) dark.push(i / 4);
        }
        return { width: image.naturalWidth, height: image.naturalHeight, dark, pixels };
      }, { uri, name: skill.name });
      expect([result.width, result.height]).toEqual([192, 192]);
      expect(result.dark.length).toBeGreaterThan(50);
      expect(result.dark.length).toBeLessThan(192 * 192 / 2);
      pair.push(new Set(result.dark));
      if (kind === "png") hashes.add(createHash("sha256").update(Buffer.from(result.pixels)).digest("hex"));
    }
    const intersection = [...pair[0]].filter(pixel => pair[1].has(pixel)).length;
    const union = new Set([...pair[0], ...pair[1]]).size;
    expect(intersection / union).toBeGreaterThan(0.9);
  }
  expect(hashes.size).toBe(9);
  expect(requests).toEqual([]);
  await page.screenshot({ path: info.outputPath("nine-skill-reference.png"), fullPage: true });
});
```

- [ ] Prepare the existing site server's `/index.html` health URL with
  `python tools/dev.py site` if required, only after Task 0 approval.
  The parent baseline is already complete, not a pending prerequisite.
  Do not alter site/Playwright configuration.
  Then run the real pre-generation selector:

```powershell
if (Test-Path docs/brandkit/manifest.json) { throw "Reference output already exists; report actual state and stop" }
npx playwright test tests/e2e/brandkit.spec.mjs --retries=0
```

Expected genuine RED: missing `docs/brandkit/manifest.json` (`ENOENT`),
not an unrelated server/setup error. Do not generate first, hide existing
assets or manufacture a later RED. Task 7 reruns this unchanged test GREEN.

## Task 5: Builder implements the minimal reference generator/checker GREEN

**Create:** `tools/skill_brandkit.py`. **Generate:** exact docs/brandkit outputs.
Reuse stdlib raster directly; no `identity_visuals`/customer logo/palette call.
Reuse owned `fe_lib` parsing/quote/maturity/hash/module helpers; do not create
a competing metadata or boolean parser. Only native icon extraction is added.
The complete typed code below includes every reference-specific helper and CLI.
MIT notice literal is the licence read during planning, not the repack's claim.

- [ ] Write imports/constants, safe trusted render function and notice:

```python
"""Repository-only licensed skill reference, not native runtime icons."""
from __future__ import annotations

import argparse
import html
import json
import math
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path
from types import ModuleType
from typing import Any

from fe_lib import (
    ROOT, frontmatter, load_module, maturity_errors, maturity_fields,
    quoted_metadata_errors, sha256_bytes,
)

NATIVE = {
    "frontier-envisioning": "Rocket",
    "frontier-context-discovery": "DocumentSearch",
    "frontier-blueprint": "Organization",
    "frontier-solution-design": "BranchFork",
    "frontier-agent-identity": "PaintBrush",
    "frontier-value-case": "DataTrending",
    "frontier-process": "DataUsage",
    "frontier-agent-factory": "Box",
    "frontier-user-experience": "DesignIdeas",
}
GLYPHS = dict(zip(NATIVE, (
    "rocket", "database-search", "organization", "plug-connected", "contact-card",
    "data-trending", "task-list-ltr", "bot-add", "person-chat",
)))
BASE = "plugin/skills/frontier-agent-identity/kit/scripts/"
GLYPH_PATH = BASE + "glyphs/glyphs.json"
RASTER_PATH = BASE + "raster.py"
UPSTREAM = "https://github.com/microsoft/fluentui-system-icons"
LICENSE_URL = UPSTREAM + "/blob/main/LICENSE"
NOTICE = """MIT License

Copyright (c) 2020 Microsoft Corporation

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def json_object(data: bytes, context: str) -> dict[str, Any]:
    try:
        value = json.loads(data)
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError(context + ": malformed JSON") from error
    if not isinstance(value, dict):
        raise ValueError(context + ": object required")
    return value


def unlinked(path: Path) -> None:
    for current in (path, *path.parents):
        if not current.exists() and not current.is_symlink():
            continue
        info = current.lstat()
        if current.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("reference path: link/reparse refused")


def regular(path: Path) -> bytes:
    unlinked(path)
    info = path.lstat()
    if path.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x400:
        raise ValueError("reference input: link/reparse refused")
    if not stat.S_ISREG(info.st_mode) or info.st_size > 262144:
        raise ValueError("reference input: bounded regular file required")
    return path.read_bytes()


def raster(root: Path = ROOT) -> ModuleType:
    regular(root / RASTER_PATH)
    return load_module(root / RASTER_PATH, "fe_reference_raster")


def native_icon(text: str) -> str:
    block = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not block:
        raise ValueError("native icon: frontmatter missing")
    declarations = re.findall(r"(?m)^[ \t]+icon:[^\r\n]*", block[1])
    values = re.findall(r"(?m)^  icon:[ \t]*([A-Za-z][A-Za-z0-9]*)[ \t]*\r?$", block[1])
    if len(declarations) != 1 or len(values) != 1:
        raise ValueError("native icon: one valid icon string required")
    return values[0]


def skill_metadata(text: str, name: str, version: str) -> dict[str, Any]:
    fields = frontmatter(text)
    if fields.get("name") != name or fields.get("metadata.version") != version:
        raise ValueError("skill metadata: registered name/version differs")
    if quoted_metadata_errors(text):
        raise ValueError("skill metadata: owned quoted-boolean contract failed")
    metadata = maturity_fields(fields)
    if maturity_errors(name, dict(metadata, version=fields["metadata.version"])):
        raise ValueError("skill metadata: owned maturity/typed-boolean contract failed")
    expected_optional = name in {"frontier-process", "frontier-agent-factory", "frontier-user-experience"}
    if metadata.get("optional") is not expected_optional:
        raise ValueError("skill metadata: finite optionality differs")
    icon = native_icon(text)
    if name not in NATIVE or icon != NATIVE[name]:
        raise ValueError("native icon: registered mapping differs")
    return dict(metadata, native_icon=icon)


def render_assets(lib: object, root: Path = ROOT) -> dict[str, bytes]:
    if not isinstance(lib, dict) or lib.get("schema") != "agent-glyphs/1.0" \
            or type(lib.get("viewBox")) is not int or lib["viewBox"] != 24:
        raise ValueError("glyph library: schema/grid differs")
    if not isinstance(lib.get("sources"), dict) or not isinstance(lib.get("glyphs"), dict):
        raise ValueError("glyph library: sources/collection malformed")
    source = lib["sources"].get("fluent")
    if not isinstance(source, dict):
        raise ValueError("glyph library: Fluent source missing")
    if source.get("license") != "MIT" or source.get("url") != UPSTREAM:
        raise ValueError("glyph library: Fluent licence/source unverified")
    if set(GLYPHS) != set(NATIVE) or not all(isinstance(key, str) for key in GLYPHS.values()) \
            or len(set(GLYPHS.values())) != 9:
        raise ValueError("reference mapping: nine unique registered glyphs required")
    r = raster(root)
    assets: dict[str, bytes] = {}
    for name, key in GLYPHS.items():
        glyph = lib.get("glyphs", {}).get(key)
        if not isinstance(glyph, dict) or glyph.get("source") != "fluent":
            raise ValueError("glyph library: registered Fluent glyph missing/unknown")
        paths = glyph.get("filled")
        if not isinstance(paths, list) or not paths or len(paths) > 16:
            raise ValueError("glyph library: non-empty bounded filled paths required")
        polygons = []
        for path in paths:
            if not isinstance(path, str) or not path or len(path) > 16384 \
                    or not re.fullmatch(r"[MmLlHhVvCcSsQqTtAaZz0-9eE+.,\s-]+", path):
                raise ValueError("glyph path: unsafe or oversized data")
            try:
                segments = r.parse_path(path)
                if not segments or segments[0][0] != "M" or any(
                    not math.isfinite(float(v)) or abs(float(v)) > 10000
                    for segment in segments for v in segment[1:]
                ):
                    raise ValueError("glyph path: invalid geometry")
                polygons += r.flatten(path, (4.0, 4.0, 48.0, 48.0))
            except (ValueError, OverflowError) as error:
                raise ValueError("glyph path: invalid geometry") from error
        coverage = r.fill_coverage(polygons, 192, 192)
        if not any(coverage):
            raise ValueError("glyph render: empty coverage")
        canvas = r.Canvas(192, 192, "#FFFFFF")
        canvas.blend(coverage, "#000000")
        body = "".join('<path fill="#000000" d="' + html.escape(p, quote=True) + '"/>'
                       for p in paths)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" '
               'viewBox="0 0 192 192"><title>' + html.escape(name) +
               ' documentation illustration</title><rect width="192" height="192" '
               'fill="#FFFFFF"/><g transform="translate(48 48) scale(4)">' +
               body + "</g></svg>\n").encode("utf-8")
        assets[f"assets/{name}.svg"] = svg
        assets[f"assets/{name}.png"] = canvas.png()
    for suffix in (".svg", ".png"):
        values = [sha256_bytes(v) for p, v in assets.items() if p.endswith(suffix)]
        if len(set(values)) != 9:
            raise ValueError("glyph render: duplicate reference illustration")
    return assets
```

- [ ] Append manifest/catalogue generation and strict equality checker:

```python
def header(title: str, scope: str, refs: str) -> str:
    return (
        f"# {title}\n\n| Field | Value |\n|---|---|\n"
        "| Version | 0.1 |\n| Date | 2026-12-05 |\n"
        "| Author | AI-assisted generator; trusted current repository sources |\n"
        "| Status | Generated reference; not brand approval or runtime acceptance |\n"
        f"| Scope | {scope} |\n| References | {refs} |\n\n"
    )


def expected_files(root: Path = ROOT) -> dict[str, bytes]:
    manifest_path = "plugin/package/manifest.json"
    manifest_raw = regular(root / manifest_path)
    product = json_object(manifest_raw, "product manifest")
    entries = product.get("agentSkills")
    if not isinstance(entries, list) or not all(isinstance(e, dict) for e in entries):
        raise ValueError("product manifest: registered skill list malformed")
    folders = [e.get("folder") for e in entries]
    if not all(isinstance(folder, str) for folder in folders) or len(folders) != 9 \
            or set(folders) != {"skills/" + n for n in NATIVE}:
        raise ValueError("product manifest: exact nine registered folders required")
    version = product.get("version")
    if not isinstance(version, str) or version not in {"1.12.1", "1.12.2"}:
        raise ValueError("product manifest: unreviewed reference version")
    raw = regular(root / GLYPH_PATH)
    files = render_assets(json_object(raw, "glyph library"), root)
    sources = {
        GLYPH_PATH: sha256_bytes(raw), RASTER_PATH: sha256_bytes(regular(root / RASTER_PATH)),
        BASE + "identity_lib.py": sha256_bytes(regular(root / (BASE + "identity_lib.py"))),
        "tools/fe_lib.py": sha256_bytes(regular(root / "tools/fe_lib.py")),
        manifest_path: sha256_bytes(manifest_raw),
    }
    rows = []
    for name in NATIVE:
        relative = f"plugin/skills/{name}/SKILL.md"
        text_raw = regular(root / relative)
        try:
            text = text_raw.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError("skill metadata: UTF-8 required") from error
        metadata = skill_metadata(text, name, version)
        sources[relative] = sha256_bytes(text_raw)
        assets = {}
        for extension in ("svg", "png"):
            path = f"assets/{name}.{extension}"
            assets[extension] = {"path": path, "sha256": sha256_bytes(files[path]), "bytes": len(files[path])}
        rows.append({
            "name": name, "native_icon": metadata["native_icon"], "glyph": GLYPHS[name],
            "maturity": metadata["maturity"], "optional": metadata["optional"],
            "requires_preview_ack": metadata["requires_preview_ack"],
            "source": relative, **assets,
        })
    files["fluent-license.txt"] = NOTICE.encode("utf-8")
    files["manifest.json"] = json_bytes({
        "schema": "frontier-skill-brandkit/1.0", "version": version,
        "source_baseline": "a1479f5792877ed06ebbe69d50797b026b69caa2",
        "sources": sources,
        "licence": {"name": "MIT", "copyright": "Copyright (c) 2020 Microsoft Corporation",
                    "upstream": UPSTREAM, "url": LICENSE_URL, "observed": "2026-12-05",
                    "glyph_retrieval": "2026-10-28", "path": "fluent-license.txt",
                    "sha256": sha256_bytes(files["fluent-license.txt"])},
        "render": {"method": "trusted-stdlib-raster", "style": "filled", "size": 192,
                   "viewBox": 24, "scale": 4, "offset": 48,
                   "foreground": "#000000", "background": "#FFFFFF"},
        "skills": rows,
    })
    catalogue = header(
        "Skill identity reference", "Nine documentation illustrations outside the plugin",
        "[Wiki](../wiki/README.md), [Source manifest](manifest.json), "
        "[Licence](fluent-license.txt), [Asset catalogue](assets/README.md)",
    )
    catalogue += (
        "Native metadata is unchanged. These are documentation illustrations, not "
        "custom runtime icon loading, a corporate logo/palette or customer-brand approval. "
        "White/black tiles are neutral reference presentation. FinOps is not shipped. "
        "The manifest binds actual current source bytes; its baseline is the inspected "
        "upstream, not a claim that generated files existed in that commit.\n\n"
        f"[Fluent UI System Icons]({UPSTREAM}), Microsoft, MIT; "
        "[complete retained notice](fluent-license.txt). Glyph retrieval through Iconify "
        "was recorded on 28 October 2026; licence observed 5 December 2026.\n\n"
        "| Skill | Native icon | Reference glyph | SVG | PNG |\n|---|---|---|---|---|\n"
    )
    for row in rows:
        name = row["name"]
        catalogue += (
            f"| [{name}](../wiki/skills/{name}.md) | `{row['native_icon']}` | "
            f"`{row['glyph']}` | [SVG]({row['svg']['path']}) | "
            f"![{name} documentation illustration]({row['png']['path']}) |\n"
        )
    files["README.md"] = catalogue.encode("utf-8")
    assets_readme = header(
        "Skill reference assets", "Generated 192px SVG and PNG pairs; not installation payload",
        "[Catalogue](../README.md), [Manifest](../manifest.json), [Licence](../fluent-license.txt)",
    )
    assets_readme += "Regenerate from trusted source; never hand-edit images.\n\n"
    for name in NATIVE:
        assets_readme += f"- `{name}`: [SVG]({name}.svg), [PNG]({name}.png).\n"
    files["assets/README.md"] = assets_readme.encode("utf-8")
    return files


def inventory(out: Path) -> dict[str, bytes]:
    unlinked(out)
    result = {}
    if out.is_symlink() or getattr(out.lstat(), "st_file_attributes", 0) & 0x400:
        raise ValueError("reference output: link/reparse refused")
    for path in out.rglob("*"):
        info = path.lstat()
        if path.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("reference output: link/reparse refused")
        if path.is_dir():
            continue
        result[path.relative_to(out).as_posix()] = regular(path)
    return result


def check(root: Path, out: Path) -> list[str]:
    expected = expected_files(root)
    try:
        actual = inventory(out)
    except OSError:
        return ["reference output: unreadable or missing"]
    except ValueError as error:
        return [str(error)]
    errors = [f"missing: {p}" for p in sorted(expected.keys() - actual.keys())]
    errors += [f"unknown: {p}" for p in sorted(actual.keys() - expected.keys())]
    errors += [f"differs: {p}" for p in sorted(expected.keys() & actual.keys())
               if expected[p] != actual[p]]
    return errors


def build(root: Path, out: Path) -> None:
    unlinked(out)
    if out.exists() or out.is_symlink():
        raise ValueError("reference destination exists")
    files = expected_files(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".skill-reference-", dir=out.parent))
    try:
        for relative, data in files.items():
            path = stage / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        if check(root, stage):
            raise ValueError("reference staging: intended bytes differ")
        stage.rename(out)
    finally:
        if stage.exists():
            shutil.rmtree(stage)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "docs/brandkit")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.check:
            errors = check(ROOT, args.out)
            for error in errors:
                print(error)
            return 1 if errors else 0
        build(ROOT, args.out)
        print("nine licensed reference pairs generated; no runtime-icon installation")
        return 0
    except OSError:
        print("reference file/output unavailable; no fallback or success receipt")
        return 2
    except ValueError as error:
        print(str(error) + "; no fallback or success receipt")
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] Run `python -B -m unittest tests.unit.test_skill_brandkit -v`.
  Expected GREEN: all real render/mutation/equality tests pass. If current
  path parser rejects a chosen path, stop and correct the explicit mapping
  with owner review, not a success-shaped fallback.
- [ ] Confirm every typed reference producer entry point reuses owned
  `fe_lib` guards and safe expected-error diagnostics. Unknown/missing source
  data produces contextual `ValueError`; unexpected `KeyError`/`TypeError`
  is not swallowed. The Task 4 tests check this distinction.
- [ ] Confirm the Factory command interface with
  `python plugin/skills/frontier-agent-factory/scripts/export_factory.py --help`
  and inspect the current handover contract. Use the real flags and
  prerequisite acquisition/review inputs in its wiki example.
- [ ] Generate once with `python tools/skill_brandkit.py`; expected new
  `docs/brandkit` only, 18 distinct images, manifest/licence/two catalogues.
  Run `python tools/skill_brandkit.py --check`; expected exit 0, no rewrite.
- [ ] Add documentation links to each dedicated page's native/reference
  illustration, including the six differing mapping explanations from the
  spec. Run wiki test and strict docs. Commit only reference generator/test/
  generated docs/asset slice; no plugin import.

## Task 6: Builder measures real 205/223 parity before named raster support

**Create:** `tests/unit/test_demo_raster_1122.py` and, only after actual
measurement, `tests/fixtures/caldova-raster-1.12.2-inputs.json`.
**Modify manually after measured proof only:** `tools/demo_raster.py`.
No new one-version tool or source-rewriting command is needed.
All prior fixtures/hash constants remain unchanged.

The parent verified old record SHA256
`22fb96f0120a64314075b75ebc94cef871422a6ad0c0988f6d6360814ddbb9bb`
and computed prospective SHA256
`baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea`
by `json.loads`, setting only `version = "1.12.2"`, then
`json.dumps(indent=2) + "\n"`. **Record arithmetic is not actual input/asset
parity evidence.** The command below first measures without writing, then
independently repeats all 205-input/223-asset checks before generating only
the new fixture. No pin is permitted until that command succeeds.

- [ ] Add the actual inherited replay/mutation tests before installing the
  policy. Use existing synthetic fixture machinery, not copied goldens:

```python
from tests.unit import test_demo_raster_1120 as fixtures


class Wiki1122Raster(fixtures.UserExperience1120Raster):
    version = "1.12.2"
    profile_field = "WIKI_INPUT_PROFILE"
```

Before running this new inherited suite, change the **existing** synthetic
future refusal tuple in `test_demo_raster_1120.py` from
`("1.12.2", "1.13.0")` to `("1.12.3", "1.13.0")`.
This is a finite future-version test update, not historical 1120 reclassification.
- [ ] Run `python -B -m unittest tests.unit.test_demo_raster_1122 -v`.
  Expected RED: named 1122 replay not approved; existing mutation tests
  still prevent PNG writes. The inherited synthetic fixtures are not
  evidence of real 205/223 parity.
- [ ] Build fresh SVG-only candidate inputs:
  `python tools/build_demo.py --no-png --out build/wiki-1122-measure`.
  Expected exit 0, `variant: svg-only`, **not** final raster acceptance.
- [ ] Discover the actual kit from its report and run this complete
  measurement/fixture-only generation command under Task 0's isolated
  Python 3.11. Run the entire block in one PowerShell invocation because
  shell variables do not persist between tool calls. The here-string is
  sent to stdin, not saved as a repository tool:

```powershell
$report = Get-Content build/wiki-1122-measure/build-report.json -Raw | ConvertFrom-Json
$kit = $report.identity.kit
$rasterRecipe = @'
import json
import stat
import sys
from pathlib import Path

if sys.version_info[:2] != (3, 11):
    raise SystemExit("isolated Python 3.11 required")
sys.path.insert(0, str(Path.cwd() / "tools"))
from fe_lib import ROOT, load_module, sha256_bytes

raster = load_module(ROOT / "tools/demo_raster.py", "wiki1122_measured_raster")
OLD_SHA = "22fb96f0120a64314075b75ebc94cef871422a6ad0c0988f6d6360814ddbb9bb"
NEW_SHA = "baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea"
BASE_SHA = "46d37eef1a55f8655c4d09447b6335e39ec3b356621186339404c813ecfa5d15"

def unlinked(path: Path) -> None:
    for current in (path, *path.parents):
        info = current.lstat()
        if current.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("measurement link/reparse path refused")

def regular(path: Path) -> bytes:
    unlinked(path)
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("measurement non-regular file refused")
    return path.read_bytes()

def inventory(folder: Path) -> dict[str, Path]:
    unlinked(folder)
    if not folder.is_dir():
        raise ValueError("measurement root is not a directory")
    files: dict[str, Path] = {}
    for path in folder.rglob("*"):
        unlinked(path)
        if path.is_file():
            files[path.relative_to(folder).as_posix()] = path
        elif not path.is_dir():
            raise ValueError("measurement special entry refused")
    return files

def run() -> None:
    if len(sys.argv) != 3 or sys.argv[2] not in {"measure", "generate"}:
        raise ValueError("measurement requires kit path and measure/generate")
    kit = Path(sys.argv[1]).absolute()
    if raster.BASE_PROFILE_SHA256 != BASE_SHA or raster.UX_GA_INPUT_PROFILE_SHA256 != OLD_SHA:
        raise ValueError("historical source pins differ")
    old_path = ROOT / "tests/fixtures/caldova-raster-1.12.1-inputs.json"
    if ROOT / raster.UX_GA_INPUT_PROFILE != old_path:
        raise ValueError("historical profile path differs")
    old_bytes = regular(old_path)
    raster._verify(old_bytes, OLD_SHA, "old 1.12.1 profile")
    base_path = raster.PROFILE / "manifest.json"
    raster._verify(regular(base_path), BASE_SHA, "base profile")
    base = raster._read_record(base_path, "base profile")
    if base.get("schema") != "frontier-demo-raster/1.0" or base.get("version") != "1.4.0":
        raise ValueError("base profile schema/version differs")
    inputs, assets = base.get("inputs"), base.get("assets")
    if not isinstance(inputs, dict) or not isinstance(assets, dict):
        raise ValueError("base inventories malformed")
    if base.get("source_archive_sha256") != raster._release_identity_digest("1.6.0"):
        raise ValueError("historical raster release ancestry differs")
    expected, _ = raster._current_inputs(inputs, "1.12.1")
    files = inventory(kit)
    actual_inputs = {n: p for n, p in files.items()
                     if p.suffix.lower() != ".png" and p != kit / "README.md"}
    if len(expected) != 205 or set(actual_inputs) != set(expected):
        raise ValueError("actual 205-input inventory differs")
    for name, digest in expected.items():
        raster._verify(regular(actual_inputs[name]), digest, "actual Identity input")
    asset_root = raster.PROFILE / "assets"
    asset_files = inventory(asset_root)
    if len(assets) != 223 or set(asset_files) != set(assets):
        raise ValueError("actual 223-asset inventory differs")
    for name, digest in assets.items():
        path = raster._path(asset_root, name)
        data = regular(path)
        if path.suffix.lower() != ".png" or not data.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("historical asset is not PNG")
        raster._verify(data, digest, "historical raster asset")
    record = json.loads(old_bytes)
    record["version"] = "1.12.2"
    candidate = (json.dumps(record, indent=2) + "\n").encode("utf-8")
    if sha256_bytes(candidate) != NEW_SHA:
        raise ValueError("prospective record digest differs")
    print("actual parity verified: 205 inputs / 223 assets; prospective SHA256 " + NEW_SHA)
    if sys.argv[2] == "generate":
        target = ROOT / "tests/fixtures/caldova-raster-1.12.2-inputs.json"
        unlinked(target.parent)
        with target.open("xb") as stream:
            stream.write(candidate)
        if regular(target) != candidate:
            raise ValueError("new fixture bytes differ")
        print("generated only tests/fixtures/caldova-raster-1.12.2-inputs.json")

try:
    run()
except (OSError, ValueError, raster.RasterProfileError):
    raise SystemExit("measurement/generation refused; no policy source or historical record rewritten")
'@
$rasterRecipe | python -B - $kit measure
if ($LASTEXITCODE -ne 0) { throw "205/223 measurement failed; stop" }
$rasterRecipe | python -B - $kit generate
if ($LASTEXITCODE -ne 0) { throw "Measured fixture generation failed; stop" }
Get-FileHash tests\fixtures\caldova-raster-1.12.2-inputs.json -Algorithm SHA256
```

Expected: the first invocation reports actual parity and makes **no file
writes**. Only after its successful exit does generation independently
repeat those checks and exclusively open the new JSON fixture, with SHA256
`baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea`.
Any mismatch stops the command; do not alter current producer/privacy/old
fixtures to pass. An existing fixture is not overwritten. No Python source
is rewritten. This is a future command, not a result from this planning task.
- [ ] After actual measurement and generated-byte proof, **manually patch**
  `tools/demo_raster.py`: add only 1.12.2 to the exact finite set, add the two
  new constants after the old 1121 constants, and add one current-profile
  mapping entry. Preserve every existing pin and release-authority check:

```python
PREVIEW_VERSIONS = {"1.6.1", "1.7.1", "1.9.1", "1.9.2", "1.10.0", "1.10.1", "1.11.0", "1.11.1", "1.12.0", "1.12.1", "1.12.2"}
```

```python
WIKI_INPUT_PROFILE = "tests/fixtures/caldova-raster-1.12.2-inputs.json"
WIKI_INPUT_PROFILE_SHA256 = "baad5a8bf6a3073996ac657bfb194db1f5b10f855fcea52339fbf1d31a5ee0ea"
```

```python
"1.12.2": (WIKI_INPUT_PROFILE, WIKI_INPUT_PROFILE_SHA256),
```

The last line belongs in `_current_inputs()`'s `profiles` dictionary;
do not replace older entries. Archive `preview` still means unreleased/no
authoritative release digest, not UX product maturity.
- [ ] Update only live current finite-set expectations in
  `tests/unit/test_demo_raster.py`, `test_demo_raster_17.py`,
  `test_demo_raster_19.py`, `test_demo_raster_110.py`,
  `test_demo_raster_1101.py`, `test_demo_raster_111.py` (all under `tests/unit/`)
  to this exact set, after measured policy installation:

```python
{"1.6.1", "1.7.1", "1.9.1", "1.9.2", "1.10.0", "1.10.1", "1.11.0", "1.11.1", "1.12.0", "1.12.1", "1.12.2"}
```

Change the synthetic future-version tuples in
`tests/unit/test_demo_raster_111.py` and `test_demo_raster_1111.py` from
`("1.11.2", "1.12.2")` to:

```python
("1.11.2", "1.12.3")
```

Preserve every old fixture digest/released authority assertion and synthetic
tamper/no-write assertion. These are current policy expectations, not
rewritten historical verification results.
- [ ] Run
  `python -B -m unittest tests.unit.test_demo_raster_1122 tests.unit.test_demo_raster_1120 tests.unit.test_demo_raster_1111 tests.unit.test_demo_raster_111 tests.unit.test_demo_raster_1101 tests.unit.test_demo_raster_110 tests.unit.test_demo_raster_19 tests.unit.test_demo_raster_17 tests.unit.test_demo_raster -v`.
  Expected GREEN including all tamper/no-write, present release authority and
  future-version refusal tests. Then
  `python tools/build_demo.py --out build/wiki-1122-full`;
  expected `variant: full`, restored 223/verified 205, current Identity tests/
  validation pass. Commit only the new subclass/fixture, explicit policy and
  synthetic future-selector change. Never old assets or release files.

## Task 7: Builder verifies independent image decode and pixel evidence GREEN

**Test:** `tests/e2e/brandkit.spec.mjs`, already written/run RED in Task 4.
No new test configuration, site or renderer source change. Playwright
decodes actual reference bytes using existing Chromium.

Pixels need strong filled-region agreement, not identical anti-aliasing
between browser SVG and stdlib PNG. Source/hash/exact PNG equality is
enforced separately. The capture shows actual generated pairs, not stock art.
- [ ] Run `npx playwright test tests/e2e/brandkit.spec.mjs --retries=0`.
  Expected GREEN after generation, all nine pairs decoded and distinct,
  no external requests. Existing configured site server must be built for
  its `/index.html` health URL; parent can use existing `python tools/dev.py site`
  only during approved implementation, not planning.
- [ ] Commit only the browser test; retain actual capture as bounded PR
  evidence, no real customer/raw logs or unrelated tracked screenshot edits.

## Task 8: Parent integrates authority, guidance and provenance

- [ ] Review Task 1 prose page-by-page; verify all full commands against
  current argument parsers (`--help` is read-only), inputs and output limits.
  Factory `export_factory.py` help must match final wiki commands.
  Validate hyperlinks, metadata and catalogue entries locally.
- [ ] Add dated 1.12.2/#108 requirements and release/decision checkpoint to
  `docs/prd.md`, linking spec/plan/sprint and A.12/A.13 without rewriting
  original roadmaps or old approval/GA history.
- [ ] Add repository-only wiki/reference flow and scope-qualified B.9
  checkpoint to `docs/solution-design.md`. Record actual results only after
  Task 9; initially pending. No new runtime/schema/ADR status promotion.
- [ ] Update current root/docs/plugin guides and 1.12.2 CHANGELOG section:
  wiki/current-source reference, native metadata unchanged, latest published
  1.12.0 original Preview and 1.12.2 unreleased. Keep UX GA and Factory Preview,
  FinOps source-only and strict budget. Link authority, do not copy internal
  analysis or claim public visibility as clearance.
- [ ] Add source/asset/licence evidence and actual exact-plan approval to
  SPRINT-016; keep historical proposal/design evidence. Do not mark Ready/
  implementation complete from old CI. Parent uses only genuine human
  decisions, not own PR approval. #8 is closed; protected legacy-routing
  migration is not proved by closure and any verification/reconciliation
  stays human-only. Do not change hooks in this slice.
- [ ] Run
  `python -B -m unittest tests.unit.test_wiki_108 tests.unit.test_skill_brandkit tests.unit.test_docs_contract -v`,
  `python tools/skill_brandkit.py --check`, strict docs and diff check.
  Expected GREEN/zero errors, no producer or licence/source downgrade.

## Task 9: Parent verifies whole source, repeated bytes and extracted package

No gate in this task is run by the planning worker. After approved
implementation and prose freeze, run on isolated 3.11/no-bytecode against
the actual reviewed head. No downloaded/native-package code execution.

- [ ] Run focused suites above; genuine RED/GREEN logs stay bounded, not
  edited old parent-owned logs. Compare protected/source paths against
  `a1479f5`; old `releases/**`/all old fixtures/glyphs/current Identity
  producer/customer defaults/raster helpers must be unchanged.
  Skill metadata bodies/icons differ only by sanctioned version lines.
  Prove every Identity source byte with the exact permitted version-line
  exception, not merely a directory hash:

```powershell
python -B -c "import subprocess; from pathlib import Path; base='a1479f5792877ed06ebbe69d50797b026b69caa2'; prefix='plugin/skills/frontier-agent-identity'; names=subprocess.check_output(['git','ls-tree','-r','--name-only',base,'--',prefix],text=True).splitlines(); current={p.as_posix() for p in Path(prefix).rglob('*') if p.is_file()}; assert current==set(names); changed=[]; smd=prefix+'/SKILL.md'; oldline=b'  version: '+bytes([34])+b'1.12.1'+bytes([34]); newline=b'  version: '+bytes([34])+b'1.12.2'+bytes([34]); old=subprocess.check_output(['git','show',base+':'+smd]); assert old.count(oldline)==1; assert all(Path(n).read_bytes()==(subprocess.check_output(['git','show',base+':'+n]).replace(oldline,newline,1) if n==smd else subprocess.check_output(['git','show',base+':'+n])) for n in names); print('Identity source/default/glyph/privacy bytes preserved; version-only metadata delta')"
```

Expected exact source inventory/equality and only the named quoted version
line differs. No exclusions, whitespace normalisation or old producer swap.
- [ ] Run `python tools/dev.py package demo`.
  Expected full core-only demo and nine-skill 1.12.2 ZIP; no FinOps or
  docs/brandkit files inside the plugin. If tracked docs-demo version drift
  is reported, run existing `python tools/dev.py docs-demo`; inspect only
  current generated core HTML/manifest/ten captures, no released record change.
- [ ] Independently repeat package generation and compare **all bytes**,
  not size/hash alone or cached artefacts, using this exact command:

```powershell
python tools/build_package.py --dist build/wiki-package-a
python tools/build_package.py --dist build/wiki-package-b
python -B -c "from pathlib import Path; a=Path('build/wiki-package-a'); b=Path('build/wiki-package-b'); fa={p.relative_to(a).as_posix():p.read_bytes() for p in a.rglob('*') if p.is_file()}; fb={p.relative_to(b).as_posix():p.read_bytes() for p in b.rglob('*') if p.is_file()}; assert fa==fb; print('repeated package outputs byte-identical:',len(fa))"
```

Expected two outputs in each directory (plugin ZIP and checksums) with exact
equality. No exclusions/normalisation.
- [ ] Verify actual ZIP members equal the generated install manifest and
  every current source byte; extract only this locally built trusted archive
  into new ignored destinations and run its own installer read-only:

```powershell
python -B -c "import json,zipfile; from pathlib import Path; z=zipfile.ZipFile('build/wiki-package-a/frontier-envisioning-plugin-1.12.2.zip'); names=z.namelist(); assert len(names)==len(set(names)); spec=json.loads(z.read('install/plugin-install.json')); assert spec['version']=='1.12.2' and len(spec['skills'])==9; assert sum(s['maturity']=='ga' for s in spec['skills'])==8; assert all(not n.startswith(('skills/frontier-finops/','docs/')) for n in names); expected={'README.md','MIT.md','THIRD-PARTY-NOTICES.md','manifest.json','color.png','outline.png','install/plugin-install.json','install/prepare_install.py'}; expected|={s['folder']+'/'+p for s in spec['skills'] for p in s['files']}; assert set(names)==expected; source={'manifest.json':'plugin/package/manifest.json','color.png':'plugin/package/color.png','outline.png':'plugin/package/outline.png'}; assert all(z.read(n)==Path(source.get(n,'plugin/'+n)).read_bytes() for n in names); out=Path('build/wiki-extracted-a'); assert not out.exists(); z.extractall(out); print('exact source/package inventory verified:',len(names))"
python build/wiki-extracted-a/install/prepare_install.py --root build/wiki-extracted-a --installed build/wiki-not-installed
```

Expected verified package, nine/eight GA, UX optional/no ack, Factory Preview,
no host install/sync verification, no saves/copy calls. Full inherited
installer tests cover staged whole-draft and installed equality/error cases.
If these ignored output roots already exist, choose fresh suffixes consistently;
do not clean another task's files.
- [ ] Run `python tools/selftest.py` and
  `python -B -m unittest tests.unit.test_factory_package -v`.
  These actual current tests independently build/extract the package and
  exercise installed scripts with no repository fallback. `tools/selftest.py`
  is repository tooling, not a packaged CLI and takes no package-root flag.
  Keep those existing extraction/customer-source regression checks unchanged
  apart from the approved finite-version expectations. No duplicate generic
  extraction/customer-repeat test is added. The actual parent repeat-build,
  all-source equality and extracted preflight recipes above remain mandatory
  final-head evidence, alongside Task 6 full-PNG and independent browser proof.
  Any difference is a real blocker; do not weaken tests or normalise it away.
- [ ] Repeat reference generation into two fresh ignored roots:
  `python tools/skill_brandkit.py --out build/wiki-reference-a`,
  `python tools/skill_brandkit.py --out build/wiki-reference-b`;
  compare the entire file maps with the same byte-map comparison command
  above using those roots. Both checks return zero; licence/manifest/18 images
  are identical, source input files unchanged.
- [ ] Run browser/full core and explicit UX fixtures through the existing
  site gates without making default site/gallery UX-inclusive:
  `python tools/dev.py site e2e`.
  Expected all existing L2 plus the new nine-image proof pass, no retries/
  unaccounted skips. Source-only finance tests stay source-qualified.
- [ ] Run `git --no-pager diff --check` and
  `git diff a1479f5792877ed06ebbe69d50797b026b69caa2 -- releases .github plugin/skills/frontier-agent-identity/kit plugin/skills/frontier-agent-identity/examples`.
  Expected whitespace clean and protected/producer/default paths no diff.
- [ ] Parent records actual native/local/CI distinctions, fresh source/
  licence/asset digests, image evidence, repeated package/extraction parity
  and genuine missing host/manual checks in Draft #109/SPRINT-016.
  Review against all AC-W108-01–08, obtain head-qualified human sign-off.
  No merge/tag/publication/workflow dispatch/settings/labels.

## Self-review and handoff

Spec sections 1–2 → Task 0 and approval boundary; section 3 → Task 1;
section 4–5 → Tasks 4–5/7; section 6 → Tasks 2–3/6/9;
section 7 → Tasks 1/8; section 8 acceptance → Tasks 1–9;
section 9 risks → input refusals, parity stop and parent review.
All new producer/checker helpers used above are defined in complete code.
JSON names agree (`native_icon`, `glyph`, `skills`, `svg`/`png`,
`path`/`sha256`/`bytes`); archive Preview is not UX maturity.
No new brand decision, renderer work or runtime dependency is required.
Static self-review also checked real Factory CLI names, the distinction
between actual 205/223 parity and a prospective-record digest, fixture-only stdin recipes,
manual literal-pin patches, inherited raster mutations/future refusal,
shared typed metadata helpers and explicit native icon extraction.
Task 4 image RED precedes generation; Task 7 uses the same test GREEN with
no artificial configuration. Existing package/source parity checks are
retained without a duplicate generic test. Wiki checks enforce meaningful
source/navigation topology, not blanket FinOps wording. Current finite
expectations, source/asset mapping and sprint's eight columns agree.
The parent reports successful proposal-head CI and a completed native
baseline (exit 0, ALL GATES PASSED; 1,257 passed / 4,513 subtests,
22 skips, 219 DOM). No command remains running and no baseline wait/restart
is needed before a later approved bump. This is unchanged product/proposal
evidence, not new wiki/brandkit acceptance. #8 is closed, while protected
legacy-routing guidance is not migration proof. No command execution or
passing revised-tree gate is claimed by this static review; exact plan
approval remains pending.

Plan approval/readiness, actual measurement and final verification remain
pending. Subagent-driven execution was already selected; ask the human for
**this exact plan's approval**, not a new execution-mode choice.
Do not dispatch until it is given. Planning itself does not run full gates.

### Planning-only validation and commit handoff

The parent must validate these planning edits using Task 0's isolated 3.11
environment. This worker could inspect metadata, sprint columns and links
but could not execute a gate. No prior intake test result is a result for
this new planning tree. Commands for the parent, not executed here:

```powershell
python tools/dev.py docs --strict
git --no-pager diff --check
Get-FileHash docs/plans/2026-12-05-wiki-skill-brandkit-plan.md -Algorithm SHA256
git add docs/ideas/2026-12-05-wiki-skill-brandkit.md docs/ideas/README.md docs/specs/2026-12-05-wiki-skill-brandkit-design.md docs/specs/README.md docs/plans/2026-12-05-wiki-skill-brandkit-plan.md docs/plans/README.md docs/sprints/SPRINT-016-wiki-skill-brandkit.md docs/sprints/README.md
git diff --cached --name-only
git commit -m "docs: formalise wiki and skill reference planning" -m "Refs #108. Record actual proposal design approval and subagent choice; exact detailed plan approval and readiness remain pending." -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

Expected strict docs `documentation check: 0 errors; external issue
existence/approval not verified`, clean whitespace and exactly the eight
allowed staged Markdown paths. If other changes are staged, stop before
commit and preserve parent work. Report the actual plan SHA256 and commit
to the human; no approval/Ready label, push or publication is part of this
handoff. Current no-executor result is **not performed**, not passed.

Final implementation validation commands, in this order, must be:

```text
python tools/dev.py docs --strict
python tools/dev.py check
```

Expected: strict docs zero errors; `check` ends **ALL GATES PASSED**.
A focused/browser/docs pass alone is not final acceptance or publication.
