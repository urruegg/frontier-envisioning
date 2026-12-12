# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Exercise the finite 2.0.0 ten-skill distribution, never a repository CLI substitute."""
import contextlib
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

from tests.factory_fixture import F, encode, prepare, save, zip_bytes
from tests.unit._util import load

CURRENT_VERSION = load("tools/fe_lib.py").plugin_version()


def isolated_env():
    env = dict(os.environ, PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTHONHOME", None)
    env.pop("PYTHONPATH", None)
    return env


def build_candidate(root):
    """Sanctioned actual builds; keep each dist separate and return exact bytes."""
    package = load("tools/build_package.py")
    candidates = []
    for folder in ("package-a", "package-b"):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = package.main(["--dist", str(root / folder)])
        if code:
            raise AssertionError(output.getvalue())
        candidates.append((root / folder / f"frontier-envisioning-plugin-{CURRENT_VERSION}.zip").read_bytes())
    if candidates[0] != candidates[1]:
        raise AssertionError("Independent candidate builds differ")
    installed = root / "installed"
    with zipfile.ZipFile(io.BytesIO(candidates[0])) as archive:
        archive.extractall(installed)  # Trusted just-built plugin, never source intake.
    return installed, candidates[0]


def installed_command(script, args, cwd):
    return subprocess.run([sys.executable, "-S", "-B", str(script), *map(str, args)],
                          cwd=cwd, env=isolated_env(), capture_output=True,
                          text=True, encoding="utf-8", timeout=120)


def legacy_export_installed_command(script, args, cwd):
    harness = (
        "import runpy,sys; from pathlib import Path; script=sys.argv.pop(1); "
        "sys.path.insert(0, str(Path(script).parent)); module=runpy.run_path(script); "
        "raise SystemExit(module['_legacy_main'](sys.argv[1:]))"
    )
    return subprocess.run(
        [sys.executable, "-S", "-B", "-c", harness, str(script), *map(str, args)],
        cwd=cwd, env=isolated_env(), capture_output=True,
        text=True, encoding="utf-8", timeout=120,
    )


def export_command(installed, fixture, cwd):
    """The actual installed CLI, with audit traps inside its process boundary."""
    script = installed / "skills/frontier-software-factory/scripts/export_factory.py"
    harness = """
import runpy, sys
from pathlib import Path
script = sys.argv.pop(1)
sys.path.insert(0, str(Path(script).parent))
def offline(event, args):
    if event.startswith(('socket.', 'subprocess.', 'os.exec', 'os.spawn', 'os.posix_spawn')) or event == 'os.system':
        raise AssertionError('Exporter attempted network or child execution')
sys.addaudithook(offline)
module = runpy.run_path(script)
raise SystemExit(module['_legacy_main'](sys.argv[1:]))
"""
    args = [sys.executable, "-S", "-B", "-c", harness, str(script)]
    for flag, key in (("request", "request_file"), ("template", "template"),
                      ("source-root", "source"), ("baseline-root", "baseline"), ("out", "out")):
        args.extend(["--" + flag, str(fixture[key])])
    return subprocess.run(args, cwd=cwd, env=isolated_env(), capture_output=True,
                          text=True, encoding="utf-8", timeout=120)


def check_inventory(case, raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        names = archive.namelist()
        case.assertEqual(len(names), len(set(names)))
        case.assertTrue(all("\\" not in name and not name.startswith("/")
                            and ".." not in name.split("/") for name in names))
        manifest = json.loads(archive.read("handover/manifest.json"))
        inventory = manifest["inventory"]
        case.assertNotIn("handover/manifest.json", inventory)
        case.assertEqual(set(inventory), set(names) - {"handover/manifest.json"})
        for name, row in inventory.items():
            contents = archive.read(name)
            case.assertEqual(row, {"sha256": hashlib.sha256(contents).hexdigest(),
                                   "bytes": len(contents), "mode": (archive.getinfo(name).external_attr >> 16) & 0o777})
        return manifest


class FactoryPackage(unittest.TestCase):
    def assert_current_profile(self, skills):
        self.assertEqual(CURRENT_VERSION, "2.0.0")
        expected = {
            "frontier-envisioning", "frontier-context-discovery", "frontier-blueprint",
            "frontier-solution-design", "frontier-agent-identity", "frontier-value-case",
            "frontier-process", "frontier-software-factory", "frontier-user-experience",
            "frontier-workspace",
        }
        self.assertEqual(len(skills), 10)
        self.assertEqual({row["name"] for row in skills}, expected)
        self.assertEqual(sum(row["maturity"] == "ga" for row in skills), 8)
        self.assertEqual({row["name"] for row in skills if row["maturity"] == "preview"},
                         {"frontier-software-factory", "frontier-workspace"})
        optional = {
            "frontier-process", "frontier-software-factory",
            "frontier-user-experience", "frontier-workspace",
        }
        for row in skills:
            self.assertIs(row["optional"], row["name"] in optional)
            self.assertIs(row["requires_preview_ack"], False)

    def test_boundary_links_survive_skill_only_installation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, _ = build_candidate(root)
            result = installed_command(
                installed / "install/prepare_install.py",
                ["--root", installed, "--installed", root / "empty"], root,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            plan = json.loads(result.stdout)
            self.assertTrue(plan["verified"])
            self.assertIs(plan["package_verified"], True)
            self.assertIs(plan["staged_verified"], False)
            self.assertEqual(plan["copy_calls"], [])
            user = root / "user"
            staged = root / "working"
            for skill in plan["skills"]:
                self.assertIsNone(skill["source"])
                self.assertEqual(Path(skill["package_source"]),
                                 (installed / "skills" / skill["name"]).resolve())
                shutil.copytree(Path(skill["package_source"]), staged / skill["name"])
            prepared = installed_command(
                installed / "install/prepare_install.py",
                ["--root", installed, "--staged-root", staged, "--installed", root / "empty"], root,
            )
            self.assertEqual(prepared.returncode, 0, prepared.stdout + prepared.stderr)
            staged_plan = json.loads(prepared.stdout)
            self.assertIs(staged_plan["staged_verified"], True)
            self.assert_current_profile(staged_plan["skills"])
            self.assertEqual(len(staged_plan["copy_calls"]), 10)
            # Local copy simulation for links, not a Cowork save or receipt.
            for skill in staged_plan["skills"]:
                self.assertEqual(skill["source"], "working/" + skill["name"])
                shutil.copytree(root / skill["source"], user / skill["destination"])
            self.assertFalse((user / "README.md").exists())
            copied = (user / "skills").resolve()

            def verify_links():
                linked_skills = set()
                for document in copied.rglob("*.md"):
                    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", document.read_text(encoding="utf-8")):
                        if not target.endswith("#finops-not-included-in-1110"):
                            continue
                        relative = target.rsplit("#", 1)[0]
                        destination = (document.parent / relative).resolve() if relative else document.resolve()
                        self.assertTrue(destination.is_relative_to(copied), (document, target))
                        self.assertTrue(destination.is_file(), (document, target))
                        self.assertIn("## FinOps not included in 1.11.0", destination.read_text(encoding="utf-8"))
                        if document.name == "SKILL.md":
                            linked_skills.add(document.parent.name)
                self.assertEqual(linked_skills, {skill["name"] for skill in plan["skills"]})

            verify_links()
            value = copied / "frontier-value-case" / "SKILL.md"
            original = value.read_text(encoding="utf-8")
            value.write_text(
                original.replace(
                    "../frontier-envisioning/references/method.md#finops-not-included-in-1110",
                    "../../README.md#finops-not-included-in-1110",
                ),
                encoding="utf-8",
            )
            with self.assertRaises(AssertionError):
                verify_links()
            value.write_text(original, encoding="utf-8")
            verify_links()

    def test_installer_rejects_an_extra_skill_tree(self):
        for name in ("frontier-finops", "frontier-unexpected"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                installed, _ = build_candidate(root)
                extra = installed / "skills" / name
                extra.mkdir()
                (extra / "SKILL.md").write_text("Not a released skill\n", encoding="utf-8")
                result = installed_command(
                    installed / "install/prepare_install.py",
                    ["--root", installed, "--installed", root / "empty"], root,
                )
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                report = json.loads(result.stdout)
                self.assertFalse(report["verified"])
                self.assertEqual(report["copy_calls"], [])
                self.assertFalse((root / "empty").exists())

    def test_exact_package_registers_nine_skills(self):
        """Retain the legacy selector, but bind HEAD to the named ten-skill profile."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, raw = build_candidate(root)
            with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                manifest = json.loads(archive.read("manifest.json"))
                inventory = json.loads(archive.read("install/plugin-install.json"))
                self.assertEqual(manifest["version"], CURRENT_VERSION)
                self.assertEqual(inventory["version"], manifest["version"])
                self.assertEqual(inventory["schema"], "frontier-plugin-install/1.0")
                self.assertEqual(len(manifest["agentSkills"]), 10)
                self.assert_current_profile(inventory["skills"])
                folders = {row["folder"] for row in inventory["skills"]}
                self.assertEqual(folders, {row["folder"] for row in manifest["agentSkills"]})
                self.assertEqual(folders, load("plugin/install/prepare_install.py").RELEASE_SKILLS_200)
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                expected = {
                    "README.md", "MIT.md", "THIRD-PARTY-NOTICES.md", "manifest.json",
                    "color.png", "outline.png", "install/plugin-install.json", "install/prepare_install.py",
                }
                for row in inventory["skills"]:
                    self.assertIn("SKILL.md", row["files"])
                    limit = 23 if row["name"] in {
                        "frontier-agent-identity", "frontier-software-factory",
                    } else 20
                    self.assertLessEqual(len(row["files"]) - 1, limit)
                    self.assertIs(type(row["optional"]), bool)
                    self.assertIs(type(row["requires_preview_ack"]), bool)
                    for name, digest in row["files"].items():
                        member = row["folder"] + "/" + name
                        contents = archive.read(member)
                        self.assertEqual(hashlib.sha256(contents).hexdigest(), digest, member)
                        self.assertEqual((installed / member).read_bytes(), contents, member)
                        expected.add(member)
                self.assertEqual(set(names), expected)
                identity = next(row for row in inventory["skills"] if row["name"] == "frontier-agent-identity")
                self.assertEqual(len(identity["files"]), 24)
                self.assertEqual(len(identity["files"]) - 1, 23)
                self.assertFalse(any(name.startswith("skills/frontier-finops/") for name in names))
                self.assertIn("skills/frontier-value-case/SKILL.md", names)
                self.assertIn("skills/frontier-software-factory/SKILL.md", names)
                self.assertIn("skills/frontier-user-experience/SKILL.md", names)
                self.assertIn("skills/frontier-workspace/SKILL.md", names)

    def test_exact_extracted_package_staged_contract_has_no_source_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, _ = build_candidate(root)
            installer = installed / "install/prepare_install.py"
            shadow = root / "shadow"
            shadow.mkdir()
            for name in ("fe_lib", "build_package", "factory_common"):
                (shadow / (name + ".py")).write_bytes(b"raise AssertionError('repository fallback')\n")
            args = ["--root", installed, "--installed", root / "user/skills"]
            before = {path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")}
            first = installed_command(installer, args, shadow)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            self.assertEqual(first.stderr, "")
            report = json.loads(first.stdout)
            self.assertEqual(report["schema"], "frontier-cowork-preflight/1.0")
            self.assertEqual(report["phase"], "package")
            self.assertIs(report["verified"], True)
            self.assertIs(report["package_verified"], True)
            self.assertIs(report["staged_verified"], False)
            self.assertEqual(report["copy_calls"], [])
            self.assertEqual(report["problems"], [])
            self.assert_current_profile(report["skills"])
            self.assertEqual(before, {
                path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")
            })
            # Whole-folder local staging is test setup, never a host save.
            working = root / "working"
            for row in report["skills"]:
                self.assertIsNone(row["source"])
                self.assertEqual(row["package_source"],
                                 str((installed / "skills" / row["name"]).resolve()))
                self.assertEqual(row["status"], "new")
                self.assertIs(row["installed_equal"], False)
                shutil.copytree(Path(row["package_source"]), working / row["name"])
            staged_args = [*args, "--staged-root", working]
            staged_before = {path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")}
            second = installed_command(installer, staged_args, shadow)
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            self.assertEqual(second.stderr, "")
            verified = json.loads(second.stdout)
            self.assertEqual(verified["phase"], "staged")
            self.assertIs(verified["verified"], True)
            self.assertIs(verified["package_verified"], True)
            self.assertIs(verified["staged_verified"], True)
            self.assertEqual(verified["problems"], [])
            self.assert_current_profile(verified["skills"])
            self.assertEqual(len(verified["copy_calls"]), 10)
            for row, call in zip(verified["skills"], verified["copy_calls"]):
                self.assertEqual(row["source"], "working/" + row["name"])
                self.assertEqual(row["destination"], "skills/" + row["name"])
                self.assertEqual(call, f'CopyArtifact(surface="user", source="{row["source"]}", '
                                 f'destination="{row["destination"]}", recursive=true, overwrite=true)'
                                 f'  # expect copied={row["files"]}')
                self.assertIs(type(row["optional"]), bool)
                self.assertIs(row["requires_preview_ack"], False)
            self.assertEqual(staged_before, {
                path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")
            })
            altered = working / "frontier-agent-identity/references/identity-method.md"
            altered.write_bytes(altered.read_bytes() + b"\nchanged after verification\n")
            mutated_before = {path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")}
            refused = installed_command(installer, staged_args, shadow)
            self.assertEqual(refused.returncode, 1, refused.stdout + refused.stderr)
            failure = json.loads(refused.stdout)
            self.assertIs(failure["verified"], False)
            self.assertIs(failure["package_verified"], True)
            self.assertIs(failure["staged_verified"], False)
            self.assertEqual(failure["copy_calls"], [])
            self.assertTrue(all(row["source"] is None for row in failure["skills"]))
            self.assertTrue(any("identity-method.md" in reason and "checksum" in reason
                                for reason in failure["problems"]))
            missing = installed_command(
                installer, ["--root", root / "absent", "--installed", root / "user/skills"], shadow,
            )
            self.assertEqual(missing.returncode, 2, missing.stdout + missing.stderr)
            missing_report = json.loads(missing.stdout)
            self.assertIs(missing_report["verified"], False)
            self.assertEqual(missing_report["copy_calls"], [])
            self.assertTrue(any(str(root / "absent") in reason for reason in missing_report["problems"]))
            omitted = installed_command(installer, ["--installed", root / "user/skills"], shadow)
            self.assertEqual(omitted.returncode, 2, omitted.stdout + omitted.stderr)
            self.assertEqual(omitted.stdout, "")
            self.assertIn("--root", omitted.stderr)
            for phase in (report, verified, failure, missing_report):
                self.assertEqual(phase["installation"], "not-verified")
                self.assertEqual(phase["onedrive_sync"], "not-verified")
            self.assertEqual(mutated_before, {
                path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")
            })

    def test_exact_installed_equality_and_extra_owned_skill_requires_human_migration(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, _ = build_candidate(root)
            user = root / "user/skills"
            # Temporary local equality setup only, not Cowork receipts or sync.
            shutil.copytree(installed / "skills", user)
            old = user / "frontier-finops/SKILL.md"
            old.parent.mkdir()
            old.write_bytes(b'---\nname: frontier-finops\nmetadata:\n  version: "1.9.2"\n---\n')
            before = {path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")}
            result = installed_command(
                installed / "install/prepare_install.py", ["--root", installed, "--installed", user], root,
            )
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertIs(report["package_verified"], True)
            self.assertIs(report["staged_verified"], False)
            self.assertEqual(report["copy_calls"], [])
            self.assert_current_profile(report["skills"])
            self.assertEqual(
                [row["name"] for row in report["installed_migrations"]],
                ["frontier-finops"],
            )
            self.assertEqual(
                report["installed_migrations"][0]["status"],
                "requires_human_migration",
            )
            self.assertTrue(report["migration_required"])
            self.assertTrue(any("requires human migration" in blocker
                                for blocker in report["blockers"]))
            self.assertIn("Do not save", report["after_install"])
            for row in report["skills"]:
                self.assertEqual(row["status"], "reinstall")
                self.assertEqual(row["installed_version"], CURRENT_VERSION)
                self.assertIs(row["installed_equal"], True)
                self.assertEqual(row["installed_problems"], [])
                self.assertIsNone(row["source"])
            self.assertEqual(report["installation"], "not-verified")
            self.assertEqual(report["onedrive_sync"], "not-verified")
            self.assertEqual(old.read_bytes(), before[old])
            self.assertEqual(before, {
                path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")
            })

    def test_exact_installed_offline_exports_installer_and_optional_core(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, _ = build_candidate(root)
            empty = root / "empty"
            empty.mkdir()
            installer = installed / "install/prepare_install.py"
            result = installed_command(installer, ["--root", installed, "--installed", empty], root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            plan = json.loads(result.stdout)
            self.assertTrue(plan["verified"])
            self.assertIs(plan["package_verified"], True)
            self.assertIs(plan["staged_verified"], False)
            self.assertEqual(plan["copy_calls"], [])
            self.assert_current_profile(plan["skills"])
            self.assertEqual(sum(row["maturity"] == "ga" for row in plan["skills"]), 8)
            previews = {row["name"]: row["requires_preview_ack"]
                        for row in plan["skills"] if row["maturity"] == "preview"}
            self.assertEqual(previews, {"frontier-software-factory": False, "frontier-workspace": False})
            self.assertEqual(list(empty.iterdir()), [])
            self.assertNotIn("preview_acknowledged", plan)
            self.assertIn("not GA", plan["preview_notice"])
            self.assertFalse((installed / "skills/frontier-finops").exists())
            shadow = root / "shadow"
            shadow.mkdir()
            for name in ("canon", "build_blueprint", "fe_lib", "build_package",
                         "factory_common", "factory_contract", "socket"):
                (shadow / (name + ".py")).write_text("raise AssertionError('cwd shadow executed')\n",
                                                   encoding="utf-8", newline="\n")
            for accepted in (False, True):
                fixture = prepare(root / ("accepted" if accepted else "review"), accepted=accepted)
                with zipfile.ZipFile(fixture["template"]) as template:
                    foundation = {name: template.read(name) for name in template.namelist()}
                foundation["tools/member_trap.py"] = b"raise AssertionError('template executed')\n"
                fixture["template"].write_bytes(zip_bytes(foundation))
                # Exercise exact CRLF authored bytes, not a normalised rewrite.
                authored = b"# Caldova reviewed PRD\r\nFR-001: Show the reviewed status.\r\n"
                (fixture["source"] / "prd.md").write_bytes(authored)
                (fixture["baseline"] / "docs/intake/records/caldova-intake/artifacts/prd.md").write_bytes(authored)
                save(fixture)
                originals = {p: p.read_bytes() for folder in (fixture["source"], fixture["baseline"])
                             for p in folder.rglob("*") if p.is_file()}
                outputs, summaries = [], []
                for _ in range(2):
                    result = export_command(installed, fixture, shadow)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertEqual(result.stderr, "")
                    raw = fixture["out"].read_bytes()
                    summary = json.loads(result.stdout)
                    self.assertEqual(summary["zip_sha256"], hashlib.sha256(raw).hexdigest())
                    self.assertEqual(summary["intake_disposition"], "accepted" if accepted else "needs-clarification")
                    self.assertEqual(summary["receiver_validation"], "not-performed")
                    self.assertEqual(summary["cowork_validation"], "not-performed")
                    self.assertEqual(summary["tenant_readiness"], "not-assessed")
                    self.assertEqual(summary["evidence_kind"], "synthetic-compatibility")
                    self.assertEqual(summary["financial_status"], "not-requested")
                    check_inventory(self, raw)
                    outputs.append(raw)
                    summaries.append(summary)
                self.assertEqual(outputs[0], outputs[1])
                self.assertEqual(summaries[0], summaries[1])
                with zipfile.ZipFile(io.BytesIO(outputs[0])) as archive:
                    for name, contents in foundation.items():
                        self.assertEqual(archive.read(name), contents)
                    for row in fixture["request"]["intake"]["artifacts"]:
                        if row["status"] == "provided":
                            self.assertEqual(archive.read(row["baseline"]["path"]),
                                             (fixture["baseline"] / row["baseline"]["path"]).read_bytes())
                # Invalid explicit acceptance cannot be silently downgraded.
                fixture["request"]["intake"]["review"]["status"] = "accepted"
                fixture["request"]["intake"]["review"]["approval"] = None
                save(fixture)
                refused = export_command(installed, fixture, shadow)
                self.assertEqual(refused.returncode, 1, refused.stdout + refused.stderr)
                self.assertEqual(fixture["out"].read_bytes(), outputs[0])
                self.assertEqual(originals, {p: p.read_bytes() for p in originals})
            # Existing real value/process/blueprint probes also remove Factory.
            selftest = load("tools/selftest.py")
            checks = []
            selftest.installed_core_check(installed, root, lambda name, ok, detail="": checks.append((name, ok, detail)))
            self.assertTrue(checks)
            self.assertTrue(all(ok for _, ok, _ in checks), checks)
            self.assertFalse((installed / "skills/frontier-software-factory").exists())

    def test_installed_financial_owner_absence_is_explicit(self):
        from tests.unit.test_factory_finops import financial_packet
        from tests.unit.test_factory_privacy import projection

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, _ = build_candidate(root)
            fixture = prepare(root / "financial")
            financial_packet(projection(self), fixture)
            fixture["out"].write_bytes(b"old-good")
            args = []
            for flag, key in (
                ("request", "request_file"), ("template", "template"),
                ("source-root", "source"), ("baseline-root", "baseline"), ("out", "out"),
            ):
                args.extend(["--" + flag, fixture[key]])
            result = legacy_export_installed_command(
                installed / "skills/frontier-software-factory/scripts/export_factory.py",
                [*args, "--acknowledge-finops-preview"], root,
            )
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertEqual(json.loads(result.stdout)["error"], "FACTORY_HELPER")
            self.assertEqual(result.stderr, "")
            self.assertEqual(fixture["out"].read_bytes(), b"old-good")

    def test_installer_tampered_factory_metadata_refuses_without_copy_calls(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, _ = build_candidate(root)
            spec = installed / "install/plugin-install.json"
            plan = json.loads(spec.read_bytes())
            factory = next(row for row in plan["skills"] if row["name"] == "frontier-software-factory")
            factory["requires_preview_ack"] = 0  # bool and int compare equal, but are not interchangeable.
            spec.write_bytes(encode(plan))
            result = installed_command(installed / "install/prepare_install.py",
                                       ["--root", installed, "--installed", root / "empty"], root)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertEqual(json.loads(result.stdout)["copy_calls"], [])
            self.assertFalse((root / "empty").exists())

    def test_developer_selftest_exercises_installed_factory(self):
        module = load("tools/selftest.py")
        self.assertTrue(callable(getattr(module, "factory_cli_checks", None)),
                        "Developer self-test must exercise the installed Factory CLI")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed, _ = build_candidate(root)
            checks = []
            module.factory_cli_checks(installed, root, lambda name, ok, detail="": checks.append((name, ok, detail)))
            self.assertGreaterEqual(len(checks), 6)
            self.assertTrue(all(ok for _, ok, _ in checks), checks)


class InstalledFactoryFinancial(unittest.TestCase):
    """Narrow financial regressions against the actual audited installed CLI."""
    @classmethod
    def setUpClass(cls):
        cls.candidate_directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.candidate_directory.cleanup)
        cls.installed, raw = build_candidate(Path(cls.candidate_directory.name))
        cls.candidate_sha256 = hashlib.sha256(raw).hexdigest()
        script = "scripts/factory_projection.py"
        actual = (cls.installed / "skills/frontier-software-factory" / script).read_bytes()
        if actual != (F / script).read_bytes():
            raise AssertionError("Installed candidate does not contain the actual producer bytes")

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.next_fixture = 0

    def selected_json(self, document, *, role="value", historical=False):
        from tests.unit.test_factory_finops import provide
        from tests.unit.test_factory_export import add_history, exporter
        fixture = prepare(self.root / str(self.next_fixture), accepted=historical)
        self.next_fixture += 1
        row = next(row for row in fixture["request"]["intake"]["artifacts"] if row["role"] == role)
        ordinary_current = copy.deepcopy(row)
        provide(fixture, "selected.json", encode(document), role=role, artifact_id=role)
        target = row["baseline"]["path"]
        if historical:
            # W1 helpers construct data only. Export always runs the installed CLI.
            producer = exporter(self)
            record, _ = add_history(fixture, producer.contract, producer.common)
            target = next(item["baseline"]["path"] for item in record["artifacts"] if item["id"] == role)
            row.clear()
            row.update(ordinary_current)
            if ordinary_current["status"] != "provided":
                del fixture["request"]["sharing_review"]["artifacts"]["caldova-intake:" + role]
        save(fixture)
        return fixture, target

    def refusal(self, document, *, role="value", historical=False):
        fixture, target = self.selected_json(document, role=role, historical=historical)
        fixture["out"].write_bytes(b"old-good")
        inputs = {path: path.read_bytes() for folder in (fixture["source"], fixture["baseline"])
                  for path in folder.rglob("*") if path.is_file()}
        result = export_command(self.installed, fixture, self.root)
        if result.returncode == 0:
            # Demonstrate the original installed-candidate failure copied actual
            # selected bytes, not a mock or a repository-only detection result.
            with zipfile.ZipFile(fixture["out"]) as archive:
                self.assertEqual(archive.read(target), encode(document))
                manifest = json.loads(archive.read("handover/manifest.json"))
                self.assertEqual(manifest["financial"]["status"], "not-requested")
        self.assertEqual(result.returncode, 1, (result.stdout, result.stderr))
        self.assertEqual(json.loads(result.stdout)["error"], "FACTORY_FINANCIAL_ACK")
        self.assertEqual(len(result.stdout.splitlines()), 1)
        self.assertEqual(result.stderr, "")
        self.assertNotIn("12345", result.stdout)
        self.assertEqual(fixture["out"].read_bytes(), b"old-good")
        self.assertEqual(list(fixture["out"].parent.glob(".factory-*.tmp")), [])
        self.assertTrue(all(path.read_bytes() == raw for path, raw in inputs.items()))

    def test_installed_current_vars_financial_schemas_require_ack(self):
        legacy = {"schema": "frontier-finops/1.0", "results": {"totals": {"total_month": 12345}}}
        for role, document in (
                ("value", {"vars": legacy}), ("prd", {"vars": [{"nested": legacy}]}),
                ("value", {"results": {"vars": legacy}}),
                ("value", {"vars": {"schema": "frontier-finops-baseline/1.0"}}),
                ("value", {"nested": legacy})):
            with self.subTest(role=role, wrapper=list(document)):
                self.refusal(document, role=role)

    def test_installed_historical_vars_financial_schemas_require_ack(self):
        legacy = {"schema": "frontier-finops/1.0", "results": {"totals": {"total_month": 12345}}}
        for role, document in (
                ("value", {"vars": legacy}), ("prd", {"vars": [{"nested": legacy}]}),
                ("value", {"results": {"vars": legacy}})):
            with self.subTest(role=role, wrapper=list(document)):
                self.refusal(document, role=role, historical=True)

    def test_installed_nonfinancial_vars_work_without_finops(self):
        document = {"vars": {"schema": "caldova-variables/1.0", "count": 10 ** 400,
                             "id": ["ordinary", "data"], "finops": "ordinary-variable-binding"}}
        fixture, target = self.selected_json(document)
        self.assertFalse((self.installed / "skills/frontier-finops").exists())
        result = export_command(self.installed, fixture, self.root)
        self.assertEqual(result.returncode, 0, (result.stdout, result.stderr))
        self.assertEqual(result.stderr, "")
        self.assertEqual(json.loads(result.stdout)["financial_status"], "not-requested")
        with zipfile.ZipFile(fixture["out"]) as archive:
            self.assertEqual(archive.read(target), encode(document))
