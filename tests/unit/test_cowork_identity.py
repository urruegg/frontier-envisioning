"""Lossless Identity consolidation, literal seed input and configured full-kit parity."""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path

from tests.unit._util import ROOT, load

IDENTITY = ROOT / "plugin/skills/frontier-agent-identity"
SNAPSHOT = ROOT / "tests/fixtures/cowork-identity-originals.json"
BRAND = ROOT / "tests/fixtures/caldova-brand.json"
REMOVED = {
    "references/brand-discovery.md",
    "references/kit-reference.md",
    "examples/caldova-brand.json",
}


def section_body(text):
    """Demote Markdown headings only; preserve complete bodies and fenced code."""
    body = text.split("\n", 1)[1].lstrip("\n")
    lines = []
    fenced = False
    for line in body.splitlines(keepends=True):
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and re.match(r"#{1,5} ", line):
            line = "#" + line
        lines.append(line)
    return "".join(lines)


def consolidated(record):
    refs = record["references"]
    brand = bytes.fromhex(record["brand_hex"]).decode("utf-8")
    return (
        refs["identity-method.md"]
        + '\n<a id="brand-discovery"></a>\n\n## Brand discovery for the identity kit\n\n'
        + section_body(refs["brand-discovery.md"])
        + '\n<a id="kit-reference"></a>\n\n## Identity kit reference\n\n'
        + section_body(refs["kit-reference.md"])
        + '\n<a id="caldova-brand-example"></a>\n\n## Complete Caldova brand example\n\n```json\n'
        + brand.rstrip("\n") + "\n```\n"
    )


def file_bytes(root):
    """Use the strict actual-tree reader: no cache or unexpected-file filtering."""
    return {name: (root / name).read_bytes() for name in load("tools/fe_lib.py").tree_hashes(root)}


class CoworkIdentity(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(SNAPSHOT.read_bytes())
        self.lib = load("tools/fe_lib.py")
        modules, path = sys.modules.copy(), sys.path[:]
        self.module_roots = [IDENTITY]

        def restore():
            sys.path[:] = path
            for name in set(sys.modules) - set(modules):
                source = Path(getattr(sys.modules[name], "__file__", "") or ".")
                if any(source.is_relative_to(root) for root in self.module_roots):
                    del sys.modules[name]
            for name, module in modules.items():
                if sys.modules.get(name) is not module:
                    sys.modules[name] = module

        self.addCleanup(restore)

    def test_references_brand_anchors_and_fences_are_lossless(self):
        actual = (IDENTITY / "references/identity-method.md").read_text(encoding="utf-8")
        self.assertEqual(actual, consolidated(self.record))
        original_brand = bytes.fromhex(self.record["brand_hex"])
        self.assertEqual(BRAND.read_bytes(), original_brand)
        embedded = actual.rsplit("```json\n", 1)[1].split("\n```", 1)[0] + "\n"
        self.assertEqual(embedded.encode("utf-8"), original_brand)
        self.assertEqual(json.loads(embedded), json.loads(BRAND.read_bytes()))
        for name in REMOVED:
            self.assertFalse((IDENTITY / name).exists(), name)
        skill = (IDENTITY / "SKILL.md").read_text(encoding="utf-8")
        for anchor in ("brand-discovery", "kit-reference", "caldova-brand-example"):
            self.assertEqual(actual.count(f'<a id="{anchor}"></a>'), 1, anchor)
            self.assertIn(f"references/identity-method.md#{anchor}", skill)
        self.assertIn("Follow [Brand discovery](references/identity-method.md#brand-discovery).", skill)
        self.assertIn("Layout and options: [Identity kit reference](references/identity-method.md#kit-reference).", skill)
        self.assertIn("Scripts, kit and the other demo examples are unchanged.", skill)
        for name in REMOVED:
            self.assertNotIn(name, skill)
        self.assertIn('str(ROOT / "tests/fixtures/caldova-brand.json")',
                      (ROOT / "tools/selftest.py").read_text(encoding="utf-8"))

    def test_scripts_kit_two_examples_and_exact_twenty_extras_are_preserved(self):
        actual = self.lib.tree_hashes(IDENTITY)
        self.assertEqual(len(actual), 21)
        self.assertEqual(len(self.record["unchanged"]), 19)
        self.assertEqual(
            set(actual),
            set(self.record["unchanged"]) | {"SKILL.md", "references/identity-method.md"},
        )
        self.assertEqual(self.lib.skill_file_errors(IDENTITY, actual, "Identity"), [])
        for name, digest in self.record["unchanged"].items():
            self.assertEqual(actual[name], digest, name)

    def test_all_eight_shipped_source_path_sets_match_the_bounded_change(self):
        installer = load("plugin/install/prepare_install.py")
        names = {Path(folder).name for folder in installer.RELEASE_SKILLS_1111}
        self.assertEqual(len(names), 8)
        self.assertEqual(set(self.record["shipped_paths"]), names)
        counts = {}
        for name, original_paths in self.record["shipped_paths"].items():
            expected = set(original_paths)
            if name == "frontier-agent-identity":
                expected -= REMOVED
            actual = self.lib.tree_hashes(ROOT / "plugin/skills" / name)
            self.assertEqual(set(actual), expected, name)
            counts[name] = len(actual)
        # Task4/5 own other budgets; this test proves Task3's exact bounded path change.
        base = ROOT / "plugin/skills/frontier-process"
        expected_files = self.lib.tree_hashes(base)
        with tempfile.TemporaryDirectory() as directory:
            draft = Path(directory) / "frontier-process"
            shutil.copytree(base, draft)
            (draft / "unexpected.txt").write_bytes(b"not in the original source inventory")
            self.assertTrue(any("not part of the release" in error for error in
                                self.lib.skill_file_errors(draft, expected_files, "source", budget=False)))
        print("Task3 actual shipped source counts:", json.dumps(counts, sort_keys=True))

    def test_literal_original_and_moved_brand_seed_complete_outputs_identically(self):
        blueprint = ROOT / "plugin/skills/frontier-blueprint/examples/caldova-blueprint.json"
        script = IDENTITY / "scripts/seed_identity.py"
        self.assertEqual(self.lib.sha256_file(script), self.record["unchanged"]["scripts/seed_identity.py"])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            original_brand = root / "original-brand.json"
            original_brand.write_bytes(bytes.fromhex(self.record["brand_hex"]))
            outputs = []
            for label, brand in (("original", original_brand), ("moved", BRAND)):
                out = root / label
                result = subprocess.run(
                    [sys.executable, "-B", str(script), "--blueprint", str(blueprint),
                     "--brand", str(brand), "--prefix", "cal", "--out-dir", str(out),
                     "--date", "2026-10-30"],
                    capture_output=True, text=True, encoding="utf-8", timeout=120,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                outputs.append(file_bytes(out))
            self.assertEqual(set(outputs[0]), {"agent-identity.json", "palette.json", "seed-report.md"})
            self.assertEqual(outputs[0], outputs[1])
            config = json.loads(outputs[1]["agent-identity.json"])
            self.assertEqual(len(config["agents"]), 33)
            self.assertEqual(config["date"], "2026-10-30")
            self.assertEqual(config["naming"]["publisherPrefix"], "cal")
            print("Task3 seed full-byte parity:", json.dumps({
                name: {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
                for name, data in outputs[1].items()
            }, sort_keys=True))

    def build_full(self, source, out):
        started = time.perf_counter()
        maker = self.lib.load_module(source / "scripts/make_kit.py", "cowork_identity_maker")
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = maker.main([
                "--config", str(source / "examples/caldova-agent-identity.json"),
                "--palette", str(source / "examples/caldova-palette.json"),
                "--out", str(out), "--no-png", "--zip", "identity-parity",
            ])
        self.assertEqual(code, 0, buffer.getvalue())
        # The inspected maker prints a single multiline JSON summary on success.
        summary = json.loads(buffer.getvalue())
        self.assertEqual(summary["tests"], "passed", summary)
        self.assertEqual(summary["validation"]["errors"], [], summary)
        self.assertEqual(summary["files"], len(file_bytes(out)))
        archive = Path(summary["zip"]["path"])
        demo = load("tools/build_demo.py")
        demo.canonicalise_outputs(out, archive)
        raster = load("tools/demo_raster.py")
        # Paired old-kit parity only: the named historical 1.11.0 profile, not 1.11.1 approval.
        report = raster.replay(out, version="1.11.0")
        self.assertEqual(report["verified_inputs"], 205)
        self.assertEqual(report["restored"], 223)
        self.assertEqual(report["current_input_profile"]["version"], "1.11.0")
        builder = maker.load_kit_module(out / "scripts", "build_identity_assets")
        docs = maker.load_kit_module(out / "scripts", "identity_docs")
        config = json.loads((out / "config/agent-identity.json").read_bytes())
        palette = json.loads((out / "config/palette.json").read_bytes())
        readme = docs.readme_md(config, palette, builder.by_journey(config, palette), True).encode("utf-8")
        self.assertEqual(hashlib.sha256(readme).hexdigest(), report["readme_sha256"])
        (out / "README.md").write_bytes(readme)
        result = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", "scripts/tests", "-v"],
            cwd=out, capture_output=True, text=True, encoding="utf-8", timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertRegex(result.stderr, r"Ran [1-9]\d* tests")
        maker.zip_dir(out, archive)
        demo.canonicalise_outputs(out, archive)
        with zipfile.ZipFile(archive) as package:
            archive_contents = {entry.filename: package.read(entry)
                                for entry in package.infolist() if not entry.is_dir()}
        self.assertEqual(len(archive_contents), 429)
        print("Task3 configured generated-kit tests:", source.name)
        print(result.stdout + result.stderr)
        complete = file_bytes(out)
        print("Task3 generated-kit proof:", json.dumps({
            "source": source.name, "maker": summary, "raster": report,
            "complete_files": len(complete), "seconds": round(time.perf_counter() - started, 3),
        }, sort_keys=True))
        return complete, archive_contents

    def test_original_and_consolidated_complete_429_file_kits_are_identical(self):
        current = self.lib.tree_hashes(IDENTITY)
        self.assertEqual(
            set(current),
            set(self.record["unchanged"]) | {"SKILL.md", "references/identity-method.md"},
        )
        for name, digest in self.record["unchanged"].items():
            self.assertEqual(current[name], digest, name)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.module_roots.append(root)
            original = root / "original-source"
            # Reconstruct only measured original inputs, never filtered copies or SKILL metadata.
            for name in self.record["unchanged"]:
                target = original / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((IDENTITY / name).read_bytes())
            for name, text in self.record["references"].items():
                target = original / "references" / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8", newline="\n")
            (original / "examples/caldova-brand.json").write_bytes(bytes.fromhex(self.record["brand_hex"]))
            self.assertEqual(len(file_bytes(original)), 23)  # Original SKILL is not a maker input.
            before, original_zip = self.build_full(original, root / "original/caldova-agent-identity")
            after, consolidated_zip = self.build_full(IDENTITY, root / "consolidated/caldova-agent-identity")
            self.assertEqual(len(before), 429)
            self.assertEqual(len(after), 429)
            self.assertEqual(set(before), set(after))
            self.assertEqual(before, after)
            self.assertEqual(original_zip, consolidated_zip)
            print("Task3 complete-kit parity: 429/429 exact regular paths and full bytes identical.")


if __name__ == "__main__":
    unittest.main()
