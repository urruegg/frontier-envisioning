# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""The 2.0 package registers one Software Factory identity and finite maturity."""
import contextlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from tests.unit._util import ROOT, load


class SoftwareFactoryInstall(unittest.TestCase):
    def test_current_catalogues_and_claims_stop_at_c2_refusal(self):
        current_docs = (
            "README.md",
            "docs/wiki/README.md",
            "docs/wiki/skills/README.md",
            "docs/brandkit/README.md",
        )
        for relative in current_docs:
            with self.subTest(relative=relative):
                text = (ROOT / relative).read_text(encoding="utf-8")
                self.assertIn("frontier-software-factory", text)
                self.assertNotIn("frontier-agent-factory](frontier-agent-factory.md)", text)
        claim_inputs = (
            "plugin/skills/frontier-software-factory/SKILL.md",
            "plugin/README.md",
            "plugin/package/manifest.json",
            "plugin/install/prepare_install.py",
            "plugin/skills/frontier-software-factory/scripts/export_factory.py",
            "tools/build_release.py",
        )
        for relative in claim_inputs:
            with self.subTest(relative=relative):
                text = (ROOT / relative).read_text(encoding="utf-8").lower()
                self.assertNotIn("requirements package export is the default", text)
                self.assertNotIn("exports explicitly reviewed requirements packages", text)
                self.assertNotIn("routes reviewed requirements packages", text)
                self.assertNotIn("software factory 2.0 exports", text)
        design = (ROOT / "docs/solution-design.md").read_text(encoding="utf-8")
        self.assertIn("FACTORY_BOOTSTRAP_UNAVAILABLE", design)
        self.assertNotIn("python <installed-skill>\\scripts\\export_factory.py --request", design)

    def test_current_source_claims_distinguish_active_routes_from_blocked_bootstrap(self):
        manifest = (ROOT / "plugin/package/manifest.json").read_text(
            encoding="utf-8"
        )
        installer = (ROOT / "plugin/install/prepare_install.py").read_text(
            encoding="utf-8"
        )
        refusal = (
            ROOT / "plugin/skills/frontier-software-factory/scripts/export_factory.py"
        ).read_text(encoding="utf-8")
        for text in (manifest, installer, refusal):
            text = " ".join(text.replace('"', " ").split())
            self.assertIn("P1 Requirements Package export and P3 explicit legacy migration are active", text)
            self.assertIn("legacy repository bootstrap remains unavailable", text)
            self.assertNotIn(
                "Requirements Package export and bootstrap require later contracts",
                text,
            )
        install = json.loads(
            (ROOT / "plugin/install/plugin-install.json").read_text(encoding="utf-8")
        )
        factory = next(
            row for row in install["skills"]
            if row["name"] == "frontier-software-factory"
        )
        self.assertIn("scripts/export_requirements.py", factory["files"])
        self.assertIn("scripts/migrate_requirements.py", factory["files"])

    def test_software_factory_skill_starts_with_refusal_before_historical_steps(self):
        skill = (ROOT / "plugin/skills/frontier-software-factory/SKILL.md").read_text(
            encoding="utf-8"
        )
        refusal = skill.index("## Bootstrap refusal")
        self.assertLess(
            refusal,
            skill.index("The retained 1.11.0 distribution"),
        )
        self.assertLess(
            refusal,
            skill.index("## Historical 1.x reference only"),
        )
        active_prefix = skill[:skill.index("## Historical 1.x reference only")]
        self.assertIn("FACTORY_BOOTSTRAP_UNAVAILABLE", active_prefix)
        self.assertNotIn("## Step 1: Locate", active_prefix)
        self.assertNotIn("## Step 2: Discover", active_prefix)
        self.assertNotIn("Only after output actually exists", active_prefix)

    def test_explicit_legacy_migration_routes_without_enabling_bootstrap(self):
        skill = (ROOT / "plugin/skills/frontier-software-factory/SKILL.md").read_text(
            encoding="utf-8"
        )
        migration = skill.index("## Explicit legacy migration")
        self.assertLess(
            migration,
            skill.index("## Historical 1.x reference only"),
        )
        active = skill[:skill.index("## Historical 1.x reference only")]
        self.assertIn("references/migration.md", active)
        self.assertIn(
            "scripts/migrate_requirements.py",
            active,
        )
        self.assertIn(
            "Never use migration as a default, live, repository or bootstrap route.",
            active,
        )
        self.assertIn("FACTORY_BOOTSTRAP_UNAVAILABLE", active)
        self.assertNotIn(
            "Requirements Package export and bootstrap require later contracts.",
            active,
        )

    def test_active_routing_docs_and_wiki_state_use_c2_refusal_boundary(self):
        active = (
            "plugin/skills/frontier-blueprint/SKILL.md",
            "plugin/skills/frontier-envisioning/SKILL.md",
            "plugin/skills/frontier-solution-design/SKILL.md",
            "plugin/skills/frontier-user-experience/SKILL.md",
            "docs/getting-started.md",
            "plugin/README.md",
            "docs/wiki/installation.md",
            "docs/wiki/overview.md",
            "README.md",
            "docs/starter-prompts.md",
            "plugin/skills/frontier-software-factory/scripts/export_factory.py",
        )
        for relative in active:
            with self.subTest(relative=relative):
                text = (ROOT / relative).read_text(encoding="utf-8")
                self.assertIn("FACTORY_BOOTSTRAP_UNAVAILABLE", text)
                self.assertIn("frontier-software-factory", text)
        for relative in (
            "plugin/skills/frontier-envisioning/SKILL.md",
            "plugin/skills/frontier-user-experience/SKILL.md",
            "docs/getting-started.md",
            "plugin/README.md",
            "docs/wiki/installation.md",
            "docs/wiki/overview.md",
            "README.md",
            "docs/starter-prompts.md",
            "plugin/skills/frontier-software-factory/scripts/export_factory.py",
        ):
            with self.subTest(no_old_active_claim=relative):
                text = (ROOT / relative).read_text(encoding="utf-8")
                self.assertNotIn("full starter-repository ZIP producer", text)
                self.assertNotIn(
                    "python <installed-skill>\\scripts\\export_factory.py --request",
                    text,
                )
                self.assertNotIn("offline producer, skill procedure and registration are implemented", text)
                self.assertNotIn("Validate local reviewed inputs and atomically export", text)
                self.assertNotIn("Factory is source handover, not a business runtime", text)
                self.assertNotIn("Factory is optional Preview for an explicit starter-repository ZIP request", text)
        installation = (ROOT / "docs/wiki/installation.md").read_text(encoding="utf-8")
        self.assertIn("working/frontier-software-factory", installation)
        overview = (ROOT / "docs/wiki/overview.md").read_text(encoding="utf-8")
        self.assertIn("Current 2.0.0 source", overview)
        self.assertIn("Historical published 1.13.0", overview)

    def build_package(self, root):
        package = load("tools/build_package.py")
        output = io.StringIO()
        dist = root / "dist"
        with contextlib.redirect_stdout(output):
            code = package.main(["--dist", str(dist)])
        self.assertEqual(code, 0, output.getvalue())
        return dist / "frontier-envisioning-plugin-2.0.0.zip"

    def test_built_inventory_has_ten_skills_eight_ga_and_one_factory_identity(self):
        with tempfile.TemporaryDirectory() as directory:
            archive_path = self.build_package(Path(directory))
            with zipfile.ZipFile(archive_path) as archive:
                inventory = json.loads(archive.read("install/plugin-install.json"))
            names = {row["name"] for row in inventory["skills"]}
            self.assertEqual(inventory["version"], "2.0.0")
            self.assertEqual(names, {
                "frontier-envisioning",
                "frontier-context-discovery",
                "frontier-blueprint",
                "frontier-solution-design",
                "frontier-agent-identity",
                "frontier-value-case",
                "frontier-process",
                "frontier-software-factory",
                "frontier-user-experience",
                "frontier-workspace",
            })
            self.assertNotIn("frontier-agent-factory", names)
            self.assertNotIn("frontier-finops", names)
            self.assertEqual(len(names), 10)
            self.assertEqual(
                sum(row["maturity"] == "ga" for row in inventory["skills"]), 8
            )
            self.assertEqual(
                {row["name"] for row in inventory["skills"]
                 if row["maturity"] == "preview"},
                {"frontier-software-factory", "frontier-workspace"},
            )
            optional = {
                "frontier-process",
                "frontier-software-factory",
                "frontier-user-experience",
                "frontier-workspace",
            }
            for row in inventory["skills"]:
                self.assertIs(row["optional"], row["name"] in optional)
                self.assertIs(row["requires_preview_ack"], False)

    def test_installer_reports_old_copy_for_human_removal_in_package_and_staged_modes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            archive_path = self.build_package(root)
            package = root / "installed-package"
            with zipfile.ZipFile(archive_path) as archive:
                archive.extractall(package)
            installed = root / "user-skills"
            old = installed / "frontier-agent-factory/SKILL.md"
            old.parent.mkdir(parents=True)
            old.write_text(
                '---\nname: frontier-agent-factory\nmetadata:\n'
                '  version: "1.13.0"\n---\nLegacy installed copy.\n',
                encoding="utf-8",
            )
            old_bytes = old.read_bytes()
            finops = installed / "frontier-finops/SKILL.md"
            finops.parent.mkdir(parents=True)
            finops.write_text(
                '---\nname: frontier-finops\nmetadata:\n'
                '  version: "1.10.1"\n---\nLegacy installed FinOps copy.\n',
                encoding="utf-8",
            )
            finops_bytes = finops.read_bytes()
            working = root / "working"
            for path in (package / "skills").iterdir():
                shutil.copytree(path, working / path.name, dirs_exist_ok=True)
            for staged in (None, working):
                command = [
                    sys.executable, "-S", "-B",
                    str(package / "install/prepare_install.py"),
                    "--root", str(package), "--installed", str(installed),
                ]
                if staged is not None:
                    command += ["--staged-root", str(staged)]
                run = subprocess.run(
                    command, cwd=root, capture_output=True, text=True,
                    encoding="utf-8", check=False,
                )
                self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
                report = json.loads(run.stdout)
                self.assertFalse(report["verified"])
                self.assertTrue(report["package_verified"])
                self.assertIs(report["staged_verified"], staged is not None)
                self.assertEqual(report["copy_calls"], [])
                migrations = report["installed_migrations"]
                self.assertEqual(
                    {row["name"] for row in migrations},
                    {"frontier-agent-factory", "frontier-finops"},
                )
                self.assertTrue(all(row["status"] == "requires_human_migration"
                                    for row in migrations))
                factory = next(row for row in migrations
                               if row["name"] == "frontier-agent-factory")
                self.assertEqual(factory["installed_version"], "1.13.0")
                self.assertIn("must inspect and explicitly migrate or remove",
                              factory["action"])
                self.assertTrue(report["migration_required"])
                self.assertTrue(any("human migration" in blocker
                                    for blocker in report["blockers"]))
                self.assertIn("Do not save", report["after_install"])
                self.assertFalse(any("frontier-agent-factory" in call
                                     for call in report["copy_calls"]))
                self.assertEqual(old.read_bytes(), old_bytes)
                self.assertEqual(finops.read_bytes(), finops_bytes)

    def test_old_bootstrap_entry_refuses_statically_before_input_reads_or_writes(self):
        from tests.unit._util import ROOT
        missing = Path(ROOT) / "does-not-exist"
        output = missing / "factory.zip"
        run = subprocess.run(
            [
                sys.executable, "-S", "-B",
                str(ROOT / "plugin/skills/frontier-software-factory/scripts/export_factory.py"),
                "--request", str(missing / "request.json"),
                "--template", str(missing / "template.zip"),
                "--source-root", str(missing / "source"),
                "--baseline-root", str(missing / "baseline"),
                "--out", str(output),
            ],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
        self.assertEqual(json.loads(run.stdout), {
            "error": "FACTORY_BOOTSTRAP_UNAVAILABLE",
            "guidance": (
                "Legacy repository bootstrap is unavailable in Software Factory 2.0. "
                "P1 Requirements Package export and P3 explicit legacy migration are active; legacy "
                "repository bootstrap remains unavailable pending an actual renamed "
                "receiver and T2 validation."
            ),
        })
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
