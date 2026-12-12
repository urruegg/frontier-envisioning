# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Focused tests for the SF2 evidence-bound Capability Baseline."""
from __future__ import annotations

import copy
import importlib
import json
import sys
import unittest

from tests.sf2_fixture import Fixture
from tests.unit._util import ROOT

F = ROOT / "plugin/skills/frontier-software-factory"
sys.path.insert(0, str(F / "scripts"))
common = importlib.import_module("factory_common")
baseline = importlib.import_module("capability_baseline")


class CapabilityBaselineTests(unittest.TestCase):
    def setUp(self):
        self.fixture = Fixture()

    def package(self, revision=2):
        package = self.fixture.package()
        package["revision"] = revision
        for feature in package["acceptance"]:
            feature["feature"]["rp_id"] = package["rp_id"]
            feature["feature"]["rp_revision"] = revision
        for work_package in package["work_packages"]:
            work_package["subsystem"]["rp_id"] = package["rp_id"]
            work_package["subsystem"]["rp_revision"] = revision
            for edge in work_package["coverage"]:
                edge["acceptance"]["rp_id"] = package["rp_id"]
                edge["acceptance"]["rp_revision"] = revision
        return package

    def report(self, package=None, *, status="completed", phase="implementation",
               environment="DEV", wp_id=None):
        package = self.package() if package is None else package
        evidence = [
            {
                "id": "build-check",
                "type": "check-result",
                "value": True,
                "source": "synthetic-ci/check",
                "observed_at": "2026-12-11T10:00:00Z",
            },
            {
                "id": "build-decision",
                "type": "human-decision",
                "value": "accepted",
                "source": "synthetic-review/12",
                "observed_at": "2026-12-11T10:05:00Z",
            },
        ]
        subsystem = package["subsystems"][0]
        work_package = next(
            (
                item
                for item in package["work_packages"]
                if item["id"].lower() == wp_id
            ),
            None,
        )
        record = {
            "id": "service-build",
            "rp_id": package["rp_id"].lower(),
            "rp_revision": package["revision"],
            "subsystem_id": package["subsystems"][0]["id"],
            "subsystem_source": subsystem["source"],
            "subsystem_source_version": subsystem["source_version"],
            "wp_id": wp_id,
            "wp_source": None if work_package is None else work_package["source"],
            "wp_source_version": (
                None if work_package is None else work_package["source_version"]
            ),
            "environment": environment,
            "phase": phase,
            "status": status,
            "evidence": evidence,
            "source": "synthetic-engineering/board",
            "source_version": "synthetic-2",
            "as_of": "2026-12-11T11:00:00Z",
        }
        return {
            "schema": "frontier-capability-baseline/1.0",
            "baseline_id": "caldova-service",
            "supersedes": None,
            "records": [record],
        }

    def test_absent_is_not_malformed_and_old_revision_is_not_current(self):
        package = self.package(revision=2)
        view = baseline.project_board(package)
        self.assertEqual(view["engineering"]["status"], "not-yet-reported")

        with self.assertRaisesRegex(common.FactoryError, r"^SF2_BASELINE_SHAPE$"):
            baseline.project_board(
                package,
                {"schema": "frontier-capability-baseline/1.0"},
            )

        historical = self.report(self.package(revision=1))
        view = baseline.project_board(
            package, historical, package_set=[self.package(revision=1)]
        )
        self.assertEqual(view["engineering"]["status"], "not-yet-reported")
        self.assertTrue(view["historical_reports"])

    def test_project_board_validates_package_index_even_without_baseline(self):
        for package, package_set in (
            (None, ()),
            (7, ()),
            ({}, ()),
            (self.package(), [None]),
            (self.package(), [self.package()]),
        ):
            with self.subTest(package=type(package).__name__, package_set=package_set):
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_(?:PACKAGE|BASELINE)_INVALID$"
                ):
                    baseline.project_board(package, package_set=package_set)

    def test_package_revision_alias_cannot_override_package_identity(self):
        package = self.package()
        report = self.report(package)
        for rp_revision in (package["revision"], package["revision"] + 1):
            package_with_override = copy.deepcopy(package)
            package_with_override["rp_revision"] = rp_revision
            with self.subTest(rp_revision=rp_revision):
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_PACKAGE_INVALID$"
                ):
                    baseline.validate_baseline(
                        report, package=package_with_override
                    )
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_PACKAGE_INVALID$"
                ):
                    baseline.project_board(package_with_override)

        historical = self.package(revision=1)
        historical["rp_revision"] = 2
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            baseline.project_board(
                package, package_set=[historical]
            )

    def test_exact_current_record_is_detached_ordered_and_bound_to_package(self):
        package = self.package()
        report = self.report(
            package, wp_id=package["work_packages"][0]["id"].lower()
        )
        before = copy.deepcopy(report)

        checked = baseline.validate_baseline(report, package=package)
        view = baseline.project_board(package, report)

        self.assertEqual(report, before)
        self.assertIsNot(checked, report)
        self.assertEqual(
            list(checked),
            ["schema", "baseline_id", "supersedes", "records"],
        )
        self.assertEqual(
            list(checked["records"][0]),
            [
                "id",
                "rp_id",
                "rp_revision",
                "subsystem_id",
                "subsystem_source",
                "subsystem_source_version",
                "wp_id",
                "wp_source",
                "wp_source_version",
                "environment",
                "phase",
                "status",
                "evidence",
                "source",
                "source_version",
                "as_of",
            ],
        )
        self.assertEqual(view["engineering"]["status"], "completed")
        self.assertEqual(view["engineering"]["freshness"], "not assessed")
        self.assertEqual(view["engineering"]["as_of"], report["records"][0]["as_of"])

    def test_reordered_extra_null_and_empty_shapes_are_hard_errors(self):
        package = self.package()
        mutations = []
        reordered = self.report(package)
        reordered["records"][0] = {
            "rp_id": reordered["records"][0]["rp_id"],
            **{
                key: value
                for key, value in reordered["records"][0].items()
                if key != "rp_id"
            },
        }
        mutations.extend(
            (
                ("reordered", reordered),
                ("extra", {**self.report(package), "latest": True}),
                ("empty", {}),
                ("null", None),
            )
        )
        for label, value in mutations:
            with self.subTest(label=label), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_BASELINE_SHAPE$"
            ):
                baseline.validate_baseline(value, package=package)

    def test_canonical_baseline_json_is_bounded_to_one_mib(self):
        package = self.package()
        report = self.report(package)
        report["records"][0]["source"] = "x" * (2 * 1024 * 1024)

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_BASELINE_INVALID$"
        ):
            baseline.validate_baseline(report, package=package)
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_BASELINE_INVALID$"
        ):
            baseline.markdown(report)

    def test_unknown_enums_and_unsupported_versions_are_hard_errors(self):
        package = self.package()
        for field, value, code in (
            ("phase", "delivery", "SF2_BASELINE_INVALID"),
            ("status", "released", "SF2_BASELINE_INVALID"),
            ("schema", "frontier-capability-baseline/2.0", "SF2_BASELINE_SHAPE"),
        ):
            report = self.report(package)
            target = report if field == "schema" else report["records"][0]
            target[field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                common.FactoryError, rf"^{code}$"
            ):
                baseline.validate_baseline(report, package=package)

    def test_environment_is_exact_canonical_profile_vocabulary(self):
        schema = json.loads(
            (F / "references/capability-baseline.schema.json").read_text(
                encoding="utf-8"
            )
        )
        package = self.package()
        for environment in ("Production", "PROD ", "production", "QA", " dev"):
            report = self.report(package, environment=environment)
            with self.subTest(environment=environment):
                self.assertFalse(common.conforms(schema, report))
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_BASELINE_INVALID$"
                ):
                    baseline.validate_baseline(report, package=package)

        for environment in ("DEV", "SIT", "TEST", "PROD"):
            report = self.report(
                package, environment=environment, status="in-progress"
            )
            with self.subTest(valid=environment):
                self.assertTrue(common.conforms(schema, report))
                baseline.validate_baseline(report, package=package)

    def test_prod_alone_requires_environment_observation_and_human_decision(self):
        package = self.package()
        report = self.report(
            package, environment="PROD", phase="operate-learn", status="completed"
        )
        report["records"][0]["evidence"][0]["type"] = "environment-observation"

        baseline.validate_baseline(report, package=package)

        report["records"][0]["evidence"] = [
            item
            for item in report["records"][0]["evidence"]
            if item["type"] != "human-decision"
        ]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_BASELINE_INVALID$"
        ):
            baseline.validate_baseline(report, package=package)

    def test_conflicting_same_scope_key_is_not_selected_optimistically(self):
        package = self.package()
        report = self.report(package)
        duplicate = copy.deepcopy(report["records"][0])
        duplicate["id"] = "different-report"
        duplicate["source_version"] = "synthetic-3"
        report["records"].append(duplicate)

        with self.assertRaisesRegex(common.FactoryError, r"^SF2_BASELINE_CONFLICT$"):
            baseline.validate_baseline(report, package=package)

    def test_dangling_package_subsystem_and_work_package_bindings_fail(self):
        package = self.package()
        for field, value in (
            ("rp_id", "rp-unknown"),
            ("rp_revision", 3),
            ("subsystem_id", "subsystem-unknown"),
            ("wp_id", "wp-unknown"),
        ):
            report = self.report(
                package,
                wp_id=(
                    package["work_packages"][0]["id"].lower()
                    if field == "wp_id"
                    else None
                ),
            )
            report["records"][0][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_BASELINE_INVALID$"
            ):
                baseline.validate_baseline(
                    report, package=package, package_set=[self.package(revision=1)]
                )

    def test_scope_references_bind_exact_source_and_version(self):
        package = self.package()
        work_package = package["work_packages"][0]
        report = self.report(package, wp_id=work_package["id"].lower())

        for field, value in (
                ("subsystem_source", "other-design"),
                ("subsystem_source_version", "other-version"),
                ("wp_source", "other-planning"),
                ("wp_source_version", "other-version"),
        ):
                changed = copy.deepcopy(report)
                changed["records"][0][field] = value
                with self.subTest(field=field), self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_BASELINE_INVALID$"
                ):
                    baseline.validate_baseline(changed, package=package)

        altered = copy.deepcopy(package)
        altered["subsystems"].append(copy.deepcopy(altered["subsystems"][0]))
        with self.assertRaisesRegex(common.FactoryError, r"^SF2_BASELINE_INVALID$"):
                baseline.validate_baseline(report, package=altered)

        detached = self.report(package)
        detached["records"][0]["wp_source"] = "caldova-planning"
        schema = json.loads(
                (F / "references/capability-baseline.schema.json").read_text(
                    encoding="utf-8"
                )
        )
        self.assertFalse(common.conforms(schema, detached))
        with self.assertRaisesRegex(common.FactoryError, r"^SF2_BASELINE_SHAPE$"):
                baseline.validate_baseline(detached, package=package)

    def test_casefold_qualified_wbs_ids_are_rejected_as_ambiguous(self):
        package = self.package()
        work_package = package["work_packages"][0]
        report = self.report(package, wp_id=work_package["id"].lower())
        duplicate = copy.deepcopy(work_package)
        duplicate["id"] = duplicate["id"].lower()
        package["work_packages"].append(duplicate)

        with self.assertRaisesRegex(
                common.FactoryError, r"^SF2_BASELINE_INVALID$"
        ):
                baseline.validate_baseline(report, package=package)

        package = self.package()
        subsystem = package["subsystems"][0]
        report = self.report(package)
        duplicate = copy.deepcopy(subsystem)
        duplicate["id"] = duplicate["id"].upper()
        package["subsystems"].append(duplicate)

        with self.assertRaisesRegex(
                common.FactoryError, r"^SF2_BASELINE_INVALID$"
        ):
                baseline.validate_baseline(report, package=package)

    def test_optional_work_package_binds_to_actual_authored_package_id(self):
        package = self.package()
        report = self.report(
            package, wp_id=package["work_packages"][0]["id"].lower()
        )

        checked = baseline.validate_baseline(report, package=package)

        self.assertEqual(checked["records"][0]["wp_id"], "wp-cal-1")

    def test_completed_report_requires_evidence_and_valid_scalar_values(self):
        package = self.package()
        report = self.report(package)
        report["records"][0]["evidence"] = []
        with self.assertRaisesRegex(common.FactoryError, r"^SF2_BASELINE_INVALID$"):
            baseline.validate_baseline(report, package=package)

        for value in ([], {}, float("nan"), float("inf")):
            report = self.report(package)
            report["records"][0]["evidence"][0]["value"] = value
            with self.subTest(value=repr(value)), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_BASELINE_SHAPE$"
            ):
                baseline.validate_baseline(report, package=package)

    def test_release_and_production_require_specific_evidence(self):
        package = self.package()
        for phase, environment, evidence_type in (
            ("release", "TEST", "release-record"),
            ("operate-learn", "PROD", "environment-observation"),
        ):
            report = self.report(
                package, phase=phase, environment=environment
            )
            report["records"][0]["evidence"][0]["type"] = evidence_type
            baseline.validate_baseline(report, package=package)

            report["records"][0]["evidence"] = [
                item
                for item in report["records"][0]["evidence"]
                if item["type"] != "human-decision"
            ]
            with self.subTest(phase=phase), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_BASELINE_INVALID$"
            ):
                baseline.validate_baseline(report, package=package)

    def test_dates_are_reported_as_of_without_freshness_inference(self):
        package = self.package()
        report = self.report(package, status="in-progress")
        report["records"][0]["as_of"] = "2020-01-01T00:00:00Z"
        for evidence in report["records"][0]["evidence"]:
            evidence["observed_at"] = "2019-12-31T23:00:00Z"

        view = baseline.project_board(package, report)

        self.assertEqual(view["engineering"]["freshness"], "not assessed")
        self.assertEqual(view["engineering"]["as_of"], "2020-01-01T00:00:00Z")
        self.assertEqual(view["engineering"]["status"], "in-progress")

    def test_evidence_observed_at_cannot_be_after_record_as_of(self):
        package = self.package()
        report = self.report(package, status="in-progress")
        report["records"][0]["as_of"] = "2026-12-11T11:00:00Z"
        report["records"][0]["evidence"][0]["observed_at"] = (
            "2026-12-11T12:00:00+00:00"
        )

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_BASELINE_INVALID$"
        ):
            baseline.validate_baseline(report, package=package)

    def test_arbitrary_precision_dates_use_exact_rfc3339_ordering(self):
        package = self.package()
        report = self.report(package, status="in-progress")
        report["records"][0]["as_of"] = "2026-12-11T11:00:00.0000001Z"
        for evidence in report["records"][0]["evidence"]:
            evidence["observed_at"] = "2026-12-11T11:00:00.0000002Z"

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_BASELINE_INVALID$"
        ):
            baseline.validate_baseline(report, package=package)

        for evidence in report["records"][0]["evidence"]:
            evidence["observed_at"] = "2026-12-11T12:00:00.0000001+01:00"
        baseline.validate_baseline(report, package=package)

    def test_reference_schema_contract_and_caldova_example_are_installed(self):
        references = F / "references"
        example_path = F / "examples/caldova-capability-baseline.json"
        schema = json.loads(
            (references / "capability-baseline.schema.json").read_text(
                encoding="utf-8"
            )
        )
        report = json.loads(example_path.read_text(encoding="utf-8"))

        self.assertTrue(common.conforms(schema, report))
        checked = baseline.validate_baseline(report, package=self.package(revision=1))
        self.assertEqual(checked, report)
        self.assertTrue(
            (references / "capability-baseline-contract.md")
            .read_text(encoding="utf-8")
            .endswith("\n")
        )
        self.assertEqual(
            example_path.read_text(encoding="utf-8"),
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        )

    def test_schema_and_runtime_share_revision_and_text_boundaries(self):
        schema = json.loads(
            (F / "references/capability-baseline.schema.json").read_text(
                encoding="utf-8"
            )
        )
        package = self.package()
        report = self.report(package)
        record = report["records"][0]

        record["rp_revision"] = 0
        self.assertFalse(common.conforms(schema, report))
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_BASELINE_SHAPE$"
        ):
            baseline.validate_baseline(report, package=package)

        record["rp_revision"] = package["revision"]
        for field, value in (
            ("source", "\n"),
            ("source_version", "   "),
        ):
            changed = copy.deepcopy(report)
            changed["records"][0][field] = value
            with self.subTest(field=field):
                self.assertFalse(common.conforms(schema, changed))
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_BASELINE_SHAPE$"
                ):
                    baseline.validate_baseline(changed, package=package)

        changed = copy.deepcopy(report)
        changed["records"][0]["evidence"][0]["source"] = " \t "
        self.assertFalse(common.conforms(schema, changed))
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_BASELINE_SHAPE$"
        ):
            baseline.validate_baseline(changed, package=package)

        long_value = "x" * 4001
        report["records"][0]["source"] = long_value
        self.assertTrue(common.conforms(schema, report))
        checked = baseline.validate_baseline(report, package=package)
        self.assertEqual(checked["records"][0]["source"], long_value)

    def test_schema_and_runtime_reject_non_finite_evidence_numbers(self):
        schema = json.loads(
            (F / "references/capability-baseline.schema.json").read_text(
                encoding="utf-8"
            )
        )
        package = self.package()
        for value in (float("nan"), float("inf"), -float("inf")):
            report = self.report(package)
            report["records"][0]["evidence"][0]["value"] = value
            with self.subTest(value=repr(value)):
                self.assertFalse(common.conforms(schema, report))
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_BASELINE_SHAPE$"
                ):
                    baseline.validate_baseline(report, package=package)

    def test_markdown_is_canonical_and_byte_exact(self):
        package = self.package()
        report = self.report(
            package, wp_id=package["work_packages"][0]["id"].lower()
        )
        before = copy.deepcopy(report)

        rendered = baseline.markdown(report)

        self.assertIsInstance(rendered, str)
        self.assertTrue(rendered.endswith("\n"))
        self.assertEqual(report, before)
        self.assertIn("# Capability Baseline: caldova-service", rendered)
        self.assertIn('"subsystem_source": "caldova-solution-design"', rendered)
        baseline.verify_markdown(report, rendered.encode("utf-8"))
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PROJECTION_MISMATCH$"
        ):
            baseline.verify_markdown(report, rendered + "forged\n")


if __name__ == "__main__":
    unittest.main()
