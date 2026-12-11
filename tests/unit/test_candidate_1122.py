# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Exact 1.12.2 candidate boundaries; no installation or future inheritance."""
import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.unit import test_cowork_install as fixture
from tests.unit._util import ROOT, load


class Candidate1122(unittest.TestCase):
    names = (*fixture.CoworkInstall.names, "frontier-user-experience")
    make_package = fixture.CoworkInstall.make_package
    write_json = fixture.CoworkInstall.write_json
    invoke = fixture.CoworkInstall.invoke

    def setUp(self):
        fixture.CoworkInstall.setUp(self)
        self.package = self.base / "candidate"
        self.spec = self.make_package(self.package, version="1.12.2")
        row = self.spec["skills"][-1]
        row["maturity"] = "ga"
        path = self.package / row["folder"] / "SKILL.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "  maturity: preview", "  maturity: ga"), encoding="utf-8", newline="\n")
        row["files"] = self.installer.tree_hashes(path.parent)
        self.write_json(self.package / "install/plugin-install.json", self.spec)

    def test_exact_candidate_preflight_and_typed_tamper(self):
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        self.assertTrue(result["verified"])
        self.assertEqual(len(result["skills"]), 9)
        self.assertEqual(sum(row["maturity"] == "ga" for row in result["skills"]), 8)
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
                self.assertEqual(code, 1, result)
                self.assertFalse(result["verified"])
                self.assertEqual(result["copy_calls"], [])
                self.assertIn("User Experience is optional GA", result["preview_notice"])
        self.spec["skills"][-1] = original
        self.write_json(self.package / "install/plugin-install.json", self.spec)

    def test_finite_inventory_and_recursive_budget(self):
        self.assertIn("1.12.2", self.installer.FINITE_SKILLS)
        shipped = sorted("skills/" + name for name in self.names)
        source = shipped + ["skills/frontier-finops"]
        for version in ("1.12.1", "1.12.2"):
            with self.subTest(version=version):
                self.assertEqual(self.installer.FINITE_SKILLS[version],
                                 (frozenset(shipped), frozenset({"skills/frontier-finops"})))
                self.assertEqual(self.installer.skill_inventory_errors(
                    version, shipped, source, source_tree=True), [])
                self.assertEqual(self.installer.skill_inventory_errors(
                    version, shipped, shipped, source_tree=False), [])
                for listed, disk in (
                    (shipped[:-1], shipped), (shipped, shipped[:-1]),
                    (source, source), (shipped, shipped + ["skills/unknown"]),
                ):
                    with self.subTest(listed=listed, disk=disk):
                        self.assertTrue(self.installer.skill_inventory_errors(
                            version, listed, disk, source_tree=False))
        skill = self.package / "skills/frontier-agent-identity"
        for index in range(21):
            path = skill / "nested" / f"{index}.txt"
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(b"synthetic")
        errors = self.installer.skill_file_errors(
            skill, self.installer.tree_hashes(skill), "candidate")
        self.assertTrue(any("limit of 20" in error for error in errors), errors)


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
            with self.subTest(version=version):
                self.assertEqual(lib.maturity_errors(
                    "frontier-user-experience", dict(fields, version=version)), [])
        for version in ("1.12.0", "1.12.3", "1.13.1"):
            with self.subTest(version=version):
                self.assertTrue(lib.maturity_errors(
                    "frontier-user-experience", dict(fields, version=version)))

    def test_1122_raw_quote_source_and_packager_budget_gate(self):
        package = load("tools/build_package.py")
        checker = load("tools/check_repo.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            plugin = root / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            (root / "tools").mkdir()
            shutil.copyfile(ROOT / "tools/build_package.py", root / "tools/build_package.py")
            shutil.copyfile(ROOT / "tools/zip_stream.py", root / "tools/zip_stream.py")
            shutil.copyfile(ROOT / "CHANGELOG.md", root / "CHANGELOG.md")
            if json.loads((plugin / ".claude-plugin/plugin.json").read_bytes())["version"] != "1.12.2":
                load("tools/bump_version.py").bump(root, "1.12.2")
            workspace = plugin / "skills/frontier-workspace"
            if workspace.exists():
                shutil.rmtree(workspace)
                manifest_path = plugin / "package/manifest.json"
                manifest = json.loads(manifest_path.read_bytes())
                manifest["agentSkills"] = [row for row in manifest["agentSkills"]
                                           if row["folder"] != "skills/frontier-workspace"]
                manifest_path.write_text(json.dumps(manifest), encoding="utf-8", newline="\n")
            skill = plugin / "skills/frontier-agent-identity"
            for relative in (
                "kit/config/naming-profile.json",
                "kit/config/naming-profile.schema.json",
                "kit/scripts/naming_profile.py",
            ):
                (skill / relative).unlink()
            path = skill / "SKILL.md"
            original = path.read_text(encoding="utf-8")
            self.assertIn('  optional: "false"', original)
            self.assertEqual(len(checker.tree_hashes(skill)) - 1, 20)
            for mutation, diagnostic in (
                ("unquoted-optional", "quoted true/false"),
                ("21st-extra-file", "limit of 20"),
            ):
                with self.subTest(mutation=mutation):
                    if mutation == "unquoted-optional":
                        path.write_text(original.replace(
                            '  optional: "false"', "  optional: false"),
                            encoding="utf-8", newline="\n")
                    else:
                        path.write_text(original, encoding="utf-8", newline="\n")
                        (skill / "nested").mkdir()
                        (skill / "nested/over-budget.txt").write_bytes(b"synthetic extra")
                    with mock.patch.object(checker, "ROOT", root), \
                            mock.patch.object(checker, "PLUGIN", plugin), \
                            mock.patch.object(checker, "SKILLS", plugin / "skills"):
                        report = checker.Report()
                        checker.check_skills(report)
                    output = io.StringIO()
                    dist = root / "dist"
                    with mock.patch.object(package, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                        code = package.main(["--dist", str(dist)])
                    with self.subTest(gate="repo"):
                        self.assertTrue(any(diagnostic in error for error in report.errors), report.errors)
                    with self.subTest(gate="package"):
                        self.assertEqual(code, 1, output.getvalue())
                        self.assertIn(diagnostic, output.getvalue())
                    self.assertFalse(dist.exists())

