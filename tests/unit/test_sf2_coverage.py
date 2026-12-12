# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Accountable Work Breakdown Structure contract tests for SF2."""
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


class RequirementsCoverage(unittest.TestCase):
    def setUp(self):
        self.fixture = Fixture()

    @staticmethod
    def reference(value):
        return {
            "id": value["id"],
            "source": value["source"],
            "source_version": value["source_version"],
        }

    def external_package(self, rp_id="RP-2026-002"):
        package = self.fixture.package()
        package["rp_id"] = rp_id
        for feature in package["features"]:
            feature["id"] += "-EXT"
        for acceptance in package["acceptance"]:
            acceptance["id"] += "-EXT"
            acceptance["feature"]["id"] += "-EXT"
        for work_package in package["work_packages"]:
            work_package["id"] += "-EXT"
            work_package["subsystem"]["rp_id"] = rp_id
            for edge in work_package["coverage"]:
                edge["acceptance"]["id"] += "-EXT"
                edge["acceptance"]["rp_id"] = rp_id
        for acceptance in package["acceptance"]:
            acceptance["feature"]["rp_id"] = rp_id
        return package

    def test_valid_c3_fixture_allows_one_primary_contributors_and_references(self):
        package = self.fixture.package()
        primary = package["work_packages"][0]["coverage"][0]
        package["work_packages"][1]["coverage"] = [
            {**copy.deepcopy(primary), "role": "CONTRIBUTOR"},
            {**copy.deepcopy(primary), "role": "REFERENCE"},
        ]
        before = copy.deepcopy(package)

        checked = model.validate_wbs(package)

        self.assertEqual(checked, package)
        self.assertEqual(package, before)
        self.assertEqual(checked["acceptance"][0]["id"], "AC-CAL-17")
        self.assertEqual(checked["work_packages"][0]["id"], "WP-CAL-1")

    def test_c3_schema_preserves_optional_wbs_references_and_applicability(self):
        package = self.fixture.package()
        initiative = {
            "id": "INIT-CAL-1",
            "source": "caldova-portfolio",
            "source_version": "synthetic-1",
        }
        package["initiatives"] = [initiative]
        package["features"][0]["initiative"] = initiative
        package["acceptance"][0]["applicability"] = "selected"
        package["work_packages"][1]["dependencies"] = [
            self.reference(package["work_packages"][0])
        ]

        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )

        self.assertEqual(checked["features"][0]["initiative"], initiative)
        self.assertEqual(checked["acceptance"][0]["applicability"], "selected")
        self.assertEqual(
            checked["work_packages"][1]["dependencies"],
            [self.reference(package["work_packages"][0])],
        )

    def test_initiative_reference_resolves_globally_without_ambiguity(self):
        package = self.fixture.package()
        package["initiatives"] = [
            {
                "id": "INIT-CAL-1",
                "source": "caldova-portfolio",
                "source_version": "synthetic-1",
            }
        ]
        package["features"][0]["initiative"] = copy.deepcopy(
            package["initiatives"][0]
        )
        other = self.external_package()
        other["initiatives"] = copy.deepcopy(package["initiatives"])

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_REFERENCE_INVALID$"
        ):
            model.validate_wbs(package, package_set=(other,))

        qualified = copy.deepcopy(package)
        qualified["features"][0]["initiative"].update(
            rp_id=package["rp_id"], rp_revision=package["revision"]
        )
        other["initiatives"] = [
            {**item, "id": item["id"] + "-EXT"} for item in other["initiatives"]
        ]
        model.validate_wbs(qualified, package_set=(other,))

        for field, value in (
            ("rp_id", "RP-2026-999"),
            ("rp_revision", 9),
            ("id", "INIT-MISSING"),
        ):
            malformed = copy.deepcopy(qualified)
            malformed["features"][0]["initiative"][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_REFERENCE_INVALID$"
            ):
                model.validate_wbs(malformed, package_set=(other,))

    def test_subsystem_registry_is_required_and_resolved_exactly(self):
        package = self.fixture.package()
        del package["subsystems"]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

        package = self.fixture.package()
        package["work_packages"][0]["subsystem"]["id"] = "subsystem-missing"
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_REFERENCE_INVALID$"
        ):
            model.validate_wbs(package)

        package = self.fixture.package()
        other = self.external_package()
        package["work_packages"][1]["subsystem"] = {
            **self.reference(other["subsystems"][0]),
            "rp_id": other["rp_id"],
            "rp_revision": other["revision"],
        }
        checked = model.validate_wbs(package, package_set=(other,))
        self.assertEqual(
            checked["work_packages"][1]["subsystem"]["rp_id"],
            "RP-2026-002",
        )

    def test_split_link_preserves_typed_qualified_endpoints_and_reason(self):
        package = self.fixture.package()
        package["split_links"] = [
            {
                "source": {
                    "kind": "feature",
                    "reference": {
                        **self.reference(package["features"][0]),
                        "rp_id": package["rp_id"],
                        "rp_revision": package["revision"],
                    },
                },
                "target": {
                    "kind": "work-package",
                    "reference": {
                        **self.reference(package["work_packages"][1]),
                        "rp_id": package["rp_id"],
                        "rp_revision": package["revision"],
                    },
                },
                "direction": "source-to-target",
                "reason": "Split review from fulfilment work.",
            }
        ]

        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )

        self.assertEqual(checked["split_links"], package["split_links"])

    def test_split_link_accepts_qualified_initiative_endpoint(self):
        package = self.fixture.package()
        initiative = {
            "id": "INIT-CAL-1",
            "source": "caldova-portfolio",
            "source_version": "synthetic-1",
        }
        package["initiatives"] = [initiative]
        package["split_links"] = [
            {
                "source": {
                    "kind": "initiative",
                    "reference": {
                        **initiative,
                        "rp_id": package["rp_id"],
                        "rp_revision": package["revision"],
                    },
                },
                "target": {
                    "kind": "feature",
                    "reference": {
                        **self.reference(package["features"][0]),
                        "rp_id": package["rp_id"],
                        "rp_revision": package["revision"],
                    },
                },
                "direction": "source-to-target",
                "reason": "Initiative split into the feature.",
            }
        ]

        self.assertEqual(
            model.validate_package(
                package, profile=self.fixture.profile()
            )["split_links"][0]["source"]["kind"],
            "initiative",
        )

    def test_initiatives_use_declared_canonical_top_level_position(self):
        package = self.fixture.package()
        package["initiatives"] = [
            {
                "id": "INIT-CAL-2",
                "source": "caldova-portfolio",
                "source_version": "synthetic-2",
            },
            {
                "id": "INIT-CAL-1",
                "source": "caldova-portfolio",
                "source_version": "synthetic-1",
            },
        ]
        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )
        permuted = copy.deepcopy(package)
        permuted["initiatives"].reverse()

        self.assertLess(
            list(checked).index("initiatives"),
            list(checked).index("subsystems"),
        )
        self.assertEqual(
            model.canonical_bytes(checked),
            model.canonical_bytes(
                model.validate_package(
                    permuted, profile=self.fixture.profile()
                )
            ),
        )

    def test_long_dependency_chain_is_acyclic_without_recursion(self):
        package = self.fixture.package()
        chain = []
        for index in range(1100):
            chain.append(
                {
                    **copy.deepcopy(package["work_packages"][1]),
                    "id": f"WP-LONG-{index:04d}",
                    "dependencies": (
                        [
                            {
                                **self.reference(
                                    package["work_packages"][1]
                                ),
                                "id": f"WP-LONG-{index + 1:04d}",
                                "rp_id": package["rp_id"],
                                "rp_revision": package["revision"],
                            }
                        ]
                        if index < 1099
                        else []
                    ),
                }
            )
        package["work_packages"] = [package["work_packages"][0], *chain]

        checked = model.validate_wbs(package)
        self.assertEqual(len(checked["work_packages"]), 1101)

        chain[-1]["dependencies"] = [
            {
                **self.reference(chain[-1]),
                "id": "WP-LONG-0000",
                "rp_id": package["rp_id"],
                "rp_revision": package["revision"],
            }
        ]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_wbs(package)

    def test_empty_wbs_accepts_empty_subsystem_registry(self):
        package = self.fixture.package()
        package["acceptance"] = []
        package["work_packages"] = []
        package["subsystems"] = []

        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )

        self.assertEqual(checked["work_packages"], [])
        self.assertEqual(checked["subsystems"], [])

    def test_package_set_candidate_requires_complete_wbs_collections(self):
        package = self.fixture.package()
        candidate = self.fixture.package()
        candidate["rp_id"] = "RP-2026-002"
        del candidate["work_packages"]

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_wbs(package, package_set=(candidate,))

    def test_validate_wbs_rejects_malformed_package_identity_fields(self):
        mutations = (
            ("handover_scope", None),
            ("handover_scope", 7),
            ("handover_scope", "   "),
            ("domain", None),
            ("domain", []),
            ("domain", {"id": 7}),
        )
        for field, value in mutations:
            package = self.fixture.package()
            candidate = self.fixture.package()
            candidate["rp_id"] = "RP-2026-002"
            candidate[field] = value
            with self.subTest(field=field, value=value), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_wbs(package, package_set=(candidate,))

    def test_malformed_package_rp_id_type_raises_static_package_error(self):
        package = self.fixture.package()
        package["rp_id"] = 7
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_wbs(package)

        package = self.fixture.package()
        package["supersedes"] = {"rp_id": 7, "revision": 1}
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_wbs(package)

    def test_malformed_qualified_reference_types_raise_static_reference_errors(self):
        malformed_fields = (
            ("rp_id", 7),
            ("id", 7),
            ("source", 7),
            ("source_version", 7),
        )
        for field, value in malformed_fields:
            package = self.fixture.package()
            package["work_packages"][0]["coverage"][0]["acceptance"][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_REFERENCE_INVALID$"
            ):
                model.validate_wbs(package)

    def test_split_links_reject_dangling_and_malformed_references(self):
        package = self.fixture.package()
        package["split_links"] = [
            {
                "source": {
                    "kind": "feature",
                    "reference": {
                        **self.reference(package["features"][0]),
                        "rp_id": package["rp_id"],
                        "rp_revision": package["revision"],
                    },
                },
                "target": {
                    "kind": "work-package",
                    "reference": {
                        **self.reference(package["work_packages"][0]),
                        "rp_id": package["rp_id"],
                        "rp_revision": package["revision"],
                    },
                },
                "direction": "source-to-target",
                "reason": "Synthetic split.",
            }
        ]
        package["split_links"][0]["target"]["reference"]["id"] = "WP-MISSING"
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_REFERENCE_INVALID$"
        ):
            model.validate_wbs(package)

        package = self.fixture.package()
        package["split_links"] = [
            {
                "source": self.reference(package["features"][0]),
                "target": self.reference(package["work_packages"][0]),
                "direction": "sideways",
                "reason": "",
                "extra": True,
            }
        ]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

    def test_optional_initiative_and_scalar_feature_and_wp_dimensions(self):
        package = self.fixture.package()
        initiative = {
            "id": "INIT-CAL-1",
            "source": "caldova-portfolio",
            "source_version": "synthetic-1",
        }
        package["initiatives"] = [initiative]
        package["features"][0]["initiative"] = initiative

        self.assertEqual(
            model.validate_wbs(package)["features"][0]["initiative"],
            initiative,
        )

        for collection, field in (
            ("features", "domain"),
            ("work_packages", "subsystem"),
        ):
            malformed = self.fixture.package()
            malformed[collection][0][field] = [malformed[collection][0][field]]
            with self.subTest(collection=collection), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_wbs(malformed)

    def test_missing_duplicate_primary_and_out_of_scope_ac(self):
        missing = self.fixture.package()
        missing["work_packages"][0]["coverage"] = []
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PRIMARY_COVERAGE$"
        ):
            model.validate_wbs(missing)

        duplicate = self.fixture.package()
        duplicate["work_packages"][1]["coverage"] = [
            {
                **copy.deepcopy(duplicate["work_packages"][0]["coverage"][0]),
                "role": "PRIMARY",
            }
        ]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PRIMARY_COVERAGE$"
        ):
            model.validate_wbs(duplicate)

        excluded = self.fixture.package()
        excluded["acceptance"][0]["applicability"] = "excluded"
        excluded["work_packages"][0]["coverage"] = []
        self.assertEqual(model.validate_wbs(excluded)["acceptance"][0]["id"], "AC-CAL-17")

    def test_validate_package_invokes_accountability_validation_after_shape(self):
        package = self.fixture.package()
        package["work_packages"][0]["coverage"] = []

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PRIMARY_COVERAGE$"
        ):
            model.validate_package(package, profile=self.fixture.profile())

    def test_shipped_caldova_requirements_package_is_publicly_valid(self):
        path = (
            F
            / "examples"
            / "caldova-requirements-package.json"
        )
        package = common.decode(path.read_bytes())

        checked = model.validate_package(
            package, profile=self.fixture.profile()
        )

        self.assertEqual(checked["rp_id"], "RP-2026-001")
        self.assertEqual(checked["subsystems"][0]["id"], "subsystem-service-portal")

    def test_wbs_reference_arrays_are_canonical_permutation_equivalent(self):
        package = self.fixture.package()
        package["work_packages"][0]["coverage"] = [
            {
                "acceptance": copy.deepcopy(
                    package["work_packages"][0]["coverage"][0]["acceptance"]
                ),
                "role": "PRIMARY",
            },
            {
                "acceptance": {
                    **copy.deepcopy(
                        package["work_packages"][0]["coverage"][0]["acceptance"]
                    ),
                    "id": "AC-CAL-18",
                },
                "role": "REFERENCE",
            },
        ]
        package["acceptance"].append(
            {
                **copy.deepcopy(package["acceptance"][0]),
                "id": "AC-CAL-18",
                "applicability": "excluded",
            }
        )
        package["work_packages"][0]["dependencies"] = [
            {
                **self.reference(package["work_packages"][1]),
                "rp_id": package["rp_id"],
                "rp_revision": package["revision"],
            }
        ]
        package["split_links"] = []
        for target in package["work_packages"]:
            package["split_links"].append(
                {
                    "source": {
                        "kind": "feature",
                        "reference": {
                            **self.reference(package["features"][0]),
                            "rp_id": package["rp_id"],
                            "rp_revision": package["revision"],
                        },
                    },
                    "target": {
                        "kind": "work-package",
                        "reference": {
                            **self.reference(target),
                            "rp_id": package["rp_id"],
                            "rp_revision": package["revision"],
                        },
                    },
                    "direction": "source-to-target",
                    "reason": target["id"],
                }
            )

        baseline = model.canonical_bytes(
            model.validate_package(package, profile=self.fixture.profile())
        )
        permuted = copy.deepcopy(package)
        permuted["work_packages"][0]["coverage"].reverse()
        permuted["work_packages"][0]["dependencies"].reverse()
        permuted["split_links"].reverse()
        checked = model.validate_package(
            permuted, profile=self.fixture.profile()
        )

        self.assertEqual(model.canonical_bytes(checked), baseline)

    def test_rejects_dangling_acceptance_feature_and_wp_references(self):
        cases = []
        package = self.fixture.package()
        package["work_packages"][0]["coverage"][0]["acceptance"]["id"] = "AC-MISSING"
        cases.append(package)

        package = self.fixture.package()
        package["acceptance"][0]["feature"]["id"] = "FEAT-MISSING"
        cases.append(package)

        package = self.fixture.package()
        package["work_packages"][0]["dependencies"] = [
            {
                "id": "WP-MISSING",
                "source": "caldova-planning",
                "source_version": "synthetic-1",
            }
        ]
        cases.append(package)

        package = self.fixture.package()
        package["subsystems"] = [
            self.reference(package["work_packages"][0]["subsystem"])
        ]
        package["work_packages"][0]["subsystem"]["id"] = "subsystem-missing"
        cases.append(package)

        for package in cases:
            with self.subTest(package=package), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_REFERENCE_INVALID$"
            ):
                model.validate_wbs(package)

    def test_rejects_duplicate_ids_in_source_namespace(self):
        for collection in ("features", "acceptance", "work_packages"):
            package = self.fixture.package()
            package[collection].append(copy.deepcopy(package[collection][0]))
            with self.subTest(collection=collection), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_wbs(package)

    def test_rejects_dependency_and_supersession_cycles(self):
        package = self.fixture.package()
        first, second = package["work_packages"]
        first["dependencies"] = [self.reference(second)]
        second["dependencies"] = [self.reference(first)]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_wbs(package)

        first = self.fixture.package()
        second = copy.deepcopy(first)
        second["rp_id"] = "RP-2026-002"
        first["supersedes"] = {
            "rp_id": second["rp_id"],
            "revision": second["revision"],
        }
        second["supersedes"] = {
            "rp_id": first["rp_id"],
            "revision": first["revision"],
        }
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_wbs(first, package_set=(second,))

    def test_qualified_cross_package_reference_resolves_exact_revision(self):
        package = self.fixture.package()
        other = self.external_package()
        reference = copy.deepcopy(other["acceptance"][0])
        reference = {
            **self.reference(reference),
            "rp_id": other["rp_id"],
            "rp_revision": other["revision"],
        }
        package["work_packages"][1]["coverage"] = [
            {"acceptance": reference, "role": "CONTRIBUTOR"}
        ]

        checked = model.validate_wbs(package, package_set=(other,))

        self.assertEqual(
            checked["work_packages"][1]["coverage"][0]["acceptance"]["rp_id"],
            "RP-2026-002",
        )

    def test_rejects_ambiguous_unqualified_or_wrong_revision_references(self):
        package = self.fixture.package()
        other = copy.deepcopy(package)
        other["rp_id"] = "RP-2026-002"
        package["acceptance"][0]["id"] = "AC-ONLY-LOCAL"
        external = copy.deepcopy(other["acceptance"][0])
        package["work_packages"][1]["coverage"] = [
            {"acceptance": external, "role": "REFERENCE"}
        ]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_REFERENCE_INVALID$"
        ):
            model.validate_wbs(package, package_set=(other,))

        qualified = copy.deepcopy(package)
        external = copy.deepcopy(other["acceptance"][0])
        external.update(rp_id=other["rp_id"], rp_revision=other["revision"] + 1)
        qualified["work_packages"][1]["coverage"] = [
            {"acceptance": external, "role": "REFERENCE"}
        ]
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_REFERENCE_INVALID$"
        ):
            model.validate_wbs(qualified, package_set=(other,))

    def test_unqualified_reference_rejects_local_and_external_duplicate(self):
        package = self.fixture.package()
        other = copy.deepcopy(package)
        other["rp_id"] = "RP-2026-002"
        reference = copy.deepcopy(package["acceptance"][0])
        package["work_packages"][1]["coverage"] = [
            {"acceptance": reference, "role": "REFERENCE"}
        ]

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_REFERENCE_INVALID$"
        ):
            model.validate_wbs(package, package_set=(other,))

    def test_unqualified_reference_rejects_older_same_rp_revision(self):
        prior = self.fixture.package()
        current = copy.deepcopy(prior)
        current["revision"] = 2
        current["supersedes"] = {
            "rp_id": prior["rp_id"],
            "revision": prior["revision"],
        }
        for acceptance in current["acceptance"]:
            acceptance["feature"]["rp_revision"] = current["revision"]
        for work_package in current["work_packages"]:
            work_package["subsystem"]["rp_revision"] = current["revision"]
            for edge in work_package["coverage"]:
                edge["acceptance"]["rp_revision"] = current["revision"]
        current["acceptance"][0]["feature"].pop("rp_id")
        current["acceptance"][0]["feature"].pop("rp_revision")

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_REFERENCE_INVALID$"
        ):
            model.validate_wbs(current, package_set=(prior,))

        qualified = copy.deepcopy(current)
        qualified["acceptance"][0]["feature"].update(
            rp_id=current["rp_id"], rp_revision=current["revision"]
        )
        model.validate_wbs(qualified, package_set=(prior,))

    def test_same_rp_identity_and_supersession_are_revision_safe(self):
        first = self.fixture.package()
        second = copy.deepcopy(first)
        second["revision"] = 2
        second["supersedes"] = {"rp_id": first["rp_id"], "revision": 1}
        third = copy.deepcopy(second)
        third["revision"] = 3
        third["supersedes"] = {"rp_id": second["rp_id"], "revision": 2}

        changed = copy.deepcopy(first)
        changed["handover_scope"] = "different-scope"
        changed["acceptance"][0]["applicability"] = "excluded"
        changed["work_packages"][0]["coverage"] = []
        second["acceptance"][0]["applicability"] = "excluded"
        second["work_packages"][0]["coverage"] = []
        for acceptance in third["acceptance"]:
            acceptance["feature"].update(
                rp_id=third["rp_id"], rp_revision=third["revision"]
            )
        for work_package in third["work_packages"]:
            work_package["subsystem"].update(
                rp_id=third["rp_id"], rp_revision=third["revision"]
            )
            for edge in work_package["coverage"]:
                edge["acceptance"].update(
                    rp_id=third["rp_id"], rp_revision=third["revision"]
                )
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_package(
                third,
                package_set=(changed, second),
                profile=self.fixture.profile(),
            )

        for target in (3, 4):
            invalid = copy.deepcopy(third)
            invalid["supersedes"]["revision"] = target
            package_set = (first, second)
            if target == 3:
                package_set = (first, second)
            with self.subTest(target=target), self.assertRaisesRegex(
                common.FactoryError,
                r"^SF2_(PACKAGE|REFERENCE)_INVALID$",
            ):
                model.validate_wbs(invalid, package_set=package_set)

    def test_primary_coverage_is_aggregated_for_cross_package_acceptance(self):
        package = self.fixture.package()
        other = self.external_package()
        other["work_packages"][0]["coverage"] = []
        external = {
            **self.reference(other["acceptance"][0]),
            "rp_id": other["rp_id"],
            "rp_revision": other["revision"],
        }
        package["work_packages"][1]["coverage"] = [
            {"acceptance": external, "role": "PRIMARY"}
        ]

        checked = model.validate_wbs(package, package_set=(other,))

        self.assertEqual(
            checked["work_packages"][1]["coverage"][0]["role"], "PRIMARY"
        )

    def test_cross_package_acceptance_rejects_two_primary_owners(self):
        package = self.fixture.package()
        other = self.external_package()
        external = {
            **self.reference(other["acceptance"][0]),
            "rp_id": other["rp_id"],
            "rp_revision": other["revision"],
        }
        package["work_packages"][1]["coverage"] = [
            {"acceptance": external, "role": "PRIMARY"}
        ]

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PRIMARY_COVERAGE$"
        ):
            model.validate_wbs(package, package_set=(other,))


if __name__ == "__main__":
    unittest.main()
