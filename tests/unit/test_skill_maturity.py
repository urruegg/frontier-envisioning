"""Product maturity is explicit and installation does not acknowledge Preview use."""
import contextlib
import hashlib
import io
import json
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from tests.unit._util import ROOT, load


class SkillMaturity(unittest.TestCase):
    def historical_1111(self, plugin):
        """Keep old distribution assertions on an explicit old inventory, not HEAD."""
        manifest_path = plugin / "package/manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        version = manifest["version"]
        manifest["version"] = "1.11.1"
        for row in manifest["agentSkills"]:
            if row["folder"] == "skills/frontier-software-factory":
                row["folder"] = "skills/frontier-agent-factory"
        manifest["agentSkills"] = [
            row for row in manifest["agentSkills"]
            if row["folder"] not in {"skills/frontier-user-experience", "skills/frontier-workspace"}
        ]
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8", newline="\n")
        ux = plugin / "skills/frontier-user-experience"
        if ux.exists():
            shutil.rmtree(ux)
        workspace = plugin / "skills/frontier-workspace"
        if workspace.exists():
            shutil.rmtree(workspace)
        current_factory = plugin / "skills/frontier-software-factory"
        old_factory = plugin / "skills/frontier-agent-factory"
        if current_factory.exists():
            current_factory.rename(old_factory)
        record = json.loads(
            (ROOT / "tests/fixtures/cowork-identity-originals.json").read_bytes()
        )
        historical_paths = set(record["shipped_paths"]["frontier-agent-factory"])
        for file_path in sorted(old_factory.rglob("*")):
            if file_path.is_file() and file_path.relative_to(old_factory).as_posix() not in historical_paths:
                file_path.unlink()
        (old_factory / "SKILL.md").write_text(
            (old_factory / "SKILL.md").read_text(encoding="utf-8").replace(
                "name: frontier-software-factory", "name: frontier-agent-factory"
            ), encoding="utf-8", newline="\n")
        path = plugin / ".claude-plugin/plugin.json"
        metadata = json.loads(path.read_text(encoding="utf-8"))
        metadata["version"] = "1.11.1"
        path.write_text(json.dumps(metadata), encoding="utf-8", newline="\n")
        for path in (plugin / "skills").glob("*/SKILL.md"):
            path.write_text(path.read_text(encoding="utf-8").replace(
                f'  version: "{version}"', '  version: "1.11.1"'), encoding="utf-8", newline="\n")

    def test_shipped_raw_booleans_are_quoted_with_unchanged_typed_values(self):
        lib = load("tools/fe_lib.py")
        installer = load("plugin/install/prepare_install.py")
        with tempfile.TemporaryDirectory() as directory:
            plugin = Path(directory) / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            self.historical_1111(plugin)
            for folder in sorted(installer.RELEASE_SKILLS_1111):
                path = plugin / folder / "SKILL.md"
                text = path.read_text(encoding="utf-8")
                block = text.split("---", 2)[1]
                name = path.parent.name
                optional = name in {"frontier-process", "frontier-agent-factory"}
                with self.subTest(name=name):
                    for key, value in (("optional", optional), ("requires_preview_ack", False)):
                        expected = f'  {key}: "{str(value).lower()}"'
                        self.assertIn(expected, block.splitlines(), name)
                    fields = lib.maturity_fields(lib.frontmatter(text))
                    installed = installer.frontmatter(path)
                    for parsed in (fields, installed):
                        self.assertIs(parsed["optional"], optional)
                        self.assertIs(parsed["requires_preview_ack"], False)
                        self.assertEqual(
                            parsed["maturity"], "preview" if name == "frontier-agent-factory" else "ga"
                        )

    def test_quoted_values_already_parse_as_native_installer_booleans(self):
        lib = load("tools/fe_lib.py")
        package = load("tools/build_package.py")
        installer = load("plugin/install/prepare_install.py")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "SKILL.md"
            path.write_text(
                '---\nname: frontier-process\nmetadata:\n  version: "1.11.1"\n'
                '  maturity: ga\n  optional: "true"\n  requires_preview_ack: "false"\n---\n',
                encoding="utf-8", newline="\n",
            )
            for fields in (
                package.frontmatter(path), installer.frontmatter(path),
                lib.maturity_fields(lib.frontmatter(path.read_text(encoding="utf-8"))),
            ):
                self.assertIs(fields["optional"], True)
                self.assertIs(fields["requires_preview_ack"], False)
                self.assertEqual(fields["maturity"], "ga")

    def test_raw_quote_checker_refuses_unquoted_and_wrongly_typed_spelling(self):
        lib = load("tools/fe_lib.py")
        self.assertTrue(callable(getattr(lib, "quoted_metadata_errors", None)),
                        "raw quote checker API missing")
        good = ('---\nname: frontier-process\nmetadata:\n'
                '  optional: "true"\n  requires_preview_ack: "false"\n---\n')
        self.assertEqual(lib.quoted_metadata_errors(good), [])
        self.assertEqual(lib.quoted_metadata_errors(good.replace("\n", "\r\n")), [])
        self.assertEqual(lib.quoted_metadata_errors(good.replace('"true"', '"false"')), [])
        self.assertEqual(lib.quoted_metadata_errors("no frontmatter"), ["SKILL.md frontmatter missing"])
        for key, value in (("optional", "true"), ("requires_preview_ack", "false")):
            line = f'  {key}: "{value}"\n'
            for replacement in (
                f"  {key}: {value}\n", f'  {key}: "0"\n', f"  {key}: 0\n",
                f"  {key}: '{value}'\n", f'    {key}: "{value}"\n', "",
                line + line, line + f"  {key}: {value}\n",
            ):
                with self.subTest(key=key, replacement=replacement):
                    errors = lib.quoted_metadata_errors(good.replace(line, replacement))
                    self.assertEqual(
                        errors, [f"{key} must use one quoted true/false in shipped SKILL metadata"]
                    )

    def test_repo_quote_gate_is_only_for_1111_registered_skills(self):
        checker = load("tools/check_repo.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            plugin = root / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            self.historical_1111(plugin)
            (root / "tools").mkdir()
            shutil.copyfile(ROOT / "tools/zip_stream.py", root / "tools/zip_stream.py")
            manifest_path = plugin / "package/manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            with mock.patch.object(checker, "ROOT", root), \
                    mock.patch.object(checker, "PLUGIN", plugin), \
                    mock.patch.object(checker, "SKILLS", plugin / "skills"):
                report = checker.Report()
                checker.check_skills(report)
                self.assertEqual(report.errors, [], "source-only unquoted FinOps must remain valid")
                path = plugin / "skills/frontier-blueprint/SKILL.md"
                path.write_text(
                    path.read_text(encoding="utf-8").replace('  optional: "false"', "  optional: false"),
                    encoding="utf-8", newline="\n",
                )
                expected = (
                    "[skills] frontier-blueprint: optional must use one quoted true/false "
                    "in shipped SKILL metadata"
                )
                for version in ("1.11.1", "1.11.0", None):
                    with self.subTest(version=version):
                        if version is None:
                            manifest.pop("version", None)
                        else:
                            manifest["version"] = version
                        manifest_path.write_text(json.dumps(manifest), encoding="utf-8", newline="\n")
                        report = checker.Report()
                        checker.check_skills(report)
                        quote_errors = [error for error in report.errors if "quoted true/false" in error]
                        self.assertEqual(quote_errors, [expected] if version == "1.11.1" else [])
                        if version == "1.11.0":
                            self.assertEqual(report.errors, [])

    def test_1111_inventory_is_finite_and_retains_only_source_finops(self):
        installer = load("plugin/install/prepare_install.py")
        lib = load("tools/fe_lib.py")
        shipped = sorted(installer.RELEASE_SKILLS_1110)
        source = shipped + ["skills/frontier-finops"]
        for check in (installer.skill_inventory_errors, lib.skill_inventory_errors):
            self.assertEqual(check("1.11.1", shipped, source, source_tree=True), [])
            self.assertEqual(check("1.11.1", shipped, shipped, source_tree=False), [])
            for listed, disk, source_tree in (
                (shipped[:-1], source, True),
                (shipped + [shipped[0]], shipped, False),
                (shipped, shipped[:-1], False),
                (source, source, False),
                (shipped, source + ["skills/frontier-unexpected"], True),
            ):
                with self.subTest(listed=listed, disk=disk, source_tree=source_tree):
                    self.assertTrue(check("1.11.1", listed, disk, source_tree=source_tree))
            self.assertTrue(check("1.12.0", shipped, source, source_tree=True))
            self.assertEqual(check("1.11.0", shipped, source, source_tree=True), [])

    def test_111_distribution_keeps_value_case_without_finops(self):
        package = load("tools/build_package.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            plugin = root / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            self.historical_1111(plugin)
            path = plugin / "package/manifest.json"
            manifest = json.loads(path.read_text(encoding="utf-8"))
            manifest["agentSkills"] = [
                row for row in manifest["agentSkills"]
                if row["folder"] != "skills/frontier-finops"
            ]
            path.write_text(json.dumps(manifest), encoding="utf-8")
            output = io.StringIO()
            with mock.patch.object(package, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                code = package.main(["--dist", str(root / "dist")])
            self.assertEqual(code, 0, output.getvalue())
            self.assertTrue((plugin / "skills/frontier-finops/SKILL.md").is_file())
            with zipfile.ZipFile(root / "dist/frontier-envisioning-plugin-1.11.1.zip") as archive:
                names = archive.namelist()
                self.assertFalse(any(name.startswith("skills/frontier-finops/") for name in names))
                self.assertIn("skills/frontier-value-case/SKILL.md", names)
                self.assertIn("skills/frontier-agent-factory/SKILL.md", names)
                install = json.loads(archive.read("install/plugin-install.json"))
                self.assertEqual(len(install["skills"]), 8)
                self.assertEqual(
                    {row["folder"] for row in install["skills"]},
                    {row["folder"] for row in manifest["agentSkills"]},
                )

    def test_111_does_not_allow_an_additional_omitted_skill(self):
        package = load("tools/build_package.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            plugin = root / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            path = plugin / "package/manifest.json"
            manifest = json.loads(path.read_text(encoding="utf-8"))
            manifest["agentSkills"] = [
                row for row in manifest["agentSkills"]
                if row["folder"] != "skills/frontier-value-case"
            ]
            path.write_text(json.dumps(manifest), encoding="utf-8")
            output = io.StringIO()
            with mock.patch.object(package, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                code = package.main(["--dist", str(root / "dist")])
            self.assertEqual(code, 1)
            self.assertIn("frontier-value-case", output.getvalue())
            self.assertFalse((root / "dist").exists())

    def test_packager_reads_maturity_and_optional_fields(self):
        package = load("tools/build_package.py")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "SKILL.md"
            path.write_text(
                '---\nname: frontier-finops\nmetadata:\n  version: "1.9.1"\n'
                '  maturity: preview\n  optional: true\n  requires_preview_ack: true\n---\n',
                encoding="utf-8",
            )
            fields = package.frontmatter(path)
            self.assertIn("maturity", fields, "package maturity fields missing")
            self.assertEqual(fields["maturity"], "preview")
            self.assertIs(fields["optional"], True)
            self.assertIs(fields["requires_preview_ack"], True)

    def test_current_skill_product_maturity_is_explicit(self):
        read = load("tools/fe_lib.py").frontmatter
        skills = sorted((ROOT / "plugin/skills").glob("*/SKILL.md"))
        manifest = json.loads((ROOT / "plugin/package/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "2.0.0")
        self.assertEqual(len(skills), 11)
        registered = {Path(row["folder"]).name for row in manifest["agentSkills"]}
        self.assertEqual(len(registered), 10)
        self.assertEqual({p.parent.name for p in skills} - {"frontier-finops"}, registered)
        for path in skills:
            fields = read(path.read_text(encoding="utf-8"))
            expected = "preview" if path.parent.name in {
                "frontier-finops", "frontier-software-factory", "frontier-workspace",
            } else "ga"
            self.assertEqual(fields.get("metadata.maturity"), expected, path.parent.name)

    def test_factory_is_optional_preview_without_a_cost_ack_gate(self):
        lib = load("tools/fe_lib.py")
        expected = {"maturity": "preview", "optional": True, "requires_preview_ack": False}
        self.assertEqual(lib.maturity_errors("frontier-software-factory", expected), [])
        for field, value in (("maturity", "ga"), ("optional", False),
                             ("requires_preview_ack", True), ("optional", 1),
                             ("requires_preview_ack", 0)):
            with self.subTest(field=field, value=value):
                self.assertTrue(lib.maturity_errors("frontier-software-factory", dict(expected, **{field: value})))
        self.assertTrue(lib.maturity_errors("frontier-blueprint", expected))
        self.assertTrue(lib.maturity_errors("frontier-finops", expected))

    def test_factory_installer_matrix_and_reinstall_never_grants_consent(self):
        self.install_probe("preview", True, requires_ack=False, name="frontier-software-factory")
        for version in ("1.7.1", "1.9.1"):
            self.install_probe("preview", True, requires_ack=False,
                               name="frontier-software-factory", installed_version=version)
        for field, value in (("maturity", "ga"), ("optional", False),
                             ("requires_preview_ack", True), ("requires_preview_ack", 0),
                             ("optional", 1)):
            with self.subTest(field=field, value=value):
                self.install_probe("preview", False, requires_ack=False,
                                   name="frontier-software-factory", override={field: value})

    def test_installer_does_not_allow_a_ga_wrapper_to_be_relabelled_preview(self):
        self.install_probe("preview", False, requires_ack=False, name="frontier-blueprint")

    def test_installer_reports_preview_but_does_not_acknowledge_it(self):
        self.install_probe("preview", True)

    def test_existing_finops_update_or_reinstall_never_inherits_cached_consent(self):
        for version in ("1.7.1", "1.9.1"):
            with self.subTest(installed_version=version):
                self.install_probe("preview", True, installed_version=version)

    def test_installer_rejects_maturity_metadata_mismatch(self):
        self.install_probe("ga", False)

    def test_installer_rejects_nonboolean_acknowledgement_metadata(self):
        self.install_probe("preview", False, requires_ack=1)

    def test_packager_rejects_nonoptional_finops_before_writing(self):
        package = load("tools/build_package.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            plugin = root / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            skill = plugin / "skills/frontier-finops/SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8").replace("  optional: true", "  optional: false"), encoding="utf-8")
            output = io.StringIO()
            with mock.patch.object(package, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                code = package.main(["--dist", str(root / "dist")])
            self.assertEqual(code, 1)
            self.assertTrue("frontier-finops" in output.getvalue(), "missing explicit maturity error")
            self.assertFalse((root / "dist").exists())

    def install_probe(self, maturity, valid, requires_ack=True, installed_version=None,
                      name="frontier-finops", override=None):
        installer = load("plugin/install/prepare_install.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            text = (
                f'---\nname: {name}\nmetadata:\n  version: "1.9.1"\n'
                '  maturity: preview\n  optional: true\n'
                f'  requires_preview_ack: {str(name == "frontier-finops").lower()}\n---\n'
            )
            skill = root / f"skills/{name}/SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text(text, encoding="utf-8")
            spec = {
                "plugin": "frontier-envisioning", "version": "1.9.1",
                "skills": [{
                    "name": name, "folder": f"skills/{name}",
                    "files": {"SKILL.md": hashlib.sha256(skill.read_bytes()).hexdigest()},
                    "maturity": maturity, "optional": True, "requires_preview_ack": requires_ack,
                }],
            }
            spec["skills"][0].update(override or {})
            plan = root / "install/plugin-install.json"
            plan.parent.mkdir()
            plan.write_text(json.dumps(spec), encoding="utf-8")
            installed = root / "installed"
            previous = installed / name / "SKILL.md"
            if installed_version:
                previous.parent.mkdir(parents=True)
                previous.write_text(
                    f'---\nname: {name}\nmetadata:\n  version: "{installed_version}"\n'
                    '  maturity: ga\n  preview_acknowledged: true\n---\n',
                    encoding="utf-8",
                )
                previous_bytes = previous.read_bytes()
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = installer.main(["--root", str(root), "--installed", str(installed)])
            result = json.loads(output.getvalue())
            self.assertEqual(code, 0 if valid else 1)
            self.assertEqual(result["verified"], valid)
            if valid:
                self.assertEqual(result["skills"][0]["maturity"], "preview")
                self.assertIs(result["skills"][0]["requires_preview_ack"], requires_ack)
                self.assertIn("not GA" if name == "frontier-finops" else "no source-transfer",
                              result["preview_notice"])
                self.assertIn("Preview", result["preview_notice"])
                self.assertNotIn("preview_acknowledged", result)
                self.assertNotIn("--acknowledge-finops-preview", "".join(result["copy_calls"]))
                if installed_version:
                    self.assertEqual(result["skills"][0]["installed_version"], installed_version)
                    self.assertEqual(result["skills"][0]["status"], "reinstall" if installed_version == "1.9.1" else "update")
                    self.assertEqual(previous.read_bytes(), previous_bytes)
            else:
                self.assertEqual(result["copy_calls"], [])
                self.assertTrue(result["problems"])
