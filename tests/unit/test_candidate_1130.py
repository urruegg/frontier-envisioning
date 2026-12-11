# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Finite 1.13.0 metadata, distribution and source guards."""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.unit import test_cowork_install as fixture
from tests.unit._util import ROOT, load


class Candidate1130(unittest.TestCase):
    names = (*fixture.CoworkInstall.names,
             "frontier-user-experience", "frontier-workspace")
    make_package = fixture.CoworkInstall.make_package
    write_json = fixture.CoworkInstall.write_json
    invoke = fixture.CoworkInstall.invoke

    def setUp(self):
        fixture.CoworkInstall.setUp(self)
        self.package = self.base / "candidate-1130"
        self.spec = self.make_package(self.package, version="1.13.0")
        for row in self.spec["skills"]:
            preview = row["name"] in {"frontier-agent-factory", "frontier-workspace"}
            optional = row["name"] in {
                "frontier-process", "frontier-agent-factory",
                "frontier-user-experience", "frontier-workspace",
            }
            row.update(maturity="preview" if preview else "ga",
                       optional=optional, requires_preview_ack=False)
            text = "---\nname: " + row["name"] + "\nmetadata:\n"
            text += '  version: "1.13.0"\n'
            text += "  maturity: " + row["maturity"] + "\n"
            text += '  optional: "' + str(optional).lower() + '"\n'
            text += '  requires_preview_ack: "false"\n---\nSynthetic skill.\n'
            path = self.package / row["folder"] / "SKILL.md"
            path.write_text(text, encoding="utf-8", newline="\n")
            row["files"] = self.installer.tree_hashes(path.parent)
        self.write_json(self.package / "install/plugin-install.json", self.spec)

    def test_exact_ten_eight_ga_two_preview_and_no_install_claim(self):
        shipped = frozenset("skills/" + name for name in self.names)
        self.assertEqual(self.installer.FINITE_SKILLS.get("1.13.0"),
                         (shipped, frozenset({"skills/frontier-finops"})))
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        self.assertEqual(len(result["skills"]), 10)
        self.assertEqual(sum(row["maturity"] == "ga" for row in result["skills"]), 8)
        self.assertEqual({row["name"] for row in result["skills"]
                          if row["maturity"] == "preview"},
                         {"frontier-agent-factory", "frontier-workspace"})
        self.assertEqual(result["copy_calls"], [])
        self.assertEqual(result["installation"], "not-verified")
        self.assertIn("Workspace is optional Preview", result["preview_notice"])

    def test_workspace_typed_tamper_and_future_refusal(self):
        old = self.spec["skills"][-1].copy()
        for key, value in (("maturity", "ga"), ("optional", False),
                           ("optional", 1), ("requires_preview_ack", True),
                           ("requires_preview_ack", 0)):
            with self.subTest(key=key, value=value):
                self.spec["skills"][-1] = dict(old, **{key: value})
                self.write_json(self.package / "install/plugin-install.json", self.spec)
                code, result = self.invoke()
                self.assertNotEqual(code, 0)
                self.assertEqual(result["copy_calls"], [])
        self.assertNotIn("1.13.1", self.installer.FINITE_SKILLS)
        self.assertTrue(self.installer.skill_inventory_errors(
            "1.13.1", list(self.installer.RELEASE_SKILLS_1122),
            list(self.installer.RELEASE_SKILLS_1122), source_tree=False))

    def test_actual_installer_refuses_unnamed_future_profile_without_workspace(self):
        self.names = (*fixture.CoworkInstall.names, "frontier-user-experience")
        for version in ("1.12.3", "1.13.1"):
            with self.subTest(version=version):
                self.package = self.base / ("future-" + version)
                self.spec = self.make_package(self.package, version=version)
                code, result = self.invoke()
                self.assertNotEqual(code, 0, result)
                self.assertEqual(result["copy_calls"], [])

    def test_isolated_installer_refuses_huge_canonical_components_as_json(self):
        huge = "9" * 5000
        for version in (huge + ".0.0", "1." + huge + ".0", "1.11." + huge):
            with self.subTest(component_lengths=[len(part) for part in version.split(".")]):
                self.spec["version"] = version
                self.write_json(self.package / "install/plugin-install.json", self.spec)
                before = {path.relative_to(self.package): path.read_bytes()
                          for path in self.package.rglob("*") if path.is_file()}
                result = subprocess.run(
                    [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
                     str(ROOT / "plugin/install/prepare_install.py"),
                     "--root", str(self.package), "--installed", str(self.base / "empty")],
                    cwd=self.base, env={key: value for key, value in os.environ.items()
                                        if key not in {"PYTHONPATH", "PYTHONHOME"}},
                    capture_output=True, text=True, encoding="utf-8", timeout=30)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stderr, "", result.stderr)
                self.assertTrue(result.stdout.lstrip().startswith("{"),
                                "Installer must emit a structured preflight refusal")
                report = json.loads(result.stdout)
                self.assertFalse(report["verified"])
                self.assertEqual(report["copy_calls"], [])
                self.assertEqual(report["installation"], "not-verified")
                self.assertIn("unsupported finite skill inventory version", report["problems"])
                self.assertFalse((self.base / "empty").exists())
                self.assertEqual(before, {path.relative_to(self.package): path.read_bytes()
                                          for path in self.package.rglob("*") if path.is_file()})

    def test_canonical_comparison_keeps_legacy_floor_and_named_future_refusal(self):
        huge = "9" * 5000
        cases = (
            ("0." + huge + ".0", False), ("1.0." + huge, False),
            ("1.10." + huge, False), ("1.11." + huge, True),
            (huge + ".0.0", True), ("1." + huge + ".0", True),
            ("1.10.999", False), ("1.11.0", False), ("1.11.1", False),
            ("1.12.0", False), ("1.12.1", False), ("1.12.2", False),
            ("1.13.0", False), ("1.11.2", True), ("1.12.3", True),
            ("1.13.1", True), ("2.0.0", False), ("01.11.0", False),
        )
        for version, expected in cases:
            with self.subTest(component_lengths=[len(part) for part in version.split(".")],
                              expected=expected):
                try:
                    actual = self.installer.unsupported_inventory_version(version)
                except ValueError as error:
                    self.fail(f"Canonical comparison converted an unbounded component: {error}")
                self.assertIs(actual, expected)


class Maturity1130(unittest.TestCase):
    def test_named_ux_ga_and_workspace_preview_only(self):
        lib = load("tools/fe_lib.py")
        ga = {"maturity": "ga", "optional": True, "requires_preview_ack": False}
        preview = dict(ga, maturity="preview")
        for version in ("1.12.1", "1.12.2", "1.13.0"):
            self.assertEqual(lib.maturity_errors(
                "frontier-user-experience", dict(ga, version=version)), [])
        self.assertEqual(lib.maturity_errors(
            "frontier-user-experience", dict(ga, version="2.0.0")), [])
        self.assertEqual(lib.maturity_errors(
            "frontier-user-experience", dict(preview, version="1.12.0")), [])
        self.assertTrue(lib.maturity_errors(
            "frontier-user-experience", dict(ga, version="1.13.1")))
        self.assertEqual(lib.maturity_errors(
            "frontier-workspace", dict(preview, version="1.13.0")), [])
        self.assertEqual(lib.maturity_errors(
            "frontier-workspace", dict(preview, version="2.0.0")), [])
        for version in ("1.12.0", "1.12.2", "1.13.1"):
            self.assertTrue(lib.maturity_errors(
                "frontier-workspace", dict(preview, version=version)))
        bundle = load("tools/build_release.py")
        self.assertIn("ten skills", bundle.skill_notice("1.13.0"))
        self.assertIn("eight GA", bundle.skill_notice("1.13.0"))
        self.assertIn("Workspace", bundle.skill_notice("1.13.0"))
        self.assertEqual(bundle.skill_notice("1.12.2"), bundle.SKILL_NOTICE_1121)
        self.assertEqual(bundle.skill_notice("1.12.0"), bundle.LEGACY_SKILL_NOTICE)
        self.assertEqual(bundle.skill_notice("1.13.1"), bundle.LEGACY_SKILL_NOTICE)

    def test_workspace_quote_and_recursive_budget_before_dist_writes(self):
        package = load("tools/build_package.py")
        checker = load("tools/check_repo.py")
        for mutation, diagnostic in (
            ("unquoted-optional", "quoted true/false"),
            ("21st-extra-file", "limit of 20"),
        ):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                plugin = root / "plugin"
                shutil.copytree(ROOT / "plugin", plugin)
                (root / "tools").mkdir()
                for name in ("build_package.py", "zip_stream.py"):
                    shutil.copyfile(ROOT / "tools" / name, root / "tools" / name)
                shutil.copyfile(ROOT / "CHANGELOG.md", root / "CHANGELOG.md")
                if json.loads((plugin / ".claude-plugin/plugin.json").read_bytes())["version"] != "1.13.0":
                    load("tools/bump_version.py").bump(root, "1.13.0")
                skill = plugin / "skills/frontier-workspace"
                skill.mkdir(exist_ok=True)
                path = skill / "SKILL.md"
                path.write_text(
                    '---\nname: frontier-workspace\ndescription: |\n'
                    '  Synthetic offline Workspace. Use when asked to "plan workspace".\n'
                    '  Do NOT use for other tasks.\nlicense: MIT\nmetadata:\n'
                    '  version: "1.13.0"\n  plugin: frontier-envisioning\n'
                    '  maturity: preview\n  optional: "true"\n'
                    '  requires_preview_ack: "false"\n---\nSynthetic fixture.\n',
                    encoding="utf-8", newline="\n")
                manifest_path = plugin / "package/manifest.json"
                manifest = json.loads(manifest_path.read_bytes())
                if not any(row["folder"] == "skills/frontier-workspace"
                           for row in manifest["agentSkills"]):
                    manifest["agentSkills"].append({"folder": "skills/frontier-workspace"})
                manifest_path.write_text(json.dumps(manifest), encoding="utf-8", newline="\n")
                if mutation == "unquoted-optional":
                    path.write_text(path.read_text(encoding="utf-8").replace(
                        '  optional: "true"', "  optional: true"), encoding="utf-8", newline="\n")
                else:
                    # Count recursive extras, excluding only the root SKILL.md.
                    (skill / "nested").mkdir(exist_ok=True)
                    existing = len(checker.tree_hashes(skill)) - 1
                    for index in range(21 - existing):
                        (skill / "nested" / f"extra-{index}.txt").write_bytes(b"synthetic")
                    self.assertEqual(len(checker.tree_hashes(skill)) - 1, 21)
                with mock.patch.object(checker, "ROOT", root), \
                        mock.patch.object(checker, "PLUGIN", plugin), \
                        mock.patch.object(checker, "SKILLS", plugin / "skills"):
                    report = checker.Report()
                    checker.check_skills(report)
                output = io.StringIO()
                dist = root / "dist"
                with mock.patch.object(package, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                    code = package.main(["--dist", str(dist)])
                self.assertTrue(any(diagnostic in error for error in report.errors), report.errors)
                self.assertEqual(code, 1, output.getvalue())
                self.assertIn(diagnostic, output.getvalue())
                self.assertFalse(dist.exists())
