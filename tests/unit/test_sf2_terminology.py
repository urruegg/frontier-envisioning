# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""N2 terminology checks stay scoped to exact C3/C0 schema paths."""
from __future__ import annotations

import copy
import importlib
import importlib.util
import json
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tests.factory_fixture import prepare
from tests.sf2_fixture import Fixture
from tests.unit._util import ROOT, load

IDENTITY = ROOT / "plugin/skills/frontier-agent-identity"
FACTORY = ROOT / "plugin/skills/frontier-software-factory"
PROFILE = IDENTITY / "kit/config/naming-profile.json"


class Sf2Terminology(unittest.TestCase):
    def setUp(self):
        self.naming = load(
            "plugin/skills/frontier-agent-identity/kit/scripts/naming_profile.py",
            "sf2_terminology_naming_review",
        )
        self.profile = json.loads(PROFILE.read_text(encoding="utf-8"))
        self.avoid = self.profile["terminology"][0]["avoid"][1]
        self.package_profile = copy.deepcopy(self.profile)
        self.package_profile["profile_id"] = "caldova-software-factory"
        sys.path.insert(0, str(FACTORY / "scripts"))
        self.addCleanup(lambda: sys.path.remove(str(FACTORY / "scripts")))
        self.projection = importlib.import_module("factory_projection")
        self.requirements = importlib.import_module("requirements_projection")
        self.model = importlib.import_module("requirements_model")
        self.common = importlib.import_module("factory_common")

    def package(self, handover_scope="service-request-review"):
        package = Fixture().package()
        package["handover_scope"] = handover_scope
        return self.model.validate_package(package, profile=Fixture().profile())

    def test_valid_c3_generated_scope_is_reported_without_payload_value(self):
        package = self.package(f"Review {self.avoid} handover")

        self.assertEqual(
            self.naming.check_generated_text(package, self.package_profile),
            [
                {
                    "path": "$.handover_scope",
                    "preferred": "Software Factory",
                    "applies_to": "generated-text",
                }
            ],
        )

    def test_valid_c3_machine_ids_paths_and_authored_names_are_exact_exemptions(self):
        package = self.package()
        package["domain"]["id"] = "Agent Factory"
        for feature in package["features"]:
            feature["domain"]["id"] = package["domain"]["id"]
        package["features"][0]["source_version"] = self.avoid
        package["acceptance"][0]["feature"]["source_version"] = self.avoid
        package["acceptance"][0]["source"] = self.avoid
        for work_package in package["work_packages"]:
            for edge in work_package["coverage"]:
                edge["acceptance"]["source"] = self.avoid
        package["subsystems"][0]["id"] = self.avoid
        for work_package in package["work_packages"]:
            work_package["subsystem"]["id"] = self.avoid
        package["material_inventory"][0]["path"] = f"attachments/{self.avoid}.json"
        package["readiness"] = [
            {
                "id": item_id,
                "applicability": "applicable",
                "role": f"Synthetic {item_id} owner",
                "gap": None,
                "evidence": "synthetic-only",
            }
            for item_id in (
                "integration-truth",
                "dev-per-tech-stack",
                "service-doubles",
                "synthetic-data",
                "ci-duration",
                "preview-affordability",
            )
        ]
        package["business_signoff"] = Fixture().signoff_for(
            package,
            disposition="approved",
        )
        package["business_signoff"]["evidence"] = self.avoid
        checked = self.model.validate_package(package, profile=Fixture().profile())

        self.assertEqual(
            self.naming.check_generated_text(checked, self.package_profile),
            [],
        )

    def test_arbitrary_class_names_do_not_create_exemptions(self):
        for class_name in ("history", "provenance", "licence", "licenses"):
            with self.subTest(class_name=class_name):
                document = {
                    "schema": "frontier-unrelated/1.0",
                    class_name: {"text": self.avoid},
                }
                self.assertEqual(
                    [
                        row["path"]
                        for row in self.naming.check_generated_text(
                            document,
                            self.package_profile,
                        )
                    ],
                    [f"$.{class_name}.text"],
                )

    def test_machine_role_exemption_does_not_wildcard_extra_schema_paths(self):
        package = self.package()
        package["features"][0]["unexpected"] = {"text": self.avoid}

        self.assertEqual(
            [
                row["path"]
                for row in self.naming.check_generated_text(
                    package,
                    self.package_profile,
                )
            ],
            ["$.features[0][object].text"],
        )

    def test_actual_context_quote_is_exempt_only_with_schema_attribution(self):
        attributed = {
            "schema": "frontier-context/1.0",
            "facts": [{
                "evidence": [{
                    "source": "E01",
                    "quote": self.avoid,
                }]
            }],
        }
        self.assertEqual(
            self.naming.check_generated_text(attributed, self.package_profile),
            [],
        )

        unattributed = copy.deepcopy(attributed)
        unattributed["facts"][0]["evidence"][0].pop("source")
        self.assertEqual(
            [
                row["path"]
                for row in self.naming.check_generated_text(
                    unattributed,
                    self.package_profile,
                )
            ],
            ["$.facts[0].evidence[0].quote"],
        )

    def test_factory_wrapper_maps_profile_errors_to_static_factory_error(self):
        with self.assertRaisesRegex(
            self.common.FactoryError,
            r"^SF2_PROFILE_REQUIRED$",
        ):
            self.projection.check_generated_terminology(
                self.package(),
                {"schema": "invalid"},
                customer=True,
            )

    def test_factory_wrapper_preserves_naming_violation(self):
        with self.assertRaisesRegex(
            self.common.FactoryError,
            r"^SF2_NAMING_INVALID$",
        ):
            self.projection.check_generated_terminology(
                self.package(self.avoid),
                self.package_profile,
                customer=True,
            )

    def test_internal_finding_path_never_echoes_arbitrary_dict_keys(self):
        private_key = f"private-{self.avoid}"
        document = {
            "schema": "frontier-unrelated/1.0",
            private_key: {"text": self.avoid},
        }

        findings = self.naming.check_generated_text(document, self.package_profile)

        self.assertEqual(findings[0]["path"], "$[object].text")
        self.assertNotIn(private_key, repr(findings))
        self.assertNotIn(self.avoid, repr(findings))

    def test_whole_document_bypass_flags_do_not_clear_valid_generated_scope(self):
        package = self.package(self.avoid)
        package["naming_exempt"] = True

        self.assertEqual(
            [
                row["path"]
                for row in self.naming.check_generated_text(
                    package,
                    self.package_profile,
                )
            ],
            ["$.handover_scope"],
        )

    def test_customer_requires_or_resolves_canonical_profile(self):
        package = self.package(self.avoid)
        with self.assertRaisesRegex(
            self.common.FactoryError,
            r"^SF2_NAMING_INVALID$",
        ):
            self.requirements.markdown(package)

        raw = self.requirements.markdown(
            self.package(),
            profile=self.package_profile,
        ).encode("utf-8")
        with self.assertRaisesRegex(
            self.common.FactoryError,
            r"^SF2_NAMING_INVALID$",
        ):
            self.requirements.verify_projection(package, raw)

    def test_missing_canonical_customer_profile_is_static(self):
        with TemporaryDirectory() as temporary:
            base = Path(temporary)
            copied = base / "kit" / "scripts" / "naming_profile.py"
            copied.parent.mkdir(parents=True)
            shutil.copyfile(
                IDENTITY / "kit/scripts/naming_profile.py",
                copied,
            )
            spec = importlib.util.spec_from_file_location(
                "missing_sf2_canonical_profile",
                copied,
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            with self.assertRaisesRegex(ValueError, r"^SF2_PROFILE_REQUIRED$"):
                module.check_generated_text(self.package(), customer=True)

    def test_customer_factory_export_resolves_profile_when_omitted(self):
        with TemporaryDirectory() as temporary:
            fixture = prepare(temporary)
            fixture["request"]["customer_scope"] = self.avoid
            contract = importlib.import_module("factory_contract")
            intake, _, _ = contract.materialize(
                fixture["request"]["intake"],
                fixture["baseline"],
                fixture["source"],
                self.common.read,
            )
            with self.assertRaisesRegex(
                self.common.FactoryError,
                r"^SF2_NAMING_INVALID$",
            ):
                self.projection.export_metadata(
                    fixture["request"],
                    intake,
                    "2.0.0",
                    "not-requested",
                )


if __name__ == "__main__":
    unittest.main()
