# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Focused P2 safety regressions for Requirements Package export."""
from __future__ import annotations

import copy
import hashlib
import importlib
import io
import json
import os
from pathlib import Path
import shutil
import stat
from types import SimpleNamespace
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

from tests.sf2_fixture import Fixture
from tests.unit._util import ROOT


F = ROOT / "plugin/skills/frontier-software-factory"
CLI = F / "scripts/export_requirements.py"
sys.path.insert(0, str(F / "scripts"))
exporter = importlib.import_module("export_requirements")
common = importlib.import_module("factory_common")
MIB = common.MIB


class ExportSafety(unittest.TestCase):
    def setUp(self):
        self.fixture = Fixture()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def case(self, name="case", package=None):
        return self.fixture.prepare_export(self.root / name, package=package)

    def save_package_request(self, case):
        case["request_file"].write_text(
            json.dumps(case["request"], ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        package = case["baseline"] / case["request"]["package"]
        package.write_text(
            json.dumps(case["package"], ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def replace_attachment(self, case, raw):
        path = case["request"]["attachments"][0]
        case["package"]["material_inventory"][0].update(
            {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "bytes": len(raw),
            }
        )
        self.save_package_request(case)
        (case["source"] / path).write_bytes(raw)
        (case["baseline"] / path).write_bytes(raw)

    def select_attachment(self, case, path, raw):
        old = case["request"]["attachments"][0]
        role = case["package"]["material_inventory"][0]["role"]
        approvals = case["request"]["sharing_review"]["artifact_approvals"]
        approval = approvals.pop(f"{role}:{old}")
        approvals[f"{role}:{path}"] = approval
        case["request"]["sharing_review"]["artifact_approvals"] = dict(
            sorted(approvals.items())
        )
        case["request"]["attachments"][0] = path
        case["package"]["material_inventory"][0]["path"] = path
        case["package"]["material_inventory"][0].update(
            {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "bytes": len(raw),
            }
        )
        self.save_package_request(case)
        for root in (case["source"], case["baseline"]):
            old_path = root / old
            old_path.unlink()
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)

    def call_export(self, case, patch=None):
        argv = [
            "--request", str(case["request_file"]),
            "--source-root", str(case["source"]),
            "--baseline-root", str(case["baseline"]),
            "--out-dir", str(case["out"]),
            "--receipt", str(case["receipt"]),
        ]
        stdout = io.StringIO()
        context = patch if patch is not None else mock.patch.dict({})
        with redirect_stdout(stdout), context:
            result = exporter.main(argv)
        return result, stdout.getvalue()

    def map_mockup(self, case, *, element_id="service-review", acceptance_id=None):
        acceptance = case["package"]["acceptance"][0]
        qualified = {
            **copy.deepcopy(acceptance),
            "id": acceptance_id or acceptance["id"],
            "rp_id": case["package"]["rp_id"],
            "rp_revision": case["package"]["revision"],
        }
        qualified.pop("feature")
        case["package"]["readiness"] = [
            {
                "id": "integration-truth",
                "applicability": "to-confirm",
                "role": "Synthetic integration owner",
                "gap": "Endpoint behaviour remains to be confirmed.",
                "evidence": "synthetic-only",
                "mockup": {
                    "path": case["request"]["attachments"][0],
                    "element_id": element_id,
                    "acceptance": qualified,
                },
            }
        ]
        self.save_package_request(case)

    def assert_refused(self, case, code="SF2_EXPORT_INVALID"):
        result, stdout = self.call_export(case)
        self.assertEqual(result, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], code)
        self.assertFalse(case["out"].exists())
        self.assertFalse(case["receipt"].exists())

    def test_portable_paths_accept_exact_4_kib_and_reject_one_over(self):
        exact = "/".join(["a" * 255] * 15 + ["b" * 254, "c"])

        self.assertEqual(len(exact.encode("utf-8")), 4096)
        self.assertEqual(exporter._portable(exact), exact)
        with self.assertRaisesRegex(common.FactoryError, r"^SF2_EXPORT_INVALID$"):
            exporter._portable(exact + "d")

    def test_attachment_count_preserves_two_generated_output_slots(self):
        request = self.fixture.export_request()
        request["attachments"] = [
            f"attachments/{index:04}.txt" for index in range(4094)
        ]
        exporter._validate_request(request)
        request["attachments"].append("attachments/4094.txt")

        with self.assertRaisesRegex(common.FactoryError, r"^SF2_EXPORT_INVALID$"):
            exporter._validate_request(request)

    def test_json_attachments_accept_exact_1_mib_and_reject_one_over(self):
        for name, size, status in (
            ("exact", MIB, 0),
            ("over", MIB + 1, 1),
        ):
            with self.subTest(size=size):
                case = self.case(name)
                self.select_attachment(
                    case,
                    "attachments/reviewed.json",
                    b"0" + b" " * (size - 1),
                )
                result, stdout = self.call_export(case)
                self.assertEqual(result, status, stdout)
                if status:
                    self.assertEqual(json.loads(stdout)["error"], "SF2_EXPORT_INVALID")
                    self.assertFalse(case["out"].exists())
                    self.assertFalse(case["receipt"].exists())

    def test_cumulative_input_budget_counts_package_profile_original_and_reviewed(self):
        for name, adjustment, status in (
            ("exact-budget", 0, 0),
            ("over-budget", -1, 1),
        ):
            with self.subTest(name=name):
                case = self.case(name)
                package_raw = (
                    case["baseline"] / case["request"]["package"]
                ).read_bytes()
                profile_raw = (
                    case["baseline"] / case["request"]["profile"]
                ).read_bytes()
                original_raw = (
                    case["source"] / case["request"]["attachments"][0]
                ).read_bytes()
                reviewed_raw = (
                    case["baseline"] / case["request"]["attachments"][0]
                ).read_bytes()
                budget = (
                    len(package_raw)
                    + len(profile_raw)
                    + len(original_raw)
                    + len(reviewed_raw)
                )
                result, stdout = self.call_export(
                    case,
                    mock.patch.object(
                        exporter,
                        "READ_BUDGET",
                        budget + adjustment,
                        create=True,
                    ),
                )
                self.assertEqual(result, status, stdout)
                if status:
                    self.assertEqual(
                        json.loads(stdout)["error"],
                        "SF2_EXPORT_INVALID",
                    )

    def test_request_inputs_reject_case_and_ancestor_aliases(self):
        case = self.case()
        args = SimpleNamespace(
            request=case["request_file"],
            source_root=case["source"],
            baseline_root=case["baseline"],
            out_dir=case["out"],
            receipt=case["receipt"],
        )
        for alias in (
            case["request"]["package"],
            case["request"]["package"].casefold() + "/child.json",
        ):
            request = copy.deepcopy(case["request"])
            request["profile"] = alias.upper()
            with self.subTest(alias=alias), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_EXPORT_INVALID$"
            ):
                exporter._targets(args, request)

    def test_output_and_receipt_aliases_are_platform_independent(self):
        case = self.case()
        args = SimpleNamespace(
            request=case["request_file"],
            source_root=case["source"],
            baseline_root=case["baseline"],
            out_dir=self.root / "Caldova-RP",
            receipt=self.root / "caldova-rp",
        )
        with mock.patch.object(
            exporter.os.path, "normcase", side_effect=lambda value: value
        ):
            with self.assertRaisesRegex(
                common.FactoryError, r"^SF2_EXPORT_INVALID$"
            ):
                exporter._targets(args, case["request"])

    def test_hardlinked_selected_input_is_refused_without_publication(self):
        case = self.case()
        attachment = case["source"] / case["request"]["attachments"][0]
        alias = self.root / "caller-hardlink.html"
        os.link(attachment, alias)
        before = attachment.read_bytes()

        self.assert_refused(case)
        self.assertEqual(attachment.read_bytes(), before)
        self.assertEqual(alias.read_bytes(), before)

    def test_selected_html_maps_require_unique_existing_element_and_ac(self):
        case = self.case("mapped")
        self.map_mockup(case)
        result, stdout = self.call_export(case)
        self.assertEqual(result, 0, stdout)

    def test_selected_html_rejects_missing_duplicate_and_dangling_maps(self):
        for name, mutate in (
            (
                "missing-element",
                lambda case: self.map_mockup(
                    case, element_id="request-summary-missing"
                ),
            ),
            (
                "dangling-ac",
                lambda case: self.map_mockup(
                    case, acceptance_id="AC-CAL-999"
                ),
            ),
            (
                "duplicate",
                lambda case: self._duplicate_mockup(case),
            ),
        ):
            with self.subTest(name=name):
                case = self.case(name)
                mutate(case)
                self.assert_refused(case, "SF2_HTML_INVALID")

    def _duplicate_mockup(self, case):
        self.map_mockup(case)
        duplicate = copy.deepcopy(case["package"]["readiness"][0])
        duplicate["id"] = "dev-per-tech-stack"
        case["package"]["readiness"].append(duplicate)
        self.save_package_request(case)

    def test_post_link_receipt_failure_removes_owned_success_receipt(self):
        case = self.case()
        prior = self.root / "prior-good.txt"
        prior.write_bytes(b"previous good\n")
        original_publish = exporter.archive.publish_new
        original_identity = exporter.archive.file_identity

        def fail_after_link(output, raw):
            calls = 0

            def fail_verification(path):
                nonlocal calls
                calls += 1
                if calls == 1:
                    return original_identity(path)
                raise OSError("verification failed")

            with mock.patch.object(
                exporter.archive,
                "file_identity",
                side_effect=fail_verification,
            ):
                return original_publish(output, raw)

        result, stdout = self.call_export(
            case,
            mock.patch.object(
                exporter.archive,
                "publish_new",
                side_effect=fail_after_link,
            ),
        )

        self.assertEqual(result, 1, stdout)
        self.assertFalse(case["out"].exists())
        self.assertFalse(case["receipt"].exists())
        self.assertEqual(prior.read_bytes(), b"previous good\n")
        self.assertNotIn('"export_validation": "passed"', stdout)

    def test_published_file_mutation_is_rechecked_before_receipt_and_rolled_back(self):
        case = self.case("published-race")
        prior = self.root / "prior-good.txt"
        prior.write_bytes(b"previous good\n")
        original_publish = exporter.archive.publish_directory

        def mutate_after_publish(temporary, output):
            publication = original_publish(temporary, output)
            target = output / "requirements-package.md"
            target.write_bytes(target.read_bytes() + b"racing change\n")
            return publication

        result, stdout = self.call_export(
            case,
            mock.patch.object(
                exporter.archive,
                "publish_directory",
                side_effect=mutate_after_publish,
            ),
        )

        self.assertEqual(result, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(case["out"].exists())
        self.assertFalse(case["receipt"].exists())
        self.assertEqual(prior.read_bytes(), b"previous good\n")
        self.assertNotIn('"export_validation": "passed"', stdout)

    def test_replaced_output_symlink_with_identical_tree_is_refused(self):
        case = self.case("replaced-root")
        original_publish = exporter.archive.publish_directory
        patchers = []
        scans = []

        def replace_root_with_symlink_like_tree(temporary, output):
            publication = original_publish(temporary, output)
            owned = output.parent / "owned-original"
            output.rename(owned)
            shutil.copytree(owned, output)
            real_lstat = Path.lstat
            real_scandir = os.scandir

            def injected_lstat(path):
                info = real_lstat(path)
                if path == output:
                    values = list(info)
                    values[0] = stat.S_IFLNK | 0o777
                    return os.stat_result(values)
                return info

            def injected_scandir(path):
                scans.append(path)
                return real_scandir(path)

            patchers.extend((
                mock.patch.object(Path, "lstat", new=injected_lstat),
                mock.patch.object(exporter.os, "scandir", new=injected_scandir),
            ))
            for patcher in patchers:
                patcher.start()
            return publication

        try:
            result, stdout = self.call_export(
                case,
                mock.patch.object(
                    exporter.archive,
                    "publish_directory",
                    side_effect=replace_root_with_symlink_like_tree,
                ),
            )
        finally:
            for patcher in reversed(patchers):
                patcher.stop()

        self.assertEqual(result, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(case["receipt"].exists())
        self.assertTrue(case["out"].is_dir())
        self.assertTrue((case["out"] / "requirements-package.json").is_file())
        self.assertEqual(scans, [], "root identity must be checked before tree scan")

    def test_published_file_replaced_after_content_read_is_rechecked(self):
        case = self.case("post-scan-race")
        original_read = exporter._read
        reads = 0

        def replace_after_content_read(root, relative, limit):
            nonlocal reads
            raw = original_read(root, relative, limit)
            if root == case["out"]:
                reads += 1
                if reads == 3:
                    target = case["out"] / "requirements-package.md"
                    bytes_ = target.read_bytes()
                    target.unlink()
                    target.write_bytes(bytes_)
            return raw

        result, stdout = self.call_export(
            case,
            mock.patch.object(
                exporter,
                "_read",
                side_effect=replace_after_content_read,
            ),
        )

        self.assertEqual(result, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(case["receipt"].exists())
        self.assertTrue(case["out"].is_dir())
        self.assertTrue((case["out"] / "requirements-package.md").is_file())

    def _published_mutation_refused(self, mutate, preserve_replacement=False):
        case = self.case()
        original_publish = exporter.archive.publish_directory

        def mutate_after_publish(temporary, output):
            publication = original_publish(temporary, output)
            mutate(output)
            return publication

        result, stdout = self.call_export(
            case,
            mock.patch.object(
                exporter.archive,
                "publish_directory",
                side_effect=mutate_after_publish,
            ),
        )
        self.assertEqual(result, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(case["receipt"].exists())
        if not preserve_replacement:
            for name in ("requirements-package.json", "requirements-package.md"):
                self.assertFalse((case["out"] / name).exists())

    def test_extra_published_file_is_rejected_before_receipt(self):
        self._published_mutation_refused(
            lambda output: (output / "unexpected.txt").write_bytes(b"racing\n")
        )

    def test_published_symlink_is_rejected_before_receipt(self):
        patcher = None

        def replace_with_symlink(output):
            target = output / "requirements-package.md"
            real_lstat = Path.lstat

            def injected_lstat(path):
                info = real_lstat(path)
                if path == target:
                    values = list(info)
                    values[0] = stat.S_IFLNK | 0o777
                    return os.stat_result(values)
                return info

            nonlocal patcher
            patcher = mock.patch.object(Path, "lstat", new=injected_lstat)
            patcher.start()

        self.addCleanup(lambda: patcher.stop() if patcher else None)
        self._published_mutation_refused(
            replace_with_symlink,
            preserve_replacement=True,
        )

    def test_published_nonregular_file_is_rejected_before_receipt(self):
        patcher = None

        def replace_with_fifo(output):
            target = output / "requirements-package.md"
            real_lstat = Path.lstat

            def injected_lstat(path):
                info = real_lstat(path)
                if path == target:
                    values = list(info)
                    values[0] = stat.S_IFIFO | 0o644
                    return os.stat_result(values)
                return info

            nonlocal patcher
            patcher = mock.patch.object(Path, "lstat", new=injected_lstat)
            patcher.start()

        self.addCleanup(lambda: patcher.stop() if patcher else None)
        self._published_mutation_refused(
            replace_with_fifo,
            preserve_replacement=True,
        )

    def test_missing_published_file_is_rejected_before_receipt(self):
        self._published_mutation_refused(
            lambda output: (output / "requirements-package.md").unlink()
        )

    def test_published_directory_at_file_path_is_rejected_before_receipt(self):
        def replace_with_directory(output):
            target = output / "requirements-package.md"
            target.unlink()
            target.mkdir()

        self._published_mutation_refused(
            replace_with_directory,
            preserve_replacement=True,
        )

    def test_published_mode_mutation_is_rejected_before_receipt(self):
        patcher = None

        def mutate_mode(output):
            target = output / "requirements-package.md"
            real_lstat = Path.lstat

            def injected_lstat(path):
                info = real_lstat(path)
                if path == target:
                    values = list(info)
                    values[0] = stat.S_IFREG | 0o755
                    return os.stat_result(values)
                return info

            nonlocal patcher
            patcher = mock.patch.object(Path, "lstat", new=injected_lstat)
            patcher.start()

        self.addCleanup(lambda: patcher.stop() if patcher else None)
        self._published_mutation_refused(
            mutate_mode,
            preserve_replacement=True,
        )


if __name__ == "__main__":
    unittest.main()
