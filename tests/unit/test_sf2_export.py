# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Template-independent Requirements Package export tests."""
from __future__ import annotations

import hashlib
import importlib
import io
import json
from pathlib import Path
import subprocess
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


class RequirementsExport(unittest.TestCase):
    def setUp(self):
        self.fixture = Fixture()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.case = self.fixture.prepare_export(Path(self.tmp.name) / "case")
        self.before = self.original_map()

    def original_map(self):
        return {
            path.relative_to(self.case["source"]).as_posix(): path.read_bytes()
            for path in self.case["source"].rglob("*")
            if path.is_file()
        }

    def run_export(self):
        return subprocess.run(
            [
                sys.executable,
                "-B",
                str(CLI),
                "--request",
                str(self.case["request_file"]),
                "--source-root",
                str(self.case["source"]),
                "--baseline-root",
                str(self.case["baseline"]),
                "--out-dir",
                str(self.case["out"]),
                "--receipt",
                str(self.case["receipt"]),
            ],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def call_export(self, patch=None):
        argv = [
            "--request", str(self.case["request_file"]),
            "--source-root", str(self.case["source"]),
            "--baseline-root", str(self.case["baseline"]),
            "--out-dir", str(self.case["out"]),
            "--receipt", str(self.case["receipt"]),
        ]
        stdout = io.StringIO()
        with redirect_stdout(stdout), patch if patch is not None else mock.patch.dict({}):
            result = exporter.main(argv)
        return result, stdout.getvalue()

    def replace_attachment(self, path, raw):
        old = self.case["request"]["attachments"][0]
        role = self.case["package"]["material_inventory"][0]["role"]
        self.case["request"]["attachments"][0] = path
        approvals = self.case["request"]["sharing_review"]["artifact_approvals"]
        approval = approvals.pop(f"{role}:{old}")
        approvals[f"{role}:{path}"] = approval
        self.case["request"]["sharing_review"]["artifact_approvals"] = dict(
            sorted(approvals.items())
        )
        self.case["package"]["material_inventory"][0].update(
            {
                "path": path,
                "sha256": hashlib.sha256(raw).hexdigest(),
                "bytes": len(raw),
            }
        )
        for spelling, value in (
            (
                self.case["request_file"],
                (json.dumps(self.case["request"], ensure_ascii=False, indent=2) + "\n").encode(),
            ),
            (
                self.case["baseline"] / self.case["request"]["package"],
                (json.dumps(self.case["package"], ensure_ascii=False, indent=2) + "\n").encode(),
            ),
            (self.case["source"] / path, raw),
            (self.case["baseline"] / path, raw),
        ):
            spelling.parent.mkdir(parents=True, exist_ok=True)
            spelling.write_bytes(value)
        old_source = self.case["source"] / old
        old_source.unlink()
        old_reviewed = self.case["baseline"] / old
        old_reviewed.unlink()

    def test_default_exports_requirements_without_template_or_delivery(self):
        result = self.run_export()

        self.assertEqual(result.returncode, 0, (result.stdout, result.stderr))
        self.assertEqual(result.stderr, "")
        receipt = json.loads(result.stdout)
        persisted = json.loads(self.case["receipt"].read_text(encoding="utf-8"))
        self.assertEqual(receipt["export_validation"], "passed")
        self.assertEqual(receipt["receiver_validation"], "not-performed")
        self.assertEqual(receipt["delivery"], "not-recorded")
        self.assertEqual(persisted["status"], "export-only")
        self.assertEqual(persisted["export_validation"], "passed")
        self.assertEqual(persisted["receiver_validation"], "not-performed")
        self.assertEqual(persisted["delivery"], "not-recorded")
        self.assertFalse(
            any(path.name == "AGENTS.md" for path in self.case["out"].rglob("*"))
        )
        package_raw = (self.case["out"] / "requirements-package.json").read_bytes()
        markdown_raw = (self.case["out"] / "requirements-package.md").read_bytes()
        self.assertIn(b"frontier-requirements-package/1.0", package_raw)
        self.assertIn(b"## Canonical package", markdown_raw)
        self.assertEqual(self.original_map(), self.before)

        output_paths = [row["path"] for row in persisted["output_inventory"]]
        self.assertNotIn(self.case["receipt"].name, output_paths)
        self.assertEqual(len(output_paths), len(set(output_paths)))
        self.assertEqual(
            len(output_paths),
            len({path.casefold() for path in output_paths}),
        )
        for row in persisted["output_inventory"]:
            raw = (self.case["out"] / row["path"]).read_bytes()
            self.assertEqual(row["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(row["bytes"], len(raw))
        self.assertEqual(
            persisted["output_manifest_sha256"],
            hashlib.sha256(
                (
                    json.dumps(
                        persisted["output_inventory"],
                        ensure_ascii=False,
                        indent=2,
                    )
                    + "\n"
                ).encode("utf-8")
            ).hexdigest(),
        )

    def test_existing_output_is_never_overwritten(self):
        self.case["out"].mkdir()
        marker = self.case["out"] / "caller.txt"
        marker.write_bytes(b"caller-owned\n")
        self.case["receipt"].write_bytes(b"caller receipt\n")

        result = self.run_export()

        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(marker.read_bytes(), b"caller-owned\n")
        self.assertEqual(self.case["receipt"].read_bytes(), b"caller receipt\n")

    def test_approved_private_attachment_is_not_exported(self):
        self.replace_attachment(
            "attachments/private.json",
            b'{"internal": true, "value": "private-fixture-token"}\n',
        )

        result = self.run_export()

        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(json.loads(result.stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(self.case["out"].exists())
        self.assertFalse(self.case["receipt"].exists())
        self.assertEqual(self.original_map(), {
            "attachments/private.json":
                b'{"internal": true, "value": "private-fixture-token"}\n'
        })
        self.assertNotIn("private-fixture-token", result.stdout)

    def test_recursive_private_fields_ancestry_and_tokens_are_rejected(self):
        cases = (
            {"value": {"nested": {"internal_notes": "private-fixture-token"}}},
            {"value": {"nested": {"visibility": "restricted", "text": "private-fixture-token"}}},
            {"value": {"nested": {"internal": True, "text": "private-fixture-token"}}},
            {"meta": {"internal_terms": ["private-fixture-token"]},
             "value": "private-fixture-token"},
            {"value": {"content_origins": [
                {"classification": "private", "text": "private-fixture-token"}
            ]}},
        )
        for index, document in enumerate(cases):
            with self.subTest(index=index):
                self.replace_attachment(
                    f"attachments/private-{index}.json",
                    (json.dumps(document) + "\n").encode(),
                )
                result = self.run_export()
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertEqual(
                    json.loads(result.stdout)["error"],
                    "SF2_EXPORT_INVALID",
                )
                self.assertFalse(self.case["out"].exists())
                self.assertFalse(self.case["receipt"].exists())
                self.assertNotIn("private-fixture-token", result.stdout)

    def test_nested_financial_payloads_are_explicitly_unsupported(self):
        cases = (
            {"value": {"schema": "frontier-finops/1.0"}},
            {"other": {"agent_finops": {"currency": "CHF"}}},
            {"value": {"payload": {"schema": "frontier-finops-baseline/1.0"}}},
        )
        for index, document in enumerate(cases):
            with self.subTest(index=index):
                self.replace_attachment(
                    f"attachments/financial-{index}.json",
                    (json.dumps(document) + "\n").encode(),
                )
                result = self.run_export()
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertEqual(
                    json.loads(result.stdout)["error"],
                    "SF2_FINANCIAL_UNSUPPORTED",
                )
                self.assertFalse(self.case["out"].exists())
                self.assertFalse(self.case["receipt"].exists())

    def test_template_argument_is_a_usage_error(self):
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                str(CLI),
                "--template",
                "forbidden.zip",
            ],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertEqual(json.loads(result.stdout)["error"], "SF2_EXPORT_USAGE")

    def test_selected_attachment_hash_must_match_reviewed_bytes(self):
        attachment = self.case["baseline"] / self.case["request"]["attachments"][0]
        attachment.write_bytes(b"# changed after review\n")

        result = self.run_export()

        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(json.loads(result.stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(self.case["out"].exists())
        self.assertFalse(self.case["receipt"].exists())

    def test_request_roots_must_select_the_invoked_roots(self):
        self.case["request"]["source_root"] = "other-originals"
        self.case["request_file"].write_text(
            json.dumps(self.case["request"], ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

        result = self.run_export()

        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(json.loads(result.stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(self.case["out"].exists())
        self.assertFalse(self.case["receipt"].exists())

    def test_exact_generated_output_collision_is_rejected(self):
        self.replace_attachment("requirements-package.json", b"{}\n")

        result = self.run_export()

        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(json.loads(result.stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(self.case["out"].exists())
        self.assertFalse(self.case["receipt"].exists())

    def test_case_only_generated_output_collision_is_rejected(self):
        self.replace_attachment("Requirements-Package.MD", b"# attachment\n")

        result = self.run_export()

        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(json.loads(result.stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(self.case["out"].exists())
        self.assertFalse(self.case["receipt"].exists())

    def test_generated_output_parent_child_collision_is_rejected(self):
        self.replace_attachment(
            "requirements-package.json/child.txt",
            b"attachment\n",
        )

        result = self.run_export()

        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(json.loads(result.stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(self.case["out"].exists())
        self.assertFalse(self.case["receipt"].exists())

    def test_receipt_race_failure_rolls_back_only_owned_output(self):
        def fail_receipt(_output, _raw):
            self.case["receipt"].write_bytes(b"racing caller receipt\n")
            raise exporter.FactoryError("FACTORY_OUTPUT")

        result, stdout = self.call_export(
            mock.patch.object(exporter.archive, "publish_new", side_effect=fail_receipt)
        )

        self.assertEqual(result, 1, stdout)
        self.assertFalse(self.case["out"].exists())
        self.assertEqual(
            self.case["receipt"].read_bytes(),
            b"racing caller receipt\n",
        )

    def test_receipt_failure_does_not_delete_replaced_output(self):
        def replace_output_and_fail(_output, _raw):
            displaced = self.case["out"].parent / "owned-output"
            self.case["out"].rename(displaced)
            self.case["out"].mkdir()
            (self.case["out"] / "caller-owned.txt").write_bytes(b"caller\n")
            raise exporter.FactoryError("FACTORY_OUTPUT")

        result, stdout = self.call_export(
            mock.patch.object(exporter.archive, "publish_new", side_effect=replace_output_and_fail)
        )

        self.assertEqual(result, 1, stdout)
        self.assertTrue(self.case["out"].is_dir())
        self.assertEqual(
            (self.case["out"] / "caller-owned.txt").read_bytes(),
            b"caller\n",
        )

    def test_receipt_temp_cleanup_failure_keeps_committed_pair(self):
        result, stdout = self.call_export(
            mock.patch.object(Path, "unlink", side_effect=OSError("cleanup failed"))
        )

        self.assertEqual(result, 0, stdout)
        self.assertTrue(self.case["out"].is_dir())
        self.assertTrue(self.case["receipt"].is_file())
        self.assertEqual(
            json.loads(self.case["receipt"].read_text(encoding="utf-8"))[
                "export_validation"
            ],
            "passed",
        )


if __name__ == "__main__":
    unittest.main()
