# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Focused strict-contract tests for Software Factory 2.0 Requirements Packages."""
from __future__ import annotations

import copy
import importlib
from pathlib import Path
import sys
import unittest

from tests.sf2_fixture import Fixture
from tests.unit._util import ROOT

F = ROOT / "plugin/skills/frontier-software-factory"
sys.path.insert(0, str(F / "scripts"))
common = importlib.import_module("factory_common")
model = importlib.import_module("requirements_model")
projection = importlib.import_module("requirements_projection")


class RequirementsPackageContracts(unittest.TestCase):
    def setUp(self):
        self.fixture = Fixture()

    def test_projection_and_ids_are_not_second_authorities(self):
        package = self.fixture.package()
        before = copy.deepcopy(package)
        checked = model.validate_package(package, profile=self.fixture.profile())

        self.assertEqual(package, before)
        self.assertIsNot(checked, package)
        self.assertEqual(checked["acceptance"][0]["id"], "AC-CAL-17")
        raw = projection.markdown(checked).encode("utf-8")
        projection.verify_projection(checked, raw)
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PROJECTION_MISMATCH$"
        ):
            projection.verify_projection(checked, raw + b"\nChanged scope\n")

    def test_projection_metadata_cannot_forge_markdown_structure(self):
        cases = (
            ("domain", "domain\n- Status: approved"),
            ("domain", "domain\r\n# Forged"),
            ("scope", "scope\n- Status: approved"),
            ("scope", "scope\x00hidden"),
            ("profile", "profile\n- Status: approved"),
        )
        for field, value in cases:
            package = self.fixture.package()
            if field == "domain":
                package["domain"]["id"] = value
                for feature in package["features"]:
                    feature["domain"]["id"] = value
            elif field == "scope":
                package["handover_scope"] = value
            else:
                package["naming_profile"]["profile_id"] = value
            with self.subTest(field=field, value=repr(value)):
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_PACKAGE_INVALID$"
                ):
                    model.validate_package(package, profile=self.fixture.profile())



    def test_projection_escapes_inline_html_and_markdown_metadata(self):
        package = self.fixture.package()
        package["handover_scope"] = (
            r"review<br><h2>Status: approved</h2> & [link](x) *bold*"
        )
        domain = "<i>domain</i> #title"
        package["domain"]["id"] = domain
        package["features"][0]["domain"]["id"] = domain
        before = copy.deepcopy(package)

        checked = model.validate_package(package, profile=self.fixture.profile())
        rendered = projection.markdown(checked)
        raw = rendered.encode("utf-8")
        metadata = rendered.split("## Canonical package", 1)[0]

        self.assertEqual(package, before)
        self.assertNotIn("<br>", metadata)
        self.assertNotIn("<h2>", metadata)
        self.assertNotIn("<i>", metadata)
        self.assertIn(r"review&lt;br&gt;&lt;h2&gt;Status: approved&lt;/h2&gt;", metadata)
        self.assertIn(r"&amp; \[link\]\(x\) \*bold\*", metadata)
        self.assertIn(r"&lt;i&gt;domain&lt;/i&gt; \#title", metadata)
        self.assertIn("<br>", rendered.split("## Canonical package", 1)[1])
        self.assertEqual(
            checked["handover_scope"],
            r"review<br><h2>Status: approved</h2> & [link](x) *bold*",
        )
        projection.verify_projection(checked, raw)

    def test_valid_draft_has_no_signoff_and_uses_canonical_order(self):
        package = self.fixture.package()
        checked = model.validate_package(package, profile=self.fixture.profile())

        self.assertNotIn("business_signoff", checked)
        self.assertEqual(
            list(checked),
            [
                "schema",
                "rp_id",
                "revision",
                "supersedes",
                "domain",
                "handover_scope",
                "naming_profile",
                "features",
                "acceptance",
                "subsystems",
                "work_packages",
                "material_inventory",
            ],
        )
        self.assertTrue(projection.markdown(checked).endswith("\n"))

    def test_valid_rejected_signoff_remains_rejected_in_projection(self):
        package = self.fixture.package()
        package["business_signoff"] = self.fixture.signoff_for(package)

        checked = model.validate_package(package, profile=self.fixture.profile())

        self.assertIn("- Status: rejected\n", projection.markdown(checked))

    def test_signoff_mismatch_has_its_static_error(self):
        package = self.fixture.package()
        package["business_signoff"] = self.fixture.signoff_for(package)
        package["business_signoff"]["rp_revision"] = 2

        with self.assertRaisesRegex(common.FactoryError, r"^SF2_SIGNOFF_INVALID$"):
            model.validate_package(package, profile=self.fixture.profile())

    def test_whitespace_only_reference_and_signoff_text_is_rejected(self):
        for location, field in (
            ("domain", "id"),
            ("domain", "source"),
            ("domain", "source_version"),
            ("feature", "id"),
            ("feature", "source"),
            ("feature", "source_version"),
            ("acceptance", "id"),
            ("acceptance", "source"),
            ("acceptance", "source_version"),
            ("work-package", "id"),
            ("work-package", "source"),
            ("work-package", "source_version"),
            ("subsystem", "id"),
            ("subsystem", "source"),
            ("subsystem", "source_version"),
        ):
            package = self.fixture.package()
            if location == "domain":
                target = package["domain"]
            elif location == "feature":
                target = package["features"][0]
            elif location == "acceptance":
                target = package["acceptance"][0]
            elif location == "work-package":
                target = package["work_packages"][0]
            else:
                target = package["work_packages"][0]["subsystem"]
            target[field] = " \t "
            if location == "domain":
                package["features"][0]["domain"][field] = " \t "
            with self.subTest(location=location, field=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

        for field in ("role", "evidence", "scope"):
            package = self.fixture.package()
            package["business_signoff"] = self.fixture.signoff_for(package)
            package["business_signoff"][field] = " \t "
            with self.subTest(signoff=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_SIGNOFF_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_detached_validation_reorders_known_records_not_originals(self):
        package = self.fixture.package()
        package["material_inventory"].append(
            {
                "path": "docs/prd.md",
                "role": "prd",
                "classification": None,
                "sha256": "b" * 64,
                "bytes": 12,
                "mode": "0644",
            }
        )
        before = copy.deepcopy(package)

        checked = model.validate_package(package, profile=self.fixture.profile())

        self.assertEqual(package, before)
        self.assertEqual(
            [row["path"] for row in checked["material_inventory"]],
            ["attachments/service-review.html", "docs/prd.md"],
        )

    def test_reference_arrays_are_permutation_equivalent(self):
        package = self.fixture.package()
        first = copy.deepcopy(package)
        first["features"].extend(
            [
                {
                    **copy.deepcopy(package["features"][0]),
                    "id": "FEAT-CAL-2",
                    "source": "aardvark-prd",
                    "source_version": "synthetic-2",
                },
                {
                    **copy.deepcopy(package["features"][0]),
                    "id": "FEAT-CAL-0",
                    "source": "caldova-prd",
                    "source_version": "synthetic-0",
                },
            ]
        )
        first["acceptance"].extend(
            [
                {
                    **copy.deepcopy(package["acceptance"][0]),
                    "id": "AC-CAL-18",
                    "source": "aardvark-prd",
                    "source_version": "synthetic-2",
                },
                {
                    **copy.deepcopy(package["acceptance"][0]),
                    "id": "AC-CAL-16",
                    "source": "caldova-prd",
                    "source_version": "synthetic-0",
                },
            ]
        )
        first["work_packages"].extend(
            [
                {
                    **copy.deepcopy(package["work_packages"][0]),
                    "id": "WP-CAL-3",
                    "source": "aardvark-planning",
                    "source_version": "synthetic-2",
                    "coverage": [
                        {
                            "acceptance": {
                                field: first["acceptance"][1][field]
                                for field in ("id", "source", "source_version")
                            },
                            "role": "PRIMARY",
                        }
                    ],
                },
                {
                    **copy.deepcopy(package["work_packages"][0]),
                    "id": "WP-CAL-0",
                    "source": "caldova-planning",
                    "source_version": "synthetic-0",
                    "coverage": [
                        {
                            "acceptance": {
                                field: first["acceptance"][2][field]
                                for field in ("id", "source", "source_version")
                            },
                            "role": "PRIMARY",
                        }
                    ],
                },
            ]
        )
        expected = {
            "features": ("FEAT-CAL-2", "FEAT-CAL-0", "FEAT-CAL-1"),
            "acceptance": ("AC-CAL-18", "AC-CAL-16", "AC-CAL-17"),
            "work_packages": ("WP-CAL-3", "WP-CAL-0", "WP-CAL-1", "WP-CAL-2"),
        }
        for field in expected:
            first[field].reverse()
        baseline = model.canonical_bytes(
            model.validate_package(first, profile=self.fixture.profile())
        )

        for offset in range(1, 4):
            permuted = copy.deepcopy(first)
            for field in expected:
                permuted[field] = (
                    permuted[field][offset:] + permuted[field][:offset]
                )
            checked = model.validate_package(
                permuted, profile=self.fixture.profile()
            )
            self.assertEqual(model.canonical_bytes(checked), baseline)
            for collection, ids in expected.items():
                self.assertEqual(
                    tuple(row["id"] for row in checked[collection]),
                    ids,
                )

    def test_malformed_package_identity_and_shape_are_static(self):
        changes = (
            ("rp_id", "not an rp"),
            ("revision", 0),
            ("revision", True),
            ("domain", []),
            ("handover_scope", ""),
            ("handover_scope", "\ud800"),
            ("supersedes", {"rp_id": "RP-2026-000"}),
        )
        for field, value in changes:
            package = self.fixture.package()
            package[field] = value
            with self.subTest(field=field, value=value), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_package_set_rejects_duplicate_and_invalid_same_rp_revision_links(self):
        prior = self.fixture.package()
        current = copy.deepcopy(prior)
        current["revision"] = 2

        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_package(
                prior,
                package_set=(copy.deepcopy(prior),),
                profile=self.fixture.profile(),
            )

        current["supersedes"] = None
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_package(
                current,
                package_set=(prior,),
                profile=self.fixture.profile(),
            )

        for field in ("domain", "handover_scope"):
            changed = copy.deepcopy(current)
            changed["supersedes"] = {"rp_id": prior["rp_id"], "revision": 1}
            if field == "domain":
                changed["domain"]["id"] = "domain-other"
                changed["features"][0]["domain"]["id"] = "domain-other"
            else:
                changed["handover_scope"] = "changed-scope"
            with self.subTest(field=field), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(
                    changed,
                    package_set=(prior,),
                    profile=self.fixture.profile(),
                )

    def test_package_set_entries_are_shape_safe_before_indexing(self):
        current = self.fixture.package()
        current["revision"] = 2
        current["supersedes"] = {"rp_id": current["rp_id"], "revision": 1}
        malformed = (
            None,
            {},
            {"rp_id": "RP-2026-001", "revision": 1},
            {
                "rp_id": "RP-2026-001",
                "revision": 1,
                "domain": None,
                "handover_scope": "service-request-review",
            },
            {
                "rp_id": "RP-2026-001",
                "revision": 1,
                "domain": self.fixture.package()["domain"],
                "handover_scope": "   ",
            },
        )

        for entry in malformed:
            with self.subTest(entry=entry), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(
                    current,
                    package_set=(entry,),
                    profile=self.fixture.profile(),
                )

    def test_package_set_accepts_only_list_or_tuple_container(self):
        current = self.fixture.package()
        prior = self.fixture.package()
        current["revision"] = 2
        current["supersedes"] = {"rp_id": prior["rp_id"], "revision": 1}
        for acceptance in current["acceptance"]:
            acceptance["feature"]["rp_revision"] = 2
        for work_package in current["work_packages"]:
            work_package["subsystem"]["rp_revision"] = 2
            for edge in work_package["coverage"]:
                edge["acceptance"]["rp_revision"] = 2

        for container in ([prior], (prior,)):
            checked = model.validate_package(
                current,
                package_set=container,
                profile=self.fixture.profile(),
            )
            self.assertEqual(checked["revision"], 2)

        for malformed in (None, 1, "packages", {"prior": prior}, {1, 2}):
            with self.subTest(malformed=malformed), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(
                    current,
                    package_set=malformed,
                    profile=self.fixture.profile(),
                )

    def test_package_set_new_identity_can_supersede_changed_scope(self):
        prior = self.fixture.package()
        current = copy.deepcopy(prior)
        current["rp_id"] = "RP-2026-002"
        current["handover_scope"] = "service-request-review-and-fulfilment"
        current["supersedes"] = {"rp_id": prior["rp_id"], "revision": prior["revision"]}
        for acceptance in prior["acceptance"]:
            acceptance["feature"].update(
                rp_id=prior["rp_id"], rp_revision=prior["revision"]
            )
        for work_package in prior["work_packages"]:
            for edge in work_package["coverage"]:
                edge["acceptance"].update(
                    rp_id=prior["rp_id"], rp_revision=prior["revision"]
                )
        for acceptance in current["acceptance"]:
            acceptance["feature"].update(
                rp_id=current["rp_id"], rp_revision=current["revision"]
            )
        for work_package in current["work_packages"]:
            for edge in work_package["coverage"]:
                edge["acceptance"].update(
                    rp_id=current["rp_id"], rp_revision=current["revision"]
                )

        checked = model.validate_package(
            current,
            package_set=(prior,),
            profile=self.fixture.profile(),
        )

        self.assertEqual(checked["supersedes"], current["supersedes"])

    def test_profile_binding_must_match_exact_profile_revision(self):
        package = self.fixture.package()
        package["naming_profile"] = {"profile_id": "other", "revision": 1}

        with self.assertRaisesRegex(common.FactoryError, r"^SF2_PROFILE_REQUIRED$"):
            model.validate_package(package, profile=self.fixture.profile())

    def test_unknown_fields_are_never_ignored(self):
        cases = []
        package = self.fixture.package()
        package["unreviewed"] = True
        cases.append(package)
        package = self.fixture.package()
        package["features"][0]["display_order"] = 1
        cases.append(package)
        package = self.fixture.package()
        package["work_packages"][0]["coverage"][0]["note"] = "extra"
        cases.append(package)
        package = self.fixture.package()
        package["material_inventory"][0]["source_root"] = "C:\\private"
        cases.append(package)

        for package in cases:
            with self.subTest(keys=list(package)), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_feature_and_work_package_dimensions_are_scalar(self):
        for collection, field in (
            ("features", "domain"),
            ("work_packages", "subsystem"),
        ):
            package = self.fixture.package()
            package[collection][0][field] = [package[collection][0][field]]
            with self.subTest(collection=collection), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_source_references_require_exact_qualification(self):
        cases = []
        package = self.fixture.package()
        del package["acceptance"][0]["source_version"]
        cases.append(package)
        package = self.fixture.package()
        package["work_packages"][0]["coverage"][0]["acceptance"]["rp_id"] = (
            "RP-2026-000"
        )
        cases.append(package)
        package = self.fixture.package()
        package["features"][0]["id"] = ""
        cases.append(package)
        package = self.fixture.package()
        package["features"].append(copy.deepcopy(package["features"][0]))
        cases.append(package)

        for package in cases:
            with self.subTest(package=package), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_(PACKAGE|REFERENCE)_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_partial_qualification_is_reference_error_before_shape(self):
        for key in ("rp_id", "rp_revision"):
            package = self.fixture.package()
            reference = package["work_packages"][0]["coverage"][0]["acceptance"]
            reference.pop("rp_id")
            reference.pop("rp_revision")
            reference[key] = "RP-2026-000" if key == "rp_id" else 1

            with self.subTest(key=key), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_REFERENCE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_root_scalar_is_package_error_before_membership(self):
        for package in (None, 7, "package", []):
            with self.subTest(package=package), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_inventory_and_present_signoff_are_bounded_not_absent(self):
        for field, value in (
            ("mode", "0755"),
            ("bytes", -1),
            ("path", r"attachments\service-review.html"),
            ("path", "../service-review.html"),
            ("path", "a/" + "b" * 256),
        ):
            malformed_inventory = self.fixture.package()
            malformed_inventory["material_inventory"][0][field] = value
            with self.subTest(field=field, value=value), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(
                    malformed_inventory, profile=self.fixture.profile()
                )

        valid_long = "a" * 255 + "/" + "b" * 255
        package = self.fixture.package()
        package["material_inventory"][0]["path"] = valid_long
        self.assertEqual(
            model.validate_package(package, profile=self.fixture.profile())[
                "material_inventory"
            ][0]["path"],
            valid_long,
        )

        invalid_paths = (
            "",
            "/absolute.json",
            "//server/share.json",
            r"\\server\share.json",
            "C:/drive.json",
            "file:stream.json",
            "a/../b.json",
            "a/./b.json",
            "a//b.json",
            "a/\x00.json",
            "a/\x1f.json",
            "a/\x80.json",
            "a/" + "b" * 256,
            "a/" + "b" * 4095,
        )
        for path in invalid_paths:
            package = self.fixture.package()
            package["material_inventory"][0]["path"] = path
            with self.subTest(path=repr(path)), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

        at_limit = "/".join(["a" * 255] * 15 + ["b" * 254, "c"])
        self.assertEqual(len(at_limit.encode("utf-8")), 4096)
        package = self.fixture.package()
        package["material_inventory"][0]["path"] = at_limit
        model.validate_package(package, profile=self.fixture.profile())

        for signoff in (None, {}, {"disposition": "approved"}):
            package = self.fixture.package()
            package["business_signoff"] = signoff
            with self.subTest(signoff=signoff), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_SIGNOFF_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_inventory_rejects_prefix_and_case_collisions(self):
        for first, second in (
            ("a", "a/b"),
            ("A", "a/b"),
            ("a/B", "A"),
            ("é", "É/child"),
        ):
            package = self.fixture.package()
            template = package["material_inventory"][0]
            package["material_inventory"] = [
                {**copy.deepcopy(template), "path": first},
                {**copy.deepcopy(template), "path": second},
            ]
            with self.subTest(first=first, second=second), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_package(package, profile=self.fixture.profile())

    def test_package_strings_are_limited_only_by_total_package_bytes(self):
        package = self.fixture.package()
        package["features"][0]["id"] = "F" * 5000
        package["acceptance"][0]["feature"]["id"] = "F" * 5000

        checked = model.validate_package(package, profile=self.fixture.profile())

        self.assertEqual(checked["features"][0]["id"], "F" * 5000)

    def test_schema_files_use_only_the_bounded_evaluator_vocabulary(self):
        for name, value in (
            ("requirements-package.schema.json", self.fixture.package()),
            (
                "requirements-export.schema.json",
                {
                    "schema": "frontier-requirements-export/1.0",
                    "export_id": "caldova-requirements-r1",
                    "created_at": "2026-12-11T12:00:00Z",
                    "customer_scope": "Caldova service request review",
                    "evidence_kind": "synthetic",
                    "package": "requirements-package.json",
                    "source_root": "source",
                    "baseline_root": "baseline",
                    "profile": "profile.json",
                    "attachments": [],
                    "sharing_review": {
                        "customer_scope": "Caldova service request review",
                        "metadata_approved": {
                            "reviewer_role": "Synthetic reviewer",
                            "date": "2026-12-11T12:00:00Z",
                            "evidence": "synthetic-only",
                            "decision": "approved",
                        },
                        "artifact_approvals": {},
                    },
                },
            ),
        ):
            schema = common.decode((F / "references" / name).read_bytes())
            with self.subTest(schema=name):
                self.assertTrue(common.conforms(schema, value))

    def test_anchored_schema_patterns_reject_trailing_newline(self):
        rule = {"type": "string", "pattern": "^[0-9a-f]{64}$"}

        self.assertTrue(common.conforms(rule, "a" * 64))
        self.assertFalse(common.conforms(rule, "a" * 64 + "\n"))

    def test_schema_evaluator_rejects_non_finite_numbers_as_non_json(self):
        for value in (float("nan"), float("inf"), -float("inf")):
            with self.subTest(value=repr(value)):
                self.assertFalse(common.conforms({"type": "number"}, value))

    def test_export_schema_rejects_malformed_dynamic_approval_values(self):
        schema = common.decode(
            (F / "references" / "requirements-export.schema.json").read_bytes()
        )
        request = {
            "schema": "frontier-requirements-export/1.0",
            "export_id": "caldova-requirements-r1",
            "created_at": "2026-12-11T12:00:00Z",
            "customer_scope": "Caldova service request review",
            "evidence_kind": "synthetic",
            "package": "requirements-package.json",
            "source_root": "source",
            "baseline_root": "baseline",
            "profile": "profile.json",
            "attachments": [],
            "sharing_review": {
                "customer_scope": "Caldova service request review",
                "metadata_approved": {
                    "reviewer_role": "Synthetic reviewer",
                    "date": "2026-12-11T12:00:00Z",
                    "evidence": "synthetic-only",
                    "decision": "approved",
                },
                "artifact_approvals": {},
            },
        }
        for approvals in (
            {"other:path": None},
            {"other:path": True},
            {"other:path": {}},
            {"other:path": {"reviewer_role": "Synthetic reviewer"}},
        ):
            candidate = copy.deepcopy(request)
            candidate["sharing_review"]["artifact_approvals"] = approvals
            with self.subTest(approvals=approvals):
                self.assertFalse(common.conforms(schema, candidate))

        for missing in ("metadata_approved", "artifact_approvals"):
            candidate = copy.deepcopy(request)
            del candidate["sharing_review"][missing]
            with self.subTest(missing=missing):
                self.assertFalse(common.conforms(schema, candidate))

    def test_export_schema_limits_only_portable_path_utf8_bytes(self):
        schema = common.decode(
            (F / "references" / "requirements-export.schema.json").read_bytes()
        )
        path_rule = schema["$defs"]["path"]
        text = "x" * 5000

        self.assertTrue(common.conforms(schema["$defs"]["text"], text))
        for value in ("package.json", "profile.json", "attachments/mockup.html"):
            with self.subTest(path=value):
                self.assertTrue(common.conforms(path_rule, value, schema))
                self.assertEqual(model.validate_export_path(value), value)

        exact = "/".join(["a" * 255] * 15 + ["b" * 254, "c"])
        self.assertEqual(len(exact.encode("utf-8")), 4096)
        self.assertEqual(model.validate_export_path(exact), exact)
        for oversized in (exact + "d", "é" * 128 + "/" + "é" * 128):
            with self.subTest(oversized=oversized[:20]), self.assertRaisesRegex(
                common.FactoryError, r"^SF2_PACKAGE_INVALID$"
            ):
                model.validate_export_path(oversized)

        for path in (
            "",
            "/absolute.json",
            "//server/share.json",
            r"\\server\share.json",
            r"attachments\mockup.html",
            "C:/drive.json",
            "file:stream.json",
            "a/../b.json",
            "a/./b.json",
            "a//b.json",
            "a/\x00.json",
            "a/\x80.json",
            "\ud800",
        ):
            with self.subTest(path=repr(path)):
                if path != "\ud800":
                    self.assertFalse(common.conforms(path_rule, path, schema))
                with self.assertRaisesRegex(
                    common.FactoryError, r"^SF2_PACKAGE_INVALID$"
                ):
                    model.validate_export_path(path)

        for path in (exact, exact + "d", "é" * 128 + "/" + "é" * 128):
            with self.subTest(schema_path=path[:20]):
                if path == exact:
                    self.assertTrue(common.conforms(path_rule, path, schema))
                else:
                    self.assertTrue(common.conforms(path_rule, path, schema))
                    with self.assertRaisesRegex(
                        common.FactoryError, r"^SF2_PACKAGE_INVALID$"
                    ):
                        model.validate_export_path(path)

    def test_export_path_rejects_unicode_surrogate_as_package_invalid(self):
        with self.assertRaisesRegex(
            common.FactoryError, r"^SF2_PACKAGE_INVALID$"
        ):
            model.validate_export_path("\ud800")

    def test_export_schema_applies_path_definition_only_to_path_fields(self):
        schema = common.decode(
            (F / "references" / "requirements-export.schema.json").read_bytes()
        )

        self.assertNotIn("maxLength", schema["$defs"]["text"])
        self.assertEqual(schema["properties"]["package"], {"$ref": "#/$defs/path"})
        self.assertEqual(schema["properties"]["profile"], {"$ref": "#/$defs/path"})
        self.assertEqual(
            schema["properties"]["attachments"]["items"],
            {"$ref": "#/$defs/path"},
        )
        self.assertEqual(
            schema["properties"]["source_root"],
            {"$ref": "#/$defs/text"},
        )
        self.assertEqual(
            schema["properties"]["baseline_root"],
            {"$ref": "#/$defs/text"},
        )


if __name__ == "__main__":
    unittest.main()
