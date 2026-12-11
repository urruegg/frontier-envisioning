# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Synthetic whole-draft preflights; no production goldens or host installation."""
import contextlib
import hashlib
import io
import json
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from tests.unit._util import load


class CoworkInstall(unittest.TestCase):
    names = (
        "frontier-envisioning", "frontier-context-discovery", "frontier-blueprint",
        "frontier-solution-design", "frontier-agent-identity", "frontier-value-case",
        "frontier-process", "frontier-agent-factory",
    )

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.installer = load("plugin/install/prepare_install.py")
        self.package = self.base / "pkg"
        self.installed = self.base / "installed"
        self.spec = self.make_package(self.package)

    def make_package(self, root, version="1.11.1", extras=1):
        rows = []
        for name in self.names:
            skill = root / "skills" / name
            skill.mkdir(parents=True)
            fields = {
                "maturity": ("preview" if name == "frontier-finops"
                             else "ga" if name == "frontier-user-experience" and version in {
                                 "1.12.1", "1.12.2", "1.13.0", "2.0.0",
                             }
                             else "preview" if name in {"frontier-agent-factory", "frontier-user-experience", "frontier-workspace"}
                             else "ga"),
                "optional": name in {
                    "frontier-finops", "frontier-agent-factory", "frontier-process",
                    "frontier-user-experience", "frontier-workspace",
                },
                "requires_preview_ack": name == "frontier-finops",
            }
            text = f'---\nname: {name}\nmetadata:\n  version: "{version}"\n'
            text += "".join(
                f"  {key}: {str(value).lower()}\n" for key, value in fields.items()
            ) + "---\nSynthetic offline skill.\n"
            (skill / "SKILL.md").write_text(text, encoding="utf-8", newline="\n")
            for index in range(extras):
                path = skill / "references" / f"sample-{index}.md"
                path.parent.mkdir(exist_ok=True)
                path.write_text(f"Sample {index}\n", encoding="utf-8", newline="\n")
            files = {
                path.relative_to(skill).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in sorted(skill.rglob("*")) if path.is_file()
            }
            rows.append({"name": name, "folder": f"skills/{name}", "files": files, **fields})
        spec = {
            "schema": "frontier-plugin-install/1.0", "plugin": "frontier-envisioning",
            "display_name": "Frontier Envisioning", "version": version,
            "skills": rows, "start_prompts": ["Start a synthetic engagement"],
        }
        (root / "install").mkdir()
        self.write_json(root / "install/plugin-install.json", spec)
        self.write_json(root / "manifest.json", {
            "version": version, "agentSkills": [{"folder": row["folder"]} for row in rows],
        })
        return spec

    def test_1120_adds_only_optional_preview_ux_without_financial_acknowledgement(self):
        self.names = (*self.names, "frontier-user-experience")
        self.package = self.base / "ux-package"
        spec = self.make_package(self.package, version="1.12.0")
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        self.assertEqual(len(result["skills"]), 9)
        ux = next(row for row in result["skills"] if row["name"] == "frontier-user-experience")
        self.assertEqual(ux["maturity"], "preview")
        self.assertIs(ux["optional"], True)
        self.assertIs(ux["requires_preview_ack"], False)
        self.assertNotIn("frontier-finops", {row["name"] for row in result["skills"]})
        self.assertEqual(result["copy_calls"], [])
        row = spec["skills"][-1]
        for key, value in (("optional", False), ("requires_preview_ack", True),
                           ("optional", 1), ("requires_preview_ack", 0), ("maturity", "ga")):
            with self.subTest(key=key, value=value):
                changed = dict(row, **{key: value})
                spec["skills"][-1] = changed
                self.write_json(self.package / "install/plugin-install.json", spec)
                code, result = self.invoke()
                self.assert_rejected(code, result, "current UX must")
                self.assertIn("User Experience is optional Preview", result["preview_notice"])
        spec["skills"][-1] = row

    def test_1121_promotes_only_optional_ux_and_retains_historical_preview_contract(self):
        self.names = (*self.names, "frontier-user-experience")
        self.package = self.base / "ga-package"
        spec = self.make_package(self.package, version="1.12.1")
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        self.assertEqual(len(result["skills"]), 9)
        self.assertEqual(sum(row["maturity"] == "ga" for row in result["skills"]), 8)
        ux = next(row for row in result["skills"] if row["name"] == "frontier-user-experience")
        factory = next(row for row in result["skills"] if row["name"] == "frontier-agent-factory")
        self.assertEqual(ux["maturity"], "ga")
        self.assertIs(ux["optional"], True)
        self.assertIs(ux["requires_preview_ack"], False)
        self.assertEqual(factory["maturity"], "preview")
        self.assertIn("User Experience is optional GA", result["preview_notice"])
        self.assertNotIn("User Experience is optional Preview", result["preview_notice"])
        self.assertEqual(result["copy_calls"], [])
        row = spec["skills"][-1]
        for key, value in (("maturity", "preview"), ("optional", False),
                           ("requires_preview_ack", True), ("optional", 1),
                           ("requires_preview_ack", 0)):
            with self.subTest(key=key, value=value):
                spec["skills"][-1] = dict(row, **{key: value})
                self.write_json(self.package / "install/plugin-install.json", spec)
                code, result = self.invoke()
                self.assert_rejected(code, result, "current UX must")
                self.assertIn("User Experience is optional GA", result["preview_notice"])

    def write_json(self, path, value):
        path.write_text(json.dumps(value), encoding="utf-8", newline="\n")

    def snapshot(self):
        return {
            path.relative_to(self.base).as_posix(): path.read_bytes() if path.is_file() else None
            for path in sorted(self.base.rglob("*"))
        }

    def invoke(self, root=None, staged=None):
        args = ["--root", str(self.package if root is None else root),
                "--installed", str(self.installed)]
        if staged is not None:
            args += ["--staged-root", str(staged)]
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
            try:
                code = self.installer.main(args)
            except SystemExit as error:
                return error.code, {"verified": False, "copy_calls": [],
                                    "problems": ["CLI rejected requested preflight"]}
        return code, json.loads(output.getvalue())

    def test_package_only_never_claims_installation_or_authorises_saves(self):
        before = self.snapshot()
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        self.assertTrue(result["verified"])
        self.assertEqual(result["copy_calls"], [])
        self.assertEqual(result["schema"], "frontier-cowork-preflight/1.0")
        self.assertEqual(result["phase"], "package")
        self.assertTrue(result["package_verified"])
        self.assertFalse(result["staged_verified"])
        self.assertEqual(result["installation"], "not-verified")
        self.assertEqual(result["onedrive_sync"], "not-verified")
        self.assertNotIn("Installed", result["after_install"])
        self.assertIn("staging", result["after_install"].lower())
        self.assertIn("before any save", result["after_install"].lower())
        self.assertEqual(len(result["skills"]), 8)
        for skill in result["skills"]:
            self.assertIsNone(skill["source"])
            self.assertEqual(skill["package_source"],
                             str((self.package / "skills" / skill["name"]).resolve()))
            self.assertEqual(skill["files"], 2)
            self.assertEqual(skill["status"], "new")
            self.assertIsNone(skill["installed_version"])
            self.assertIs(skill["installed_equal"], False)
            self.assertTrue(skill["installed_problems"])
        self.assertEqual(self.snapshot(), before)
        self.assertFalse(self.installed.exists())

    def test_explicit_missing_root_never_substitutes_the_installers_package(self):
        before = self.snapshot()
        missing = self.base / "not-extracted"
        with mock.patch.object(self.installer, "__file__",
                               str(self.package / "install/prepare_install.py")):
            code, result = self.invoke(root=missing)
        self.assertEqual(code, 2, result)
        self.assertFalse(result["verified"])
        self.assertFalse(result["package_verified"])
        self.assertEqual(result["copy_calls"], [])
        self.assertTrue(any(str(missing) in reason for reason in result["problems"]))
        self.assertEqual(self.snapshot(), before)
        self.assertFalse(missing.exists())

    def test_explicit_root_without_inventory_never_falls_back_to_installer_package(self):
        empty = self.base / "explicit-empty-root"
        empty.mkdir()
        script = self.package / "install/prepare_install.py"
        script.write_bytes((Path(__file__).resolve().parents[2] / "plugin/install/prepare_install.py").read_bytes())
        run = subprocess.run(
            [
                sys.executable, "-S", "-B", str(script),
                "--root", str(empty), "--installed", str(self.installed),
            ],
            cwd=self.base, capture_output=True, text=True, encoding="utf-8",
            check=False,
        )
        self.assertEqual(run.returncode, 2, run.stdout + run.stderr)
        report = json.loads(run.stdout)
        self.assertFalse(report["verified"])
        self.assertEqual(report["skills"], [])
        self.assertEqual(report["copy_calls"], [])
        self.assertTrue(any("install/plugin-install.json" in reason
                            for reason in report["problems"]))

    def test_finite_110_profile_refuses_coherent_subsets_and_metadata_drift(self):
        self.names = (
            "frontier-envisioning", "frontier-context-discovery", "frontier-blueprint",
            "frontier-solution-design", "frontier-agent-identity", "frontier-value-case",
            "frontier-finops", "frontier-process",
        )
        expected = {"skills/" + name for name in self.names}
        for version in ("1.10.0", "1.10.1"):
            with self.subTest(version=version), tempfile.TemporaryDirectory() as directory:
                root = Path(directory) / "package"
                spec = self.make_package(root, version=version)
                self.package = root
                code, report = self.invoke()
                self.assertEqual(code, 0, report)
                self.assertEqual(
                    self.installer.FINITE_SKILLS[version],
                    (expected, frozenset()),
                )

                duplicate = list(spec["skills"])
                duplicate.append(dict(spec["skills"][0]))
                duplicate_spec = dict(spec, skills=duplicate)
                self.write_json(root / "install/plugin-install.json", duplicate_spec)
                code, report = self.invoke()
                self.assertEqual(code, 1, report)
                self.assertTrue(any("duplicate registered skill" in reason
                                    for reason in report["problems"]), report)

                metadata = dict(spec)
                metadata["skills"] = [dict(row) for row in spec["skills"]]
                finops = next(row for row in metadata["skills"]
                              if row["name"] == "frontier-finops")
                finops["requires_preview_ack"] = False
                self.write_json(root / "install/plugin-install.json", metadata)
                code, report = self.invoke()
                self.assertEqual(code, 1, report)
                self.assertTrue(any("FinOps" in reason or "metadata differs" in reason
                                    for reason in report["problems"]), report)

                self.write_json(root / "install/plugin-install.json", spec)
                manifest = {
                    "version": version,
                    "agentSkills": [{"folder": row["folder"]} for row in spec["skills"]],
                }
                manifest["agentSkills"].append(dict(manifest["agentSkills"][0]))
                self.write_json(root / "manifest.json", manifest)
                code, report = self.invoke()
                self.assertEqual(code, 1, report)
                self.assertTrue(any("duplicate registered skill" in reason
                                    for reason in report["problems"]), report)

                subset = dict(spec)
                subset["skills"] = list(spec["skills"][:-1])
                self.write_json(root / "install/plugin-install.json", subset)
                shutil.rmtree(root / "skills/frontier-process")
                self.write_json(root / "manifest.json", {
                    "version": version,
                    "agentSkills": [{"folder": row["folder"]} for row in subset["skills"]],
                })
                code, report = self.invoke()
                self.assertEqual(code, 1, report)
                self.assertTrue(any("frontier-process" in reason
                                    for reason in report["problems"]), report)
                self.assertEqual(report["copy_calls"], [])

        for version in ("1.10.0", "1.10.1"):
            self.assertFalse(self.installer.unsupported_inventory_version(version))
        self.assertTrue(self.installer.unsupported_inventory_version("1.10.2"))

    def stage(self, package=None, working=None):
        package = self.package if package is None else package
        working = self.base / "working" if working is None else working
        working.mkdir(parents=True, exist_ok=True)
        for name in self.names:
            shutil.copytree(package / "skills" / name, working / name, dirs_exist_ok=True)
        return working

    def assert_rejected(self, code, result, reason):
        self.assertEqual(code, 1, result)
        self.assertFalse(result["verified"])
        self.assertEqual(result["copy_calls"], [])
        self.assertTrue(any(reason in problem for problem in result["problems"]), result)
        self.assertTrue(all(row["source"] is None for row in result["skills"]))
        self.assertEqual(result["installation"], "not-verified")
        self.assertEqual(result["onedrive_sync"], "not-verified")

    def test_all_eight_exact_whole_drafts_authorise_only_flat_guidance(self):
        working = self.stage()
        before = self.snapshot()
        code, result = self.invoke(staged=working)
        self.assertEqual(code, 0, result)
        self.assertEqual(result["phase"], "staged")
        self.assertTrue(result["package_verified"])
        self.assertTrue(result["staged_verified"])
        self.assertEqual(result["installation"], "not-verified")
        self.assertEqual(result["onedrive_sync"], "not-verified")
        self.assertEqual(len(result["copy_calls"]), 8)
        self.assertNotIn("Installed", result["after_install"])
        for name, row, call in zip(self.names, result["skills"], result["copy_calls"]):
            self.assertEqual(row["source"], f"working/{name}")
            self.assertEqual(row["destination"], f"skills/{name}")
            self.assertEqual(row["files"], 2)
            self.assertEqual(call, f'CopyArtifact(surface="user", source="working/{name}", '
                             f'destination="skills/{name}", recursive=true, overwrite=true)  # expect copied=2')
        self.assertEqual(self.snapshot(), before)

    def test_any_missing_stale_extra_cache_or_misnamed_draft_withholds_every_call(self):
        name = self.names[-1]
        for mutation, reason in (
            ("missing", name), ("changed", "checksum"), ("extra", "extra"),
            ("cache", "cache"), ("wrong-name", name), ("nested-name", name), ("case", name),
        ):
            with self.subTest(mutation=mutation):
                working = self.stage(working=self.base / mutation / "working")
                draft = working / name
                if mutation == "missing":
                    shutil.rmtree(draft)
                elif mutation == "changed":
                    (draft / "references/sample-0.md").write_bytes(b"stale bytes")
                elif mutation in {"extra", "cache"}:
                    path = draft / ("references/unexpected.md" if mutation == "extra"
                                    else "__pycache__/unexpected.pyc")
                    path.parent.mkdir(exist_ok=True)
                    path.write_bytes(b"unexpected")
                elif mutation == "wrong-name":
                    draft.rename(working / "other-name")
                elif mutation == "nested-name":
                    nested = working / "nested"
                    nested.mkdir()
                    draft.rename(nested / name)
                else:
                    draft.rename(working / name.upper())
                before = self.snapshot()
                code, result = self.invoke(staged=working)
                self.assert_rejected(code, result, reason)
                self.assertTrue(result["package_verified"])
                self.assertFalse(result["staged_verified"])
                self.assertEqual(self.snapshot(), before)

    def test_shared_working_siblings_and_quarantined_package_are_not_overlap(self):
        working = self.base / "working"
        package = working / "install1110/pkg"
        self.make_package(package)
        self.stage(package=package, working=working)
        (working / "unrelated.txt").write_bytes(b"keep sibling")
        unselected = working / "frontier-finops"
        unselected.mkdir()
        (unselected / "SKILL.md").write_bytes(b"not selected; leave untouched")
        before = self.snapshot()
        code, result = self.invoke(root=package, staged=working)
        self.assertEqual(code, 0, result)
        self.assertTrue(result["verified"])
        self.assertEqual(len(result["copy_calls"]), 8)
        self.assertEqual(self.snapshot(), before)

    def test_unavailable_nonworking_and_selected_package_overlap_are_rejected(self):
        for label in ("absent", "nonworking", "overlap"):
            with self.subTest(label=label):
                package = self.package
                if label == "absent":
                    working = self.base / label / "working"
                    reason = str(working)
                elif label == "nonworking":
                    working = self.stage(working=self.base / "drafts")
                    reason = "working"
                else:
                    working = self.base / "overlap/working"
                    package = working / self.names[0] / "pkg"
                    self.make_package(package)
                    self.stage(package=package, working=working)
                    reason = "overlap"
                before = self.snapshot()
                code, result = self.invoke(root=package, staged=working)
                self.assert_rejected(code, result, reason)
                self.assertEqual(self.snapshot(), before)

    def test_finite_package_schema_inventory_and_hash_mutations_fail_closed(self):
        cases = (
            "missing-row", "duplicate-row", "unregistered-finops", "bad-folder",
            "bad-name", "files-list", "files-null", "files-number", "missing-root-skill",
            "bad-digest", "digest-null", "uppercase-digest",
            "absolute", "empty-component", "parent", "backslash", "drive",
            "bad-skills", "bad-spec", "bad-version", "bad-bool", "process-not-optional",
            "core-optional", "manifest-list", "manifest-missing",
        )
        for label in cases:
            with self.subTest(label=label):
                package = self.base / label / "pkg"
                spec = self.make_package(package)
                row = spec["skills"][0]
                reason = "package"
                if label == "missing-row":
                    spec["skills"].pop()
                elif label == "duplicate-row":
                    spec["skills"].append(dict(row))
                elif label == "unregistered-finops":
                    (package / "skills/frontier-finops").mkdir()
                elif label == "bad-folder":
                    row["folder"] = "../outside"
                elif label == "bad-name":
                    row["name"] = "other-name"
                elif label in {"files-list", "files-null", "files-number"}:
                    row["files"] = {"files-list": [], "files-null": None, "files-number": 3}[label]
                elif label == "missing-root-skill":
                    del row["files"]["SKILL.md"]
                elif label in {"bad-digest", "digest-null", "uppercase-digest"}:
                    row["files"]["SKILL.md"] = {
                        "bad-digest": "wrong", "digest-null": None,
                        "uppercase-digest": row["files"]["SKILL.md"].upper(),
                    }[label]
                elif label in {"absolute", "empty-component", "parent", "backslash", "drive"}:
                    path = {"absolute": "/outside", "empty-component": "a//b",
                            "parent": "a/../b", "backslash": "a\\b",
                            "drive": "C:outside"}[label]
                    row["files"][path] = "0" * 64
                elif label == "bad-skills":
                    spec["skills"] = [None]
                elif label == "bad-spec":
                    spec = []
                elif label == "bad-version":
                    spec["version"] = ["1.11.1"]
                elif label == "bad-bool":
                    row["requires_preview_ack"] = 0
                elif label == "process-not-optional":
                    spec["skills"][-2]["optional"] = False
                elif label == "core-optional":
                    row["optional"] = True
                elif label == "manifest-list":
                    self.write_json(package / "manifest.json", [])
                else:
                    (package / "manifest.json").unlink()
                self.write_json(package / "install/plugin-install.json", spec)
                code, result = self.invoke(root=package)
                self.assert_rejected(code, result, reason)
                self.assertFalse(result["package_verified"])

    def test_canonical_versions_explicit_finite_schema_and_skill_root_are_required(self):
        for label, version in (
            ("leading-zero", "01.11.1"),
            ("suffix", "1.11.1beta"),
            ("extra-component", "1.11.1.0"),
            ("missing-schema", "1.11.1"),
            ("stray-root-file", "1.11.1"),
        ):
            with self.subTest(label=label):
                package = self.base / label / "pkg"
                spec = self.make_package(package, version=version)
                if label == "missing-schema":
                    del spec["schema"]
                elif label == "stray-root-file":
                    (package / "skills/unselected.txt").write_bytes(b"not a skill folder")
                self.write_json(package / "install/plugin-install.json", spec)
                before = self.snapshot()
                code, result = self.invoke(root=package)
                self.assert_rejected(code, result, "package")
                self.assertFalse(result["package_verified"])
                self.assertEqual(self.snapshot(), before)

    def test_recursive_budget_counts_nested_skill_and_rejects_old_overbudget_package(self):
        for version, extras, expected in (("1.11.1", 19, 0), ("1.11.1", 20, 1),
                                          ("1.11.0", 21, 1)):
            with self.subTest(version=version, extras=extras):
                package = self.base / f"{version}-{extras}/pkg"
                spec = self.make_package(package, version=version, extras=extras)
                row = spec["skills"][0]
                nested = package / row["folder"] / "references/SKILL.md"
                nested.write_bytes(b"nested counts as another file")
                row["files"]["references/SKILL.md"] = hashlib.sha256(nested.read_bytes()).hexdigest()
                self.write_json(package / "install/plugin-install.json", spec)
                before = self.snapshot()
                code, result = self.invoke(root=package)
                self.assertEqual(code, expected, result)
                self.assertEqual(result["copy_calls"], [])
                if expected:
                    self.assert_rejected(code, result, "20")
                else:
                    self.assertTrue(result["verified"])
                    self.assertEqual(result["skills"][0]["files"], 21)
                self.assertEqual(self.snapshot(), before)
                if not expected:
                    working = self.stage(package=package)
                    before_staged = self.snapshot()
                    code, result = self.invoke(root=package, staged=working)
                    self.assertEqual(code, 0, result)
                    self.assertEqual(len(result["copy_calls"]), 8)
                    self.assertTrue(result["copy_calls"][0].endswith("# expect copied=21"))
                    self.assertEqual(self.snapshot(), before_staged)

    def test_recorded_cache_or_temporary_files_are_invalid_even_below_budget(self):
        for index, relative in enumerate((
            "__pycache__/sample.pyc", "references/.pytest_cache/state",
            "references/sample.tmp", "references/.RUFF_CACHE/state", "references/sample.TMP",
            "references/.DS_Store", "dist/intermediate.txt", "references/atomic.new",
        )):
            with self.subTest(relative=relative):
                package = self.base / f"cache-{index}" / "pkg"
                spec = self.make_package(package)
                row = spec["skills"][0]
                path = package / row["folder"] / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"not a shipped input")
                row["files"][relative] = hashlib.sha256(path.read_bytes()).hexdigest()
                self.write_json(package / "install/plugin-install.json", spec)
                code, result = self.invoke(root=package)
                self.assert_rejected(code, result, relative)

    def test_installed_old_version_is_readonly_update_not_save_success(self):
        shutil.copytree(self.package / "skills", self.installed)
        previous = self.installed / self.names[0] / "SKILL.md"
        previous.write_bytes(previous.read_bytes().replace(b"1.11.1", b"1.9.2"))
        working = self.stage()
        before = self.snapshot()
        code, result = self.invoke(staged=working)
        self.assertEqual(code, 0, result)
        self.assertTrue(result["staged_verified"])
        self.assertEqual(len(result["copy_calls"]), 8)
        row = result["skills"][0]
        self.assertEqual(row["status"], "update")
        self.assertEqual(row["installed_version"], "1.9.2")
        self.assertIs(row["installed_equal"], False)
        self.assertTrue(row["installed_problems"])
        self.assertEqual(result["installation"], "not-verified")
        self.assertEqual(self.snapshot(), before)

    def test_installed_equal_and_extra_inventory_are_explicit_but_never_installation(self):
        shutil.copytree(self.package / "skills", self.installed)
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        for row in result["skills"]:
            self.assertEqual(row["status"], "reinstall")
            self.assertEqual(row["installed_version"], "1.11.1")
            self.assertIs(row["installed_equal"], True)
            self.assertEqual(row["installed_problems"], [])
        self.assertEqual(result["installation"], "not-verified")
        self.assertEqual(result["onedrive_sync"], "not-verified")
        extra = self.installed / self.names[0] / "unexpected.txt"
        extra.write_bytes(b"not identical")
        before = self.snapshot()
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        row = result["skills"][0]
        self.assertIs(row["installed_equal"], False)
        self.assertTrue(any("unexpected.txt" in reason for reason in row["installed_problems"]))
        self.assertEqual(self.snapshot(), before)

    def test_unreadable_or_invalid_installed_state_is_unknown_not_silently_new(self):
        shutil.copytree(self.package / "skills", self.installed)
        bad = self.installed / self.names[0] / "SKILL.md"
        original_read = Path.read_bytes
        original_text = Path.read_text

        def read_bytes(path):
            if path == bad:
                raise PermissionError("synthetic denied installed SKILL.md")
            return original_read(path)

        def read_text(path, *args, **kwargs):
            if path == bad:
                raise PermissionError("synthetic denied installed SKILL.md")
            return original_text(path, *args, **kwargs)

        before = self.snapshot()
        with mock.patch.object(Path, "read_bytes", read_bytes), \
                mock.patch.object(Path, "read_text", read_text):
            code, result = self.invoke()
        self.assertEqual(code, 0, result)
        row = result["skills"][0]
        self.assertEqual(row["status"], "unknown")
        self.assertIsNone(row["installed_equal"])
        self.assertTrue(any("denied" in reason for reason in row["installed_problems"]))
        self.assertEqual(self.snapshot(), before)
        bad.write_bytes(b"not valid frontmatter")
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        row = result["skills"][0]
        self.assertEqual(row["status"], "unknown")
        self.assertIsNone(row["installed_equal"])
        self.assertTrue(row["installed_problems"])

    def test_installed_root_listing_denial_is_a_structured_blocker(self):
        self.installed.mkdir()
        original_iterdir = Path.iterdir

        def iterdir(path):
            if path == self.installed:
                raise PermissionError("synthetic denied installed root listing")
            return original_iterdir(path)

        before = self.snapshot()
        with mock.patch.object(Path, "iterdir", iterdir):
            code, result = self.invoke()
        self.assertEqual(code, 1, result)
        self.assertFalse(result["verified"])
        self.assertTrue(result["migration_required"])
        self.assertTrue(result["package_verified"])
        self.assertEqual(result["copy_calls"], [])
        self.assertTrue(any("installed root" in blocker and "denied" in blocker
                            for blocker in result["blockers"]), result)
        self.assertIn("Do not save", result["after_install"])
        self.assertEqual(self.snapshot(), before)

    def test_installed_root_check_denial_is_a_structured_blocker(self):
        self.installed.mkdir()
        original_checked = self.installer.checked_directory

        def checked_directory(path):
            if path == self.installed:
                raise PermissionError("synthetic denied installed root check")
            return original_checked(path)

        with mock.patch.object(self.installer, "checked_directory", checked_directory):
            code, result = self.invoke()
        self.assertEqual(code, 1, result)
        self.assertFalse(result["verified"])
        self.assertTrue(result["migration_required"])
        self.assertTrue(result["package_verified"])
        self.assertEqual(result["copy_calls"], [])
        self.assertTrue(any("installed root" in blocker and "denied" in blocker
                            for blocker in result["blockers"]), result)

    def test_reparse_package_or_draft_paths_are_rejected_without_following(self):
        working = self.stage()
        original_lstat = Path.lstat

        for bad, symlink in ((self.package, False),
                             (working / self.names[-1] / "references", False),
                             (working / self.names[-1] / "SKILL.md", True)):
            with self.subTest(bad=str(bad), symlink=symlink):
                def lstat(path):
                    value = original_lstat(path)
                    if path == bad:
                        return SimpleNamespace(
                            st_mode=stat.S_IFLNK if symlink else value.st_mode,
                            st_file_attributes=0 if symlink else 0x400,
                        )
                    return value

                before = self.snapshot()
                with mock.patch.object(Path, "lstat", lstat):
                    code, result = self.invoke(staged=working)
                self.assert_rejected(code, result, "reparse")
                self.assertEqual(self.snapshot(), before)

    def test_library_forwarders_use_full_inventory_and_validate_before_reads(self):
        lib = load("tools/fe_lib.py")
        skill = self.package / "skills" / self.names[0]
        files = self.spec["skills"][0]["files"]
        for module in (self.installer, lib):
            self.assertEqual(module.tree_hashes(skill), files)
            self.assertEqual(module.skill_file_errors(skill, files, "synthetic"), [])
            extra = skill / "__pycache__/state.pyc"
            extra.parent.mkdir(exist_ok=True)
            extra.write_bytes(b"count even caches")
            self.assertIn("__pycache__/state.pyc", module.tree_hashes(skill))
            self.assertTrue(module.skill_file_errors(skill, files, "synthetic"))
            extra.unlink()
        with mock.patch.object(self.installer, "tree_hashes",
                               side_effect=AssertionError("invalid inventory must not be read")):
            self.assertTrue(self.installer.skill_file_errors(
                skill, {"SKILL.md": "invalid", "../outside": "0" * 64}, "synthetic"))

    def test_missing_changed_and_extra_package_bytes_block_even_valid_drafts(self):
        for mutation, reason in (("missing", "missing"), ("changed", "checksum"), ("extra", "extra")):
            with self.subTest(mutation=mutation):
                package = self.base / mutation / "pkg"
                self.make_package(package)
                working = self.stage(package=package, working=self.base / mutation / "working")
                path = package / "skills" / self.names[0] / "references/sample-0.md"
                if mutation == "missing":
                    path.unlink()
                elif mutation == "changed":
                    path.write_bytes(b"changed package bytes")
                else:
                    (path.parent / "extra.md").write_bytes(b"extra package file")
                before = self.snapshot()
                code, result = self.invoke(root=package, staged=working)
                self.assert_rejected(code, result, reason)
                self.assertFalse(result["package_verified"])
                self.assertFalse(result["staged_verified"])
                self.assertEqual(self.snapshot(), before)

    def test_installed_missing_or_changed_required_files_are_not_equal(self):
        shutil.copytree(self.package / "skills", self.installed)
        reference = self.installed / self.names[0] / "references/sample-0.md"
        reference.write_bytes(b"installed differs")
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        row = result["skills"][0]
        self.assertEqual(row["status"], "reinstall")
        self.assertIs(row["installed_equal"], False)
        self.assertTrue(any("checksum" in reason for reason in row["installed_problems"]))
        reference.unlink()
        code, result = self.invoke()
        self.assertEqual(code, 0, result)
        row = result["skills"][0]
        self.assertIs(row["installed_equal"], False)
        self.assertTrue(any("missing" in reason for reason in row["installed_problems"]))
