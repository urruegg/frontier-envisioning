# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Distribution privacy and transparent intake-owner redaction."""
from __future__ import annotations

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
from tests.unit.test_docs_demo import html as core_demo_html

packager = load("tools/build_package.py")


def zip_bytes(files: dict[str, bytes]) -> bytes:
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    return stream.getvalue()


class DistributionPrivacy(unittest.TestCase):
    def test_software_factory_2_0_has_exact_bounded_file_budget(self):
        base = ROOT / "plugin/skills/frontier-software-factory"
        files = {
            path.relative_to(base).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in packager.files_under(base)
        }

        self.assertEqual(packager.skill_file_errors(base, files, "factory"), [])

        with tempfile.TemporaryDirectory() as tmp:
            copied = Path(tmp) / "frontier-software-factory"
            shutil.copytree(base, copied)
            overflow = copied / "references/overflow.txt"
            overflow.write_bytes(b"one file over the finite 2.0 inventory\n")
            copied_files = {
                path.relative_to(copied).as_posix(): hashlib.sha256(
                    path.read_bytes()
                ).hexdigest()
                for path in copied.rglob("*")
                if path.is_file()
            }

            errors = packager.skill_file_errors(copied, copied_files, "factory")

        self.assertIn(
            "24 files besides root SKILL.md exceed the limit of 23",
            "\n".join(errors),
        )

        with tempfile.TemporaryDirectory() as tmp:
            historical = Path(tmp) / "frontier-software-factory"
            shutil.copytree(base, historical)
            skill = historical / "SKILL.md"
            skill.write_text(
                skill.read_text(encoding="utf-8").replace(
                    'version: "2.0.0"', 'version: "1.13.0"'
                ),
                encoding="utf-8",
            )
            historical_files = {
                path.relative_to(historical).as_posix(): hashlib.sha256(
                    path.read_bytes()
                ).hexdigest()
                for path in historical.rglob("*")
                if path.is_file()
            }

            errors = packager.skill_file_errors(
                historical, historical_files, "historical factory"
            )

        self.assertIn(
            "23 files besides root SKILL.md exceed the limit of 20",
            "\n".join(errors),
        )

    def test_shipped_source_cache_or_twenty_first_extra_blocks_all_package_writes(self):
        for change in ("cache", "overflow"):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                plugin = root / "plugin"
                shutil.copytree(ROOT / "plugin", plugin)
                inventory = plugin / "install/plugin-install.json"
                before = inventory.read_bytes()
                relative = ("skills/frontier-process/__pycache__/cache.pyc" if change == "cache"
                            else "skills/frontier-agent-identity/references/overflow.txt")
                extra = plugin / relative
                extra.parent.mkdir(parents=True, exist_ok=True)
                extra.write_bytes(b"not shipped")
                output = io.StringIO()
                with mock.patch.object(packager, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                    code = packager.main(["--dist", str(root / "dist")])
                self.assertEqual(code, 1, output.getvalue())
                reason = ("cache" if change == "cache" else
                          "24 files besides root SKILL.md exceed the limit of 23")
                self.assertIn(reason, output.getvalue())
                self.assertEqual(inventory.read_bytes(), before)
                self.assertFalse((root / "dist").exists())

    def test_repository_shipped_quote_cache_and_budget_gates_are_wired(self):
        checker = load("tools/check_repo.py")
        for change, reason in (
            ("quote", "quoted"), ("cache", "cache"),
            ("overflow", "24 files besides root SKILL.md exceed the limit of 23"),
        ):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                plugin = root / "plugin"
                shutil.copytree(ROOT / "plugin", plugin)
                (root / "tools").mkdir()
                shutil.copyfile(ROOT / "tools/zip_stream.py", root / "tools/zip_stream.py")
                if change == "quote":
                    path = plugin / "skills/frontier-process/SKILL.md"
                    before = path.read_bytes()
                    self.assertIn(b'optional: "true"', before)
                    path.write_bytes(before.replace(b'optional: "true"', b"optional: true"))
                else:
                    relative = ("skills/frontier-process/__pycache__/cache.pyc" if change == "cache"
                                else "skills/frontier-agent-identity/references/overflow.txt")
                    path = plugin / relative
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(b"unexpected")
                report = checker.Report()
                with mock.patch.multiple(checker, ROOT=root, PLUGIN=plugin, SKILLS=plugin / "skills"):
                    checker.check_skills(report)
                self.assertTrue(any(reason in error for error in report.errors), report.errors)

    def test_packaged_text_sources_use_canonical_lf_before_hashing(self):
        plugin = ROOT / "plugin"
        paths = list(packager.files_under(plugin / "skills"))
        paths += [plugin / name for name in (
            "README.md", "MIT.md", "THIRD-PARTY-NOTICES.md",
            "package/manifest.json", "install/plugin-install.json", "install/prepare_install.py",
        )]
        text_suffixes = {".py", ".md", ".json", ".html", ".svg", ".txt", ".csv", ".yaml", ".yml"}
        for path in paths:
            if path.suffix.lower() in text_suffixes:
                with self.subTest(path=path.relative_to(plugin).as_posix()):
                    self.assertEqual(path.read_bytes().count(b"\r\n"), 0, "package hashes must use the committed LF source bytes")

    def errors(self, entries: list[tuple[bytes, str]]) -> list[str]:
        checker = getattr(packager, "distribution_errors", None)
        self.assertTrue(callable(checker), "distribution content guard is missing")
        return checker(entries)

    def test_enterprise_identity_and_encoded_variants_are_rejected_without_values(self):
        for text in ("@sample_microsoft", "@first_last_microsoft", "https://github.com/Sample_Microsoft/project",
                     "sample%5Fmicrosoft", "sample&#95;microsoft",
                     r'{"owner":"sample\u005fmicrosoft"}'):
            with self.subTest(text=text):
                errors = self.errors([(text.encode(), "README.md")])
                self.assertTrue(any("enterprise account" in error for error in errors))
                self.assertNotIn("sample", "\n".join(errors).lower())

    def test_personal_profile_paths_and_secret_files_are_rejected(self):
        for text in (r"C:\Users\person\source", r"C:\\Users\\person\\source", "/Users/person/source"):
            with self.subTest(text=text):
                self.assertTrue(any("profile path" in e for e in self.errors([(text.encode(), "README.md")])))
        self.assertTrue(self.errors([(b"not a real key", "skills/example/.env.local")]))
        self.assertTrue(self.errors([(b"guide", "sample_microsoft/README.md")]))

    def test_credentials_and_classified_documents_are_rejected(self):
        errors = self.errors([(("ghp_" + "x" * 36).encode(), "README.md")])
        self.assertTrue(any("GitHub token" in error for error in errors))
        for field in ("Classification", "Status"):
            for name in ("docs/private.md", "docs/private.txt"):
                with self.subTest(field=field, name=name):
                    self.assertTrue(any("classified" in e for e in self.errors([
                        (f"# Private\n| {field} | Microsoft internal |\n".encode(), name)
                    ])))

    def test_privacy_feature_labels_and_portable_examples_are_allowed(self):
        entries = [
            (b'print("Microsoft internal")', "skills/example/scripts/label.py"),
            (b"Use ${USERPROFILE} or a workspace-relative working directory.", "README.md"),
            (b"\x89PNG\r\n\x1a\n", "color.png"),
        ]
        self.assertEqual(self.errors(entries), [])

    def test_nested_archives_are_checked_and_malformed_archives_fail_explicitly(self):
        nested = zip_bytes({"README.md": b"@sample_microsoft"})
        errors = self.errors([(zip_bytes({"nested.zip": nested}), "kit.zip")])
        self.assertTrue(any("enterprise account" in error and "!" in error for error in errors))
        self.assertTrue(any("invalid ZIP" in e for e in self.errors([(b"not a zip", "kit.zip")])))

    def test_archive_and_member_comments_are_checked(self):
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as archive:
            archive.comment = b"@sample_microsoft"
            entry = zipfile.ZipInfo("README.md")
            entry.comment = b"C:\\Users\\person\\source"
            archive.writestr(entry, b"guide")
        errors = self.errors([(stream.getvalue(), "kit.zip")])
        self.assertTrue(any("enterprise account" in error for error in errors))
        self.assertTrue(any("profile path" in error for error in errors))

    def test_root_secret_files_in_nested_archives_are_rejected(self):
        errors = self.errors([(zip_bytes({".env.local": b"private configuration"}), "kit.zip")])
        self.assertTrue(any("secret/key file" in error for error in errors))

    def test_plugin_rejects_private_content_before_writing_archive_or_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugin = root / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            spec = plugin / "install" / "plugin-install.json"
            before = spec.read_bytes()
            (plugin / "README.md").write_text("Owner @sample_microsoft\n", encoding="utf-8")
            output = io.StringIO()
            with mock.patch.object(packager, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                self.assertEqual(packager.main(["--dist", str(root / "dist")]), 1)
            self.assertIn("enterprise account", output.getvalue())
            self.assertEqual(spec.read_bytes(), before)
            self.assertFalse((root / "dist").exists())

    def test_bundle_rejects_private_nested_package_before_overwriting_output(self):
        bundle = load("tools/build_release.py")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dist, demo, plugin = root / "dist", root / "demo", root / "plugin"
            files = {
                dist / "frontier-envisioning-plugin-1.6.1.zip": zip_bytes({"README.md": b"@sample_microsoft"}),
                demo / bundle.DEMO_HTML_NAME: core_demo_html(meta={
                    "generated": "2026-11-12", "plugin_version": "1.6.1",
                    "customer": "Caldova Industrial AG",
                }),
                demo / "identity" / "caldova-agent-identity" / "catalog.html": b"catalogue",
                demo / "identity" / "kit.zip": zip_bytes({"README.md": b"identity"}),
                demo / "build-report.json": b'{"profile":"core","status":"built","variant":"full"}',
                **{demo / "ontology" / name: b"ontology output\n"
                   for name in ("ontology.ttl", "ontology.md", "data-agents.md", "data-products.md")},
                plugin / "README.md": b"guide", plugin / "MIT.md": b"licence",
                plugin / "THIRD-PARTY-NOTICES.md": b"notices",
                root / "CHANGELOG.md": b"history", root / "docs" / "prd.md": b"requirements",
                root / "docs" / "solution-design.md": b"design",
            }
            for path, data in files.items():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            output = dist / "frontier-envisioning-1.6.1-complete.zip"
            output.write_bytes(b"previous output")
            with mock.patch.object(bundle, "ROOT", root), mock.patch.object(bundle, "PLUGIN", plugin), \
                    mock.patch.object(bundle, "DEMO_DIR", demo), \
                    mock.patch.object(bundle, "plugin_version", return_value="1.6.1"), \
                    mock.patch.object(bundle, "load_module", return_value=packager), \
                    contextlib.redirect_stdout(io.StringIO()) as messages:
                self.assertEqual(bundle.main(["--dist", str(dist)]), 1)
            self.assertIn("enterprise account", messages.getvalue())
            self.assertEqual(output.read_bytes(), b"previous output")
            self.assertFalse((dist / "SHA256SUMS.txt").exists())

    def test_intake_owner_redaction_preserves_all_original_file_records(self):
        receipt = json.loads((ROOT / "docs" / "intake" / "source-inventory.json").read_text(encoding="utf-8"))
        self.assertTrue(receipt.get("repositoryRedacted"))
        self.assertIn("private Git history", receipt["redactionNote"])
        self.assertEqual(len(receipt["files"]), 249)
        digest = hashlib.sha256(json.dumps(receipt["files"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        self.assertEqual(digest, "6ea788a8cf56423fcbec5a20eca1bf60f2ee077c9247fbe7dbd4138220f35845")
