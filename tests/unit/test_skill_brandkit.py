"""Real-source contracts for the repository-only nine-skill reference (#108)."""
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


class SkillBrandkit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_module(ROOT / "tools/skill_brandkit.py", "brandkit_contract")

    def source_copy(self, target):
        sources = [
            "tools/fe_lib.py", "plugin/package/manifest.json",
            f"{SCRIPTS}/raster.py", f"{SCRIPTS}/identity_lib.py",
            self.module.GLYPH_PATH,
            *(f"plugin/skills/{name}/SKILL.md" for name in self.module.NATIVE),
        ]
        for relative in sources:
            dest = target / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, dest)

    def test_real_registered_sources_distinct_assets_and_exclusive_build(self):
        module = self.module
        self.assertEqual(module.check(ROOT, ROOT / "docs/brandkit"), [])
        expected = module.expected_files()
        self.assertEqual(len(expected), 22)
        self.assertEqual(expected, module.expected_files())
        manifest = json.loads(expected["manifest.json"])
        self.assertEqual(manifest["schema"], "frontier-skill-brandkit/1.0")
        self.assertEqual(manifest["version"], "1.12.2")
        self.assertEqual([row["name"] for row in manifest["skills"]], list(module.NATIVE))
        self.assertEqual(len({row["glyph"] for row in manifest["skills"]}), 9)
        self.assertEqual(len({expected[row["svg"]["path"]] for row in manifest["skills"]}), 9)
        self.assertEqual(len({expected[row["png"]["path"]] for row in manifest["skills"]}), 9)
        for source, digest in manifest["sources"].items():
            self.assertEqual(sha256_bytes((ROOT / source).read_bytes()), digest)
        for row in manifest["skills"]:
            name = row["name"]
            self.assertEqual(row["native_icon"], module.NATIVE[name])
            self.assertEqual(row["glyph"], module.GLYPHS[name])
            self.assertEqual(row["maturity"], "preview" if name == "frontier-agent-factory" else "ga")
            self.assertIs(row["optional"], name in {
                "frontier-process", "frontier-agent-factory", "frontier-user-experience",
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
            with self.assertRaisesRegex(ValueError, " exists"):
                module.build(ROOT, out)
            self.assertEqual(before, {
                p.relative_to(out).as_posix(): p.read_bytes() for p in out.rglob("*") if p.is_file()
            })

    def test_actual_glyph_data_errors_refuse_output_without_fallback(self):
        module = self.module
        original = json.loads((ROOT / module.GLYPH_PATH).read_bytes())
        for change in ("missing", "source", "license", "grid", "empty", "injection", "number", "infinite", "blank"):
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
                elif change == "grid":
                    lib["viewBox"] = 25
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
                    module.render_assets(lib, root)
                with self.assertRaises(ValueError):
                    module.build(root, out)
                self.assertFalse(out.exists())
                self.assertFalse((Path(temp) / "new").exists())
                self.assertEqual(glyph_file.read_bytes(), before)

    def test_actual_metadata_uses_shared_typed_guards_and_exact_native_icon(self):
        module = self.module
        name = "frontier-envisioning"
        text = (ROOT / f"plugin/skills/{name}/SKILL.md").read_text(encoding="utf-8")
        fields = module.skill_metadata(text, name, "1.12.2")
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
            ('version: "1.12.2"', 'version: "0.0.0"'),
        ]
        for old, new in changes:
            with self.subTest(new=new), self.assertRaises(ValueError):
                module.skill_metadata(text.replace(old, new, 1), name, "1.12.2")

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
        for change in ("oversize", "registration", "future", "version-type"):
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
                    elif change == "future":
                        manifest["version"] = "1.12.3"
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
