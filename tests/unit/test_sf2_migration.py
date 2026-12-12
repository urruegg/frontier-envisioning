# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Focused P3 regressions for explicit legacy Requirements Package migration."""
from __future__ import annotations

import copy
import hashlib
import importlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

from tests.factory_fixture import prepare
from tests.unit._util import ROOT


F = ROOT / "plugin/skills/frontier-software-factory"
SCRIPTS = F / "scripts"
sys.path.insert(0, str(SCRIPTS))
migration = importlib.import_module("migrate_requirements")
common = importlib.import_module("factory_common")
contract = importlib.import_module("factory_contract")
projection = importlib.import_module("factory_projection")
model = importlib.import_module("requirements_model")
requirements_projection = importlib.import_module("requirements_projection")


class Migration(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.case = prepare(self.root / "legacy", accepted=True)
        self.schema = common.decode(
            (F / "references/intake.schema.json").read_bytes(), common.MIB
        )
        materialized, _baseline, _originals = contract.materialize(
            self.case["request"]["intake"],
            self.case["baseline"],
            self.case["source"],
            common.read,
        )
        materialized["review"]["rationale"] = (
            "Synthetic accepted intake with an explicit OPERATE note; "
            "that note is not a new business sign-off."
        )
        self.legacy = materialized
        self.legacy_path = self.root / "legacy.json"
        self.legacy_path.write_bytes(common.encoded(materialized))
        self.mapping = self.migration_mapping(materialized)
        self.mapping_path = self.root / "mapping.json"
        self.mapping_path.write_bytes(common.encoded(self.mapping))
        self.out = self.root / "Caldova-RP-migrated"
        self.receipt = self.root / "Caldova-RP-migrated.receipt.json"

    @staticmethod
    def migration_mapping(legacy):
        source = "legacy-intake:" + legacy["intake_id"]
        requirements = {}
        for requirement_index, requirement in enumerate(
            legacy["requirements"], start=1
        ):
            criteria = requirement["acceptance_criteria"]
            requirements[requirement["id"]] = {
                "feature": {
                    "id": requirement["id"],
                    "source": source,
                    "source_version": legacy["schema_version"],
                },
                "acceptance": [
                    {
                        "legacy_index": index,
                        "id": f"AC-{index + 1:03d}",
                        "source": source,
                        "source_version": legacy["schema_version"],
                    }
                    for index in range(len(criteria))
                ],
                "work_package": {
                    "id": f"WP-{requirement_index:03d}",
                    "source": source,
                    "source_version": legacy["schema_version"],
                },
            }
        return {
            "schema": "frontier-requirements-migration/1.0",
            "legacy": {
                "schema_version": legacy["schema_version"],
                "intake_id": legacy["intake_id"],
            },
            "rp_id": "RP-2026-001",
            "revision": 1,
            "domain": {
                "id": "domain-service-operations",
                "source": "caldova-domain-register",
                "source_version": "migrated-1",
            },
            "handover_scope": "migrated-service-review-draft",
            "solutions": {
                solution["solution_id"]: {
                    "subsystem": {
                        "id": "subsystem-service-portal",
                        "source": "caldova-solution-design",
                        "source_version": "migrated-1",
                    }
                }
                for solution in legacy["selected_solutions"]
            },
            "requirements": requirements,
        }

    def call(self):
        stdout = io.StringIO()
        argv = [
            "--legacy",
            str(self.legacy_path),
            "--mapping",
            str(self.mapping_path),
            "--source-root",
            str(self.case["source"]),
            "--out-dir",
            str(self.out),
            "--receipt",
            str(self.receipt),
        ]
        with redirect_stdout(stdout):
            status = migration.main(argv)
        return status, stdout.getvalue()

    def save_mapping(self):
        self.mapping_path.write_bytes(common.encoded(self.mapping))

    def assert_refused(self, code="SF2_EXPORT_INVALID"):
        status, stdout = self.call()
        self.assertEqual(status, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], code)
        self.assertFalse(self.out.exists())
        self.assertFalse(self.receipt.exists())

    def test_accepted_legacy_becomes_strict_new_draft_not_inherited_authority(self):
        legacy_before = self.legacy_path.read_bytes()
        originals = {
            row["source"]["path"]: (
                self.case["source"] / row["source"]["path"]
            ).read_bytes()
            for row in self.legacy["artifacts"]
            if row["status"] == "provided"
        }

        status, stdout = self.call()

        self.assertEqual(status, 0, stdout)
        package = common.decode(
            (self.out / "requirements-package.json").read_bytes(), common.MIB
        )
        profile = projection.validate_requirements_profile(
            common.decode(
                (
                    ROOT
                    / "plugin/skills/frontier-agent-identity/kit/config/naming-profile.json"
                ).read_bytes(),
                common.MIB,
            )
        )
        checked = model.validate_package(package, profile=profile)
        self.assertEqual(checked, package)
        self.assertNotIn("business_signoff", package)
        self.assertNotIn("capability_baseline", package)
        self.assertTrue(model.readiness_gaps(package))
        self.assertTrue(
            all(
                item["applicability"] == "to-confirm"
                for item in package["readiness"]
            )
        )
        self.assertEqual(package["acceptance"][0]["id"], "AC-001")
        self.assertEqual(package["material_inventory"], [])
        markdown = (self.out / "requirements-package.md").read_bytes()
        requirements_projection.verify_projection(
            package, markdown, profile=profile
        )
        self.assertIn(b"- Status: draft", markdown)
        self.assertEqual(self.legacy_path.read_bytes(), legacy_before)
        for path, raw in originals.items():
            self.assertEqual((self.case["source"] / path).read_bytes(), raw)
        receipt = json.loads(self.receipt.read_bytes())
        self.assertEqual(receipt["status"], "migration-draft")
        self.assertEqual(receipt["authority_inherited"], False)
        self.assertEqual(receipt["legacy"]["intake_id"], self.legacy["intake_id"])
        self.assertEqual(receipt["legacy"]["review_status"], "accepted")
        self.assertEqual(
            receipt["legacy"]["sha256"],
            hashlib.sha256(legacy_before).hexdigest(),
        )

    def test_missing_and_ambiguous_maps_refuse_without_worksheet_publication(self):
        original_mapping = copy.deepcopy(self.mapping)
        mutations = (
            ("missing-solution", lambda value: value["solutions"].clear()),
            ("missing-requirement", lambda value: value["requirements"].clear()),
            (
                "ambiguous-acceptance",
                lambda value: value["requirements"]["fr-001"]["acceptance"].append(
                    copy.deepcopy(
                        value["requirements"]["fr-001"]["acceptance"][0]
                    )
                ),
            ),
            (
                "missing-feature-source",
                lambda value: value["requirements"]["fr-001"]["feature"].pop(
                    "source_version"
                ),
            ),
        )
        for name, mutate in mutations:
            with self.subTest(name=name):
                fresh = copy.deepcopy(original_mapping)
                mutate(fresh)
                self.mapping = fresh
                self.save_mapping()
                self.out = self.root / ("out-" + name)
                self.receipt = self.root / ("receipt-" + name + ".json")
                self.assert_refused()

    def test_unsupported_shape_and_unverified_original_refuse(self):
        original_mapping = copy.deepcopy(self.mapping)
        legacy = copy.deepcopy(self.legacy)
        legacy["schema_version"] = "9.9"
        self.legacy_path.write_bytes(common.encoded(legacy))
        self.assert_refused("FACTORY_INTAKE_SCHEMA")

        self.legacy_path.write_bytes(common.encoded(self.legacy))
        self.mapping = original_mapping
        self.save_mapping()
        source = self.case["source"] / "prd.md"
        source.write_bytes(source.read_bytes() + b"\nchanged\n")
        self.out = self.root / "bad-original"
        self.receipt = self.root / "bad-original.receipt.json"
        self.assert_refused()

    def test_receipt_preserves_original_paths_hashes_history_and_ancestry_only(self):
        original = copy.deepcopy(self.legacy)
        original["supersedes"] = "previous-intake"
        self.legacy = original
        self.legacy_path.write_bytes(common.encoded(original))
        self.mapping["legacy"]["intake_id"] = original["intake_id"]
        self.save_mapping()

        status, stdout = self.call()

        self.assertEqual(status, 0, stdout)
        receipt = json.loads(self.receipt.read_bytes())
        self.assertEqual(receipt["legacy"]["supersedes"], "previous-intake")
        self.assertTrue(receipt["legacy"]["originals"])
        row = receipt["legacy"]["originals"][0]
        self.assertIn("id", row)
        self.assertIn("path", row)
        self.assertIn("sha256", row)
        self.assertEqual(row["sha256_verified"], True)
        self.assertIn("baseline_path", row)
        self.assertIn("baseline_sha256", row)
        self.assertEqual(row["baseline_sha256_verified"], False)
        self.assertIn("classification", row)
        self.assertEqual(
            {
                path.name
                for path in self.out.rglob("*")
                if path.is_file()
            },
            {"requirements-package.json", "requirements-package.md"},
        )

    def test_publication_is_exclusive_and_outputs_are_deterministic(self):
        first_out = self.out
        first_receipt = self.receipt
        status, stdout = self.call()
        self.assertEqual(status, 0, stdout)
        first_package = (first_out / "requirements-package.json").read_bytes()
        first_markdown = (first_out / "requirements-package.md").read_bytes()
        first_receipt_bytes = first_receipt.read_bytes()

        self.out = self.root / "Caldova-RP-migrated-2"
        self.receipt = self.root / "Caldova-RP-migrated-2.receipt.json"
        status, stdout = self.call()
        self.assertEqual(status, 0, stdout)
        self.assertEqual(
            (self.out / "requirements-package.json").read_bytes(),
            first_package,
        )
        self.assertEqual(
            (self.out / "requirements-package.md").read_bytes(),
            first_markdown,
        )
        self.assertEqual(self.receipt.read_bytes(), first_receipt_bytes)

        self.out = first_out
        self.receipt = first_receipt
        before = first_receipt.read_bytes()
        status, stdout = self.call()
        self.assertEqual(status, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertEqual(
            (first_out / "requirements-package.json").read_bytes(),
            first_package,
        )
        self.assertEqual(first_receipt.read_bytes(), before)

    def test_cumulative_read_budget_counts_legacy_mapping_and_originals(self):
        original_bytes = sum(
            (self.case["source"] / row["source"]["path"]).stat().st_size
            for row in self.legacy["artifacts"]
            if row["status"] == "provided"
        )
        budget = (
            self.legacy_path.stat().st_size
            + self.mapping_path.stat().st_size
            + original_bytes
        )
        for name, adjustment, expected in (
            ("exact", 0, 0),
            ("one-over", -1, 1),
        ):
            with self.subTest(name=name):
                self.out = self.root / ("budget-" + name)
                self.receipt = self.root / ("budget-" + name + ".receipt.json")
                with mock.patch.object(
                    migration, "READ_BUDGET", budget + adjustment
                ):
                    status, stdout = self.call()
                self.assertEqual(status, expected, stdout)
                if expected:
                    self.assertEqual(
                        json.loads(stdout)["error"], "SF2_EXPORT_INVALID"
                    )
                    self.assertFalse(self.out.exists())
                    self.assertFalse(self.receipt.exists())

    def test_hardlinked_original_is_refused_without_publication(self):
        original = self.case["source"] / "prd.md"
        alias = self.root / "prd-hardlink.md"
        os.link(original, alias)
        before = original.read_bytes()

        self.assert_refused()

        self.assertEqual(original.read_bytes(), before)
        self.assertEqual(alias.read_bytes(), before)

    def test_legacy_semantics_reject_missing_roles_requirements_and_approval(self):
        mutations = (
            (
                "missing-role",
                lambda value: value["artifacts"].pop(),
                "FACTORY_APPLICABILITY",
            ),
            (
                "uncovered-solution",
                lambda value: value["requirements"].clear(),
                "FACTORY_ACCEPTANCE",
            ),
            (
                "new-solution-without-requirement",
                lambda value: (
                    value["selected_solutions"].append(
                        {
                            **copy.deepcopy(value["selected_solutions"][0]),
                            "solution_id": "caldova-reporting",
                            "agent_ids": ["reporting-agent"],
                        }
                    ),
                    [
                        row["solution_ids"].append("caldova-reporting")
                        for row in value["artifacts"]
                    ],
                ),
                "FACTORY_ACCEPTANCE",
            ),
            (
                "missing-transformation-approval",
                lambda value: value["artifacts"]
                [next(
                    index
                    for index, row in enumerate(value["artifacts"])
                    if row["role"] == "blueprint"
                )]["transformation"]
                .update(approval=None),
                "FACTORY_TRANSFORMATION",
            ),
        )
        for name, mutate, expected in mutations:
            with self.subTest(name=name):
                value = copy.deepcopy(self.legacy)
                mutate(value)
                self.legacy_path.write_bytes(common.encoded(value))
                self.out = self.root / ("semantics-" + name)
                self.receipt = self.root / (
                    "semantics-" + name + ".receipt.json"
                )
                self.assert_refused(expected)

    def test_published_tree_is_reverified_before_receipt(self):
        publish_directory = migration.archive.publish_directory

        def mutate_after_publish(temporary, output):
            result = publish_directory(temporary, output)
            (output / "unexpected.txt").write_text(
                "not in the migration inventory", encoding="utf-8"
            )
            return result

        with mock.patch.object(
            migration.archive,
            "publish_directory",
            side_effect=mutate_after_publish,
        ):
            status, stdout = self.call()
        self.assertEqual(status, 1, stdout)
        self.assertEqual(json.loads(stdout)["error"], "SF2_EXPORT_INVALID")
        self.assertFalse(self.receipt.exists())
        self.assertFalse((self.out / "requirements-package.json").exists())
        self.assertFalse((self.out / "requirements-package.md").exists())
        self.assertTrue((self.out / "unexpected.txt").exists())


if __name__ == "__main__":
    unittest.main()
