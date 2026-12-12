"""Real-source and finite historical reference contracts (#108, #110)."""
import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from fe_lib import call_main, load_module, sha256_bytes  # noqa: E402

SCRIPTS = "plugin/skills/frontier-agent-identity/kit/scripts"
OLD_NATIVE = {
    "frontier-envisioning": "Rocket", "frontier-context-discovery": "DocumentSearch",
    "frontier-blueprint": "Organization", "frontier-solution-design": "BranchFork",
    "frontier-agent-identity": "PaintBrush", "frontier-value-case": "DataTrending",
    "frontier-process": "DataUsage", "frontier-agent-factory": "Box",
    "frontier-user-experience": "DesignIdeas",
}
OLD_GLYPHS = dict(zip(OLD_NATIVE, (
    "rocket", "database-search", "organization", "plug-connected", "contact-card",
    "data-trending", "task-list-ltr", "bot-add", "person-chat",
), strict=True))
NATIVE_113 = dict(OLD_NATIVE, **{"frontier-workspace": "FolderOpen"})
GLYPHS_113 = dict(OLD_GLYPHS, **{"frontier-workspace": "folder-open"})
CURRENT_NATIVE = {
    "frontier-envisioning": "Rocket",
    "frontier-context-discovery": "DocumentSearch",
    "frontier-blueprint": "Organization",
    "frontier-solution-design": "BranchFork",
    "frontier-agent-identity": "PaintBrush",
    "frontier-value-case": "DataTrending",
    "frontier-process": "DataUsage",
    "frontier-software-factory": "Box",
    "frontier-user-experience": "DesignIdeas",
    "frontier-workspace": "FolderOpen",
}
CURRENT_GLYPHS = {
    ("frontier-software-factory" if name == "frontier-agent-factory" else name): glyph
    for name, glyph in GLYPHS_113.items()
}


class SkillBrandkit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_module(ROOT / "tools/skill_brandkit.py", "brandkit_contract")

    def source_copy(self, target, *, version="2.0.0"):
        self.assertTrue(callable(getattr(self.module, "native_for_version", None)),
                        "finite version-aware native mapping is missing")
        native = self.module.native_for_version(version)
        sources = [
            "tools/fe_lib.py", "tools/skill_brandkit.py", "plugin/package/manifest.json",
            f"{SCRIPTS}/raster.py", f"{SCRIPTS}/identity_lib.py",
            self.module.GLYPH_PATH,
        ]
        source_skills = {
            name: ("frontier-software-factory"
                   if name == "frontier-agent-factory"
                   and not (ROOT / f"plugin/skills/{name}/SKILL.md").exists()
                   else name)
            for name in native
        }
        for name, source_name in source_skills.items():
            dest = target / f"plugin/skills/{name}/SKILL.md"
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / f"plugin/skills/{source_name}/SKILL.md", dest)
        for relative in sources:
            dest = target / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, dest)
        if version != "2.0.0":
            # Synthetic old policy fixture, not historical source reproduction.
            path = target / "plugin/package/manifest.json"
            product = json.loads(path.read_bytes())
            product["version"] = version
            product["agentSkills"] = [{"folder": f"skills/{name}"} for name in native]
            path.write_bytes(self.module.json_bytes(product))
            for name, source_name in source_skills.items():
                path = target / f"plugin/skills/{name}/SKILL.md"
                text = path.read_text(encoding="utf-8")
                if name != source_name:
                    text = text.replace(f"name: {source_name}", f"name: {name}", 1)
                path.write_text(text.replace('version: "2.0.0"', f'version: "{version}"', 1),
                                encoding="utf-8", newline="\n")

    def test_exact_finite_mapping_preserves_old_nine_and_refuses_unnamed_versions(self):
        module = self.module
        self.assertEqual(module.NATIVE, OLD_NATIVE)
        self.assertEqual(module.GLYPHS, OLD_GLYPHS)
        self.assertTrue(callable(getattr(module, "native_for_version", None)),
                        "finite version-aware native mapping is missing")
        self.assertTrue(callable(getattr(module, "glyphs_for_version", None)),
                        "finite version-aware documentation mapping is missing")
        for version in ("1.12.1", "1.12.2"):
            self.assertEqual(module.native_for_version(version), OLD_NATIVE)
            self.assertEqual(module.glyphs_for_version(version), OLD_GLYPHS)
        self.assertEqual(module.native_for_version("1.13.0"), NATIVE_113)
        self.assertEqual(module.glyphs_for_version("1.13.0"), GLYPHS_113)
        self.assertEqual(module.native_for_version("2.0.0"), CURRENT_NATIVE)
        self.assertEqual(module.glyphs_for_version("2.0.0"), CURRENT_GLYPHS)
        for version in ("1.12.0", "1.12.3", "1.13.1", "2.0.1", None, ["2.0.0"], True):
            for helper in (module.native_for_version, module.glyphs_for_version):
                with self.subTest(version=version, helper=helper.__name__), self.assertRaises(ValueError):
                    helper(version)
        native = module.native_for_version("2.0.0")
        native["frontier-workspace"] = "Unknown"
        self.assertEqual(module.native_for_version("1.13.0"), NATIVE_113)
        self.assertEqual(module.native_for_version("2.0.0"), CURRENT_NATIVE)

    def test_synthetic_old_profiles_keep_nine_geometry_palette_and_manifest_shape(self):
        module = self.module
        current = module.expected_files()
        for version in ("1.12.1", "1.12.2", "1.13.0"):
            with self.subTest(version=version), tempfile.TemporaryDirectory() as temp:
                root = Path(temp) / "source"
                self.source_copy(root, version=version)
                files = module.expected_files(root)
                manifest = json.loads(files["manifest.json"])
                self.assertEqual(manifest["version"], version)
                expected_names = list(module.native_for_version(version))
                self.assertEqual(len(files), 2 * len(expected_names) + 4)
                self.assertEqual([row["name"] for row in manifest["skills"]], expected_names)
                if version != "1.13.0":
                    self.assertNotIn("additional_glyphs", manifest)
                if version != "1.13.0":
                    self.assertNotIn("tools/skill_brandkit.py", manifest["sources"])
                self.assertEqual(
                    manifest["source_baseline"]["revision"],
                    ("b397e96dbe8458a5892d497ff05c17aa9c52030b"
                     if version == "1.13.0"
                     else "a1479f5792877ed06ebbe69d50797b026b69caa2"),
                )
                for name in expected_names:
                    for suffix in ("svg", "png"):
                        asset = f"assets/{name}.{suffix}"
                        self.assertEqual(files[asset], current[asset])

    def test_real_registered_sources_distinct_assets_and_exclusive_build(self):
        module = self.module
        self.assertEqual(module.check(ROOT, ROOT / "docs/brandkit"), [])
        expected = module.expected_files()
        self.assertEqual(len(expected), 26)
        manifest = json.loads(expected["manifest.json"])
        self.assertEqual(manifest["schema"], "frontier-skill-brandkit/1.0")
        self.assertEqual(manifest["version"], "2.0.0")
        self.assertEqual([row["name"] for row in manifest["skills"]], list(CURRENT_NATIVE))
        self.assertEqual(len({row["glyph"] for row in manifest["skills"]}), 10)
        self.assertEqual(len({expected[row["svg"]["path"]] for row in manifest["skills"]}), 10)
        self.assertEqual(len({expected[row["png"]["path"]] for row in manifest["skills"]}), 10)
        self.assertIn("Requirements Package handover", expected["README.md"].decode("utf-8"))
        self.assertIn("frontier-software-factory.svg", expected["README.md"].decode("utf-8"))
        self.assertEqual(manifest["source_baseline"]["revision"],
                         "4937019997a5c841038f9f0d4c014a0ce8b4aeef")
        self.assertIn("tools/skill_brandkit.py", manifest["sources"])
        self.assertEqual(manifest["additional_glyphs"]["folder-open"], {
            "source_url": (
                "https://raw.githubusercontent.com/microsoft/fluentui-system-icons/"
                "91e52acae0cb84401d22a20e893a4b050218344d/assets/Folder%20Open/"
                "SVG/ic_fluent_folder_open_24_filled.svg"
            ),
            "revision": "91e52acae0cb84401d22a20e893a4b050218344d",
            "observed": "2026-12-05", "license": "MIT",
            "path_sha256": sha256_bytes(module.FOLDER_OPEN_FILLED.encode("utf-8")),
        })
        self.assertEqual(sum(row["maturity"] == "ga" for row in manifest["skills"]), 8)
        for source, digest in manifest["sources"].items():
            self.assertEqual(sha256_bytes((ROOT / source).read_bytes()), digest)
        for row in manifest["skills"]:
            name = row["name"]
            self.assertEqual(row["native_icon"], CURRENT_NATIVE[name])
            self.assertEqual(row["glyph"], CURRENT_GLYPHS[name])
            self.assertEqual(row["maturity"],
                             "preview" if name in {"frontier-software-factory", "frontier-workspace"} else "ga")
            self.assertIs(row["optional"], name in {
                "frontier-process", "frontier-software-factory",
                "frontier-user-experience", "frontier-workspace",
            })
            self.assertIs(row["requires_preview_ack"], False)
            for kind in ("svg", "png"):
                asset = row[kind]
                self.assertEqual(asset["sha256"], sha256_bytes(expected[asset["path"]]))
                self.assertEqual(asset["bytes"], len(expected[asset["path"]]))
        notice = expected["fluent-license.txt"].decode()
        self.assertEqual(notice, module.NOTICE)
        for clause in (
            "MIT License", "Copyright (c) 2020 Microsoft Corporation",
            "Permission is hereby granted, free of charge",
            "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell",
            "The above copyright notice and this permission notice shall be included",
            'THE SOFTWARE IS PROVIDED "AS IS"', "AUTHORS OR COPYRIGHT HOLDERS",
            "OUT OF OR IN CONNECTION WITH THE SOFTWARE",
        ):
            self.assertIn(clause, notice)
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "new" / "nested" / "reference"
            self.assertFalse(out.parent.exists())
            module.build(ROOT, out)
            self.assertEqual(module.check(ROOT, out), [])
            before = {p.relative_to(out).as_posix(): p.read_bytes() for p in out.rglob("*") if p.is_file()}
            self.assertEqual(before, expected)
            repeat = Path(temp) / "repeat"
            module.build(ROOT, repeat)
            repeated = {p.relative_to(repeat).as_posix(): p.read_bytes()
                        for p in repeat.rglob("*") if p.is_file()}
            tracked = {p.relative_to(ROOT / "docs/brandkit").as_posix(): p.read_bytes()
                       for p in (ROOT / "docs/brandkit").rglob("*") if p.is_file()}
            self.assertEqual(repeated, before)
            self.assertEqual(before, tracked)
            with self.assertRaisesRegex(ValueError, " exists"):
                module.build(ROOT, out)
            self.assertEqual(before, {
                p.relative_to(out).as_posix(): p.read_bytes() for p in out.rglob("*") if p.is_file()
            })

    def test_actual_glyph_data_errors_refuse_output_without_fallback(self):
        module = self.module
        original = json.loads((ROOT / module.GLYPH_PATH).read_bytes())
        for change in ("missing", "source", "license", "source-url", "grid", "empty", "injection",
                       "number", "infinite", "blank", "duplicate", "folder-duplicate"):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as temp:
                root = Path(temp) / "source"
                self.source_copy(root)
                lib = copy.deepcopy(original)
                if change == "missing":
                    del lib["glyphs"]["rocket"]
                elif change == "source":
                    lib["glyphs"]["rocket"]["source"] = "unverified"
                elif change == "license":
                    lib["sources"]["fluent"]["license"] = "unknown"
                elif change == "source-url":
                    lib["sources"]["fluent"]["url"] = "https://example.invalid/unverified"
                elif change == "grid":
                    lib["viewBox"] = 25
                elif change == "duplicate":
                    lib["glyphs"]["person-chat"] = copy.deepcopy(lib["glyphs"]["rocket"])
                elif change == "folder-duplicate":
                    lib["glyphs"]["folder-open"] = copy.deepcopy(lib["glyphs"]["rocket"])
                else:
                    lib["glyphs"]["rocket"]["filled"] = {
                        "empty": [], "injection": ['M0 0"><script/>'],
                        "number": ["M0"], "infinite": ["M1e309 0L1 1Z"], "blank": ["M0 0Z"],
                    }[change]
                glyph_file = root / module.GLYPH_PATH
                glyph_file.write_bytes(module.json_bytes(lib))
                out = Path(temp) / "new" / "nested" / "output"
                before = glyph_file.read_bytes()
                with self.assertRaises(ValueError):
                    module.render_assets(lib, root, version="2.0.0")
                with self.assertRaises(ValueError):
                    module.build(root, out)
                self.assertFalse(out.exists())
                self.assertFalse((Path(temp) / "new").exists())
                self.assertEqual(glyph_file.read_bytes(), before)

    def test_current_folder_geometry_guards_and_trusted_helper_source_mismatch(self):
        module = self.module
        original = (ROOT / module.GLYPH_PATH).read_bytes()
        for path in ("", 'M0 0"><script/>', "M0", "M0 0Z", "M1e309 0L1 1Z"):
            with self.subTest(path=path), tempfile.TemporaryDirectory() as temp:
                root = Path(temp) / "source"
                self.source_copy(root)
                with mock.patch.object(module, "FOLDER_OPEN_FILLED", path), self.assertRaises(ValueError):
                    module.build(root, Path(temp) / "new")
                self.assertFalse((Path(temp) / "new").exists())
                self.assertEqual((root / module.GLYPH_PATH).read_bytes(), original)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "source"
            self.source_copy(root)
            (root / f"{SCRIPTS}/raster.py").write_bytes(b"raise AssertionError('must never execute')")
            with self.assertRaisesRegex(ValueError, "trusted repository helper"):
                module.build(root, Path(temp) / "new")
            self.assertFalse((Path(temp) / "new").exists())

    def test_actual_metadata_uses_shared_typed_guards_and_exact_native_icon(self):
        module = self.module
        name = "frontier-envisioning"
        text = (ROOT / f"plugin/skills/{name}/SKILL.md").read_text(encoding="utf-8")
        fields = module.skill_metadata(text, name, "2.0.0")
        self.assertEqual(fields["native_icon"], "Rocket")
        self.assertEqual(fields["maturity"], "ga")
        self.assertIs(fields["optional"], False)
        self.assertIs(fields["requires_preview_ack"], False)
        changes = [
            ('optional: "false"', "optional: false"),
            ('optional: "false"', 'optional: "1"'),
            ('optional: "false"', 'optional: "true"'),
            ('requires_preview_ack: "false"', 'requires_preview_ack: "true"'),
            ("maturity: ga", "maturity: preview"),
            ("icon: Rocket", "icon: Unknown"),
            ("  icon: Rocket", "  icon: Rocket\n  icon: Rocket"),
            ("  icon: Rocket\n", ""),
            ('version: "2.0.0"', 'version: "0.0.0"'),
        ]
        for old, new in changes:
            with self.subTest(new=new), self.assertRaises(ValueError):
                module.skill_metadata(text.replace(old, new, 1), name, "2.0.0")
        for name in ("frontier-software-factory", "frontier-workspace"):
            text = (ROOT / f"plugin/skills/{name}/SKILL.md").read_text(encoding="utf-8")
            fields = module.skill_metadata(text, name, "2.0.0")
            self.assertEqual(fields["maturity"], "preview")
            self.assertIs(fields["optional"], True)
            for old, new in (
                ('optional: "true"', "optional: true"),
                ('optional: "true"', 'optional: "false"'),
                ("maturity: preview", "maturity: ga"),
                ('requires_preview_ack: "false"', 'requires_preview_ack: "true"'),
            ):
                with self.subTest(name=name, new=new), self.assertRaises(ValueError):
                    module.skill_metadata(text.replace(old, new, 1), name, "2.0.0")

    def test_cli_reports_expected_errors_but_does_not_mask_programmer_errors(self):
        module = self.module
        for error in (KeyError("programmer"), TypeError("programmer")):
            for mode in ([], ["--check"]):
                with self.subTest(error=type(error), mode=mode), mock.patch.object(
                    module, "expected_files", side_effect=error,
                ):
                    with tempfile.TemporaryDirectory() as temp, self.assertRaises(type(error)):
                        module.main(["--out", str(Path(temp) / "reference"), *mode])
        for error in (ValueError("invalid source data"), OSError("source unavailable")):
            with self.subTest(error=type(error)), mock.patch.object(module, "expected_files", side_effect=error):
                with tempfile.TemporaryDirectory() as temp:
                    code, diagnostic = call_main(module, ["--out", str(Path(temp) / "reference")])
                    self.assertNotEqual(code, 0)
                    self.assertIn(str(error), diagnostic)
                    self.assertFalse((Path(temp) / "reference").exists())

    def test_actual_output_tampering_missing_extra_and_input_boundaries_never_repair(self):
        module = self.module
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "reference"
            module.build(ROOT, out)
            original = {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}
            targets = ("manifest.json", "fluent-license.txt", "assets/frontier-envisioning.svg",
                       "assets/frontier-envisioning.png", "missing", "unexpected")
            for name in targets:
                with self.subTest(name=name):
                    path = out / ("assets/frontier-envisioning.png" if name == "missing" else name)
                    if name == "missing":
                        path.unlink()
                    else:
                        path.write_bytes(b"tampered")
                    before = {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}
                    self.assertTrue(module.check(ROOT, out))
                    self.assertEqual(before, {
                        p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()
                    })
                    if name == "unexpected":
                        path.unlink()
                    else:
                        path.write_bytes(original[path.relative_to(out)])
        for change in ("oversize", "registration", "order", "future", "unnamed", "version-type"):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as temp:
                root = Path(temp) / "source"
                self.source_copy(root)
                if change == "oversize":
                    (root / module.GLYPH_PATH).write_bytes(b" " * 262145)
                else:
                    path = root / "plugin/package/manifest.json"
                    manifest = json.loads(path.read_bytes())
                    if change == "registration":
                        manifest["agentSkills"][0]["folder"] = "skills/frontier-finops"
                    elif change == "order":
                        manifest["agentSkills"].reverse()
                    elif change == "future":
                        manifest["version"] = "2.0.1"
                    elif change == "unnamed":
                        manifest["version"] = "1.13.1"
                    else:
                        manifest["version"] = ["1.12.2"]
                    path.write_bytes(module.json_bytes(manifest))
                out = Path(temp) / "new" / "nested" / "reference"
                with self.assertRaises(ValueError):
                    module.build(root, out)
                self.assertFalse(out.exists())
                self.assertFalse((Path(temp) / "new").exists())


if __name__ == "__main__":
    unittest.main()
