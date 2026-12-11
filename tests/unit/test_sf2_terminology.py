# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""N2 terminology checks stay scoped to generated text."""
from __future__ import annotations

import copy
import importlib
import json
import sys
import unittest

from tests.unit._util import ROOT, load

IDENTITY = ROOT / "plugin/skills/frontier-agent-identity"
FACTORY = ROOT / "plugin/skills/frontier-software-factory"
PROFILE = IDENTITY / "kit/config/naming-profile.json"


class Sf2Terminology(unittest.TestCase):
    def setUp(self):
        self.naming = load(
            "plugin/skills/frontier-agent-identity/kit/scripts/naming_profile.py",
            "sf2_terminology_naming",
        )
        self.profile = json.loads(PROFILE.read_text(encoding="utf-8"))
        self.avoid = self.profile["terminology"][0]["avoid"][1]
        self.document = {
            "schema": "frontier-requirements-package/1.0",
            "sources": [
                {
                    "id": "SRC-CAL-1",
                    "legacy_id": self.avoid,
                    "source": "caldova-source",
                    "source_version": self.avoid,
                }
            ],
            "provenance": {"original_text": self.avoid},
            "history": [{"text": self.avoid, "attribution": "Historical source"}],
            "licence": {"text": self.avoid},
            "evidence": [{"quote": self.avoid, "attribution": "Caldova workshop"}],
            "product": {"name": self.avoid},
            "goals": [{"text": self.avoid}],
        }

    def test_generated_text_is_reported_without_restricted_payload_values(self):
        findings = self.naming.check_generated_text(self.document, self.profile)

        self.assertEqual(
            findings,
            [
                {
                    "path": "$.goals[0].text",
                    "preferred": "Software Factory",
                    "applies_to": "generated-text",
                }
            ],
        )
        self.assertNotIn(self.avoid, repr(findings))

    def test_exempt_schema_paths_do_not_clear_adjacent_generated_text(self):
        document = copy.deepcopy(self.document)
        del document["goals"]
        self.assertEqual(self.naming.check_generated_text(document, self.profile), [])

        document["goals"] = [{"text": self.avoid}, {"name": self.avoid}]
        self.assertEqual(
            [row["path"] for row in self.naming.check_generated_text(document, self.profile)],
            ["$.goals[0].text"],
        )

    def test_unattributed_quotation_is_generated_text_not_an_exemption(self):
        document = copy.deepcopy(self.document)
        document["evidence"] = [{"quote": self.avoid}]

        self.assertEqual(
            [row["path"] for row in self.naming.check_generated_text(document, self.profile)],
            ["$.evidence[0].quote", "$.goals[0].text"],
        )

    def test_blank_attribution_and_bypass_flags_are_not_exemptions(self):
        document = copy.deepcopy(self.document)
        document["evidence"] = [{"quote": self.avoid, "attribution": "  "}]
        document["naming_exempt"] = True

        self.assertEqual(
            [row["path"] for row in self.naming.check_generated_text(document, self.profile)],
            ["$.evidence[0].quote", "$.goals[0].text"],
        )

    def test_customer_mode_blocks_with_only_static_code(self):
        with self.assertRaisesRegex(ValueError, r"^SF2_NAMING_INVALID$") as raised:
            self.naming.check_generated_text(
                self.document,
                self.profile,
                mode="customer",
            )

        self.assertNotIn(self.avoid, str(raised.exception))

    def test_customer_keyword_alias_uses_the_same_static_refusal(self):
        with self.assertRaisesRegex(ValueError, r"^SF2_NAMING_INVALID$"):
            self.naming.check_generated_text(
                self.document,
                self.profile,
                customer=True,
            )

    def test_factory_and_requirements_projections_apply_supplied_profile(self):
        sys.path.insert(0, str(FACTORY / "scripts"))
        self.addCleanup(lambda: sys.path.remove(str(FACTORY / "scripts")))
        projection = importlib.import_module("factory_projection")
        requirements = importlib.import_module("requirements_projection")

        generated = {"goals": [{"text": self.avoid}]}
        self.assertEqual(
            projection.check_generated_terminology(generated, self.profile),
            self.naming.check_generated_text(generated, self.profile),
        )
        with self.assertRaisesRegex(ValueError, r"^SF2_NAMING_INVALID$"):
            projection.check_generated_terminology(
                generated,
                self.profile,
                customer=True,
            )

        package = importlib.import_module("tests.sf2_fixture").Fixture().package()
        package["goals"] = [{"text": self.avoid}]
        with self.assertRaisesRegex(ValueError, r"^SF2_NAMING_INVALID$"):
            requirements.markdown(package, profile=self.profile)


if __name__ == "__main__":
    unittest.main()
