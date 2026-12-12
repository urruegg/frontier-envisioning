# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Business-readiness and sign-off contract tests for SF2."""
from __future__ import annotations

import copy
import importlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tests"))
from sf2_fixture import Fixture  # noqa: E402

F = (
    Path(__file__).resolve().parents[2]
    / "plugin"
    / "skills"
    / "frontier-software-factory"
)
sys.path.insert(0, str(F / "scripts"))
common = importlib.import_module("factory_common")
model = importlib.import_module("requirements_model")
projection = importlib.import_module("requirements_projection")


READINESS = (
    "integration-truth",
    "dev-per-tech-stack",
    "service-doubles",
    "synthetic-data",
    "ci-duration",
    "preview-affordability",
)


class RequirementsReadiness(unittest.TestCase):
    def setUp(self):
        self.fixture = Fixture()

    @staticmethod
    def resolved_readiness():
        return [
            {
                "id": item_id,
                "applicability": "applicable",
                "role": f"Synthetic {item_id} owner",
                "gap": None,
                "evidence": "synthetic-only",
            }
            for item_id in READINESS
        ]

    def test_draft_missing_registry_is_structurally_valid_but_gapped(self):
        package = self.fixture.package()

        self.assertTrue(model.readiness_gaps(package))
        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )

        self.assertNotIn("business_signoff", checked)
        self.assertIn("- Status: draft\n", projection.markdown(checked))

    def test_approved_signoff_blocks_when_readiness_is_incomplete(self):
        package = self.fixture.package()
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_READINESS_BLOCKED$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

    def test_applicable_blocking_gap_prevents_approved_projection(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["readiness"][0]["gap"] = (
            "Integration truth is not yet evidenced."
        )
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_READINESS_BLOCKED$"
        ):
            model.validate_package(package, profile=self.fixture.profile())
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_READINESS_BLOCKED$"
        ):
            projection.markdown(package)

    def test_complete_applicable_registry_allows_exact_approved_signoff(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )
        before = copy.deepcopy(package)

        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )

        self.assertEqual(model.readiness_gaps(checked), [])
        self.assertEqual(package, before)
        self.assertIn("- Status: approved\n", projection.markdown(checked))

    def test_approved_signoff_requires_exact_readiness_snapshot(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )

        self.assertIn("readiness_sha256", package["business_signoff"])
        del package["business_signoff"]["readiness_sha256"]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_SIGNOFF_INVALID$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

    def test_readiness_change_after_approval_invalidates_signoff(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )
        package["readiness"][0]["evidence"] = "synthetic-only-updated"

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_SIGNOFF_INVALID$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

    def test_readiness_order_does_not_change_approved_snapshot_hash(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )
        package["readiness"].reverse()

        model.validate_package(package, profile=self.fixture.profile())

    def test_to_confirm_and_missing_items_are_explicit_draft_gaps(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()[:2]
        package["readiness"][1]["applicability"] = "to-confirm"
        package["readiness"][1]["gap"] = (
            "No DEV environment is evidenced for the declared Tech Stack."
        )

        gaps = model.readiness_gaps(package)

        self.assertEqual(
            {gap["id"] for gap in gaps},
            set(READINESS[1:]),
        )
        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )
        self.assertEqual(len(checked["readiness"]), 2)

    def test_not_applicable_item_is_exempt_only_with_evidence(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["readiness"][5]["applicability"] = "not-applicable"
        package["readiness"][5]["evidence"] = (
            "Synthetic scope has no Preview environment."
        )
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )

        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )
        self.assertEqual(model.readiness_gaps(checked), [])

        package["readiness"][5]["gap"] = "Budget remains unknown."
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_SIGNOFF_INVALID$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

    def test_readiness_shape_applicability_and_duplicates_are_exact(self):
        malformed = (
            ("unsupported applicability", "unknown"),
            ("unknown item", "invented-item"),
        )
        for label, value in malformed:
            package = self.fixture.package()
            package["readiness"] = self.resolved_readiness()
            target = package["readiness"][0]
            target["applicability" if label.startswith("unsupported") else "id"] = value
            with self.subTest(label=label), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["readiness"].append(copy.deepcopy(package["readiness"][0]))
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

    def test_rejected_signoff_remains_rejected_despite_readiness_gaps(self):
        package = self.fixture.package()
        package["business_signoff"] = self.fixture.signoff_for(package)

        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )

        self.assertIn("- Status: rejected\n", projection.markdown(checked))

    def test_rejected_signoff_may_omit_readiness_snapshot(self):
        package = self.fixture.package()
        package["business_signoff"] = self.fixture.signoff_for(package)

        self.assertNotIn("readiness_sha256", package["business_signoff"])
        model.validate_package(package, profile=self.fixture.profile())

    def test_new_identity_scope_or_inventory_cannot_reuse_signoff(self):
        package = self.fixture.package()
        package["readiness"] = self.resolved_readiness()
        package["business_signoff"] = self.fixture.signoff_for(
            package, disposition="approved"
        )
        for field in ("revision", "handover_scope", "material_inventory"):
            changed = copy.deepcopy(package)
            if field == "revision":
                changed[field] += 1
            elif field == "handover_scope":
                changed[field] += "-extended"
            else:
                changed[field][0]["bytes"] += 1
            with self.subTest(field=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_SIGNOFF_INVALID$"
            ):
                model.validate_package(
                    changed, profile=self.fixture.profile()
                )

    def test_signoff_role_date_disposition_and_binding_are_exact(self):
        mutations = (
            ("role", " \t "),
            ("date", "2026-12-11"),
            ("disposition", "reviewed"),
            ("evidence", " \t "),
            ("rp_id", "RP-2026-999"),
            ("rp_revision", True),
            ("scope", " \t "),
            ("material_inventory_sha256", "A" * 64),
            ("readiness_sha256", "A" * 64),
            ("extra", "not-allowed"),
        )
        for field, value in mutations:
            package = self.fixture.package()
            package["readiness"] = self.resolved_readiness()
            package["business_signoff"] = self.fixture.signoff_for(
                package, disposition="approved"
            )
            package["business_signoff"][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_SIGNOFF_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())


if __name__ == "__main__":
    unittest.main()
