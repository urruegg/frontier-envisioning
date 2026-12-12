# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""N3 keeps the current Software Factory method separate from business agents."""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.unit._util import ROOT, load

BLUEPRINT = ROOT / "plugin/skills/frontier-blueprint"
IDENTITY = ROOT / "plugin/skills/frontier-agent-identity"
PROFILE = IDENTITY / "kit/config/naming-profile.json"


class Sf2Canon(unittest.TestCase):
    def setUp(self):
        self.canon = load(
            "plugin/skills/frontier-blueprint/scripts/canon.py",
            "sf2_canon_review",
        )
        self.naming = load(
            "plugin/skills/frontier-agent-identity/kit/scripts/naming_profile.py",
            "sf2_canon_naming_review",
        )
        self.defaults = json.loads(
            (BLUEPRINT / "templates/blueprint-defaults.json").read_text(
                encoding="utf-8",
            ),
        )
        self.profile = self.naming.validate_profile(
            json.loads(PROFILE.read_text(encoding="utf-8")),
        )

    @staticmethod
    def core_blueprint():
        return {
            "schema": "frontier-blueprint/1.0",
            "domains": [{
                "id": "D1",
                "name": "Service",
                "kind": "business",
                "orchestrator": {"id": "D1-LEAD", "name": "Service Lead"},
                "agents": [{
                    "id": "D1-A01",
                    "name": "Service Report Agent",
                }],
                "use_cases": [],
            }],
            "architecture": {},
        }

    @staticmethod
    def business_agent_ids(bp):
        ids = []
        for domain in bp.get("domains") or []:
            if not isinstance(domain, dict) or domain.get("kind") == "factory":
                continue
            orchestrator = domain.get("orchestrator")
            if isinstance(orchestrator, dict) and orchestrator.get("id"):
                ids.append(orchestrator["id"])
            ids.extend(
                agent["id"]
                for agent in domain.get("agents") or []
                if isinstance(agent, dict) and agent.get("id")
            )
        return ids

    @staticmethod
    def method_phases(bp):
        factory = bp.get("factory") or {}
        return factory.get("method", {}).get("phases") or []

    @staticmethod
    def generated_coding_assignments(bp):
        factory = bp.get("factory") or {}
        assignments = []
        journey = next(
            (
                domain
                for domain in bp.get("domains") or []
                if isinstance(domain, dict) and domain.get("kind") == "factory"
            ),
            {},
        )
        for row in journey.get("stages") or []:
            if isinstance(row, dict) and row.get("agent"):
                assignments.append(("stage", row["agent"]))
        for row in factory.get("steps") or []:
            if isinstance(row, dict) and row.get("agent"):
                assignments.append(("step", row["agent"]))
        if journey.get("orchestrator") or journey.get("agents"):
            assignments.append(("journey-team", True))
        for role in factory.get("method", {}).get("roles") or []:
            if isinstance(role, dict) and role.get("kind") == "coding-agent":
                assignment = role.get("assignment") or role.get("agent_id")
                if assignment:
                    assignments.append(("role", assignment))
        return assignments

    def seed_current_method(self, bp):
        seeded = copy.deepcopy(bp)
        self.canon.add_canon(
            seeded,
            self.defaults,
            naming_profile=self.profile,
        )
        return seeded

    def test_method_phases_do_not_create_coding_agents_or_business_domains(self):
        bp = self.core_blueprint()
        before = self.business_agent_ids(bp)

        seeded = self.seed_current_method(bp)

        self.assertEqual(self.business_agent_ids(seeded), before)
        labels = [phase["label"] for phase in self.method_phases(seeded)]
        self.assertEqual(labels, [phase["label"] for phase in self.profile["phases"]])
        self.assertEqual(len(labels), 13)
        self.assertEqual(self.generated_coding_assignments(seeded), [])

        reference = next(
            domain for domain in seeded["domains"] if domain.get("kind") == "factory"
        )
        self.assertEqual(reference["id"], seeded["factory"]["journey"])
        self.assertNotIn("orchestrator", reference)
        self.assertEqual(reference.get("agents"), [])
        self.assertEqual(
            [stage["name"] for stage in reference["stages"]],
            labels,
        )

    def test_profile_project_preserves_historical_source_ids_and_no_assignments(self):
        self.defaults["factory"]["historical_source_id"] = "SF-LEGACY-1"
        bp = self.core_blueprint()

        seeded = self.seed_current_method(bp)

        self.assertEqual(
            seeded["factory"]["historical_source_id"],
            "SF-LEGACY-1",
        )
        self.assertEqual(
            seeded["factory"]["naming_profile"],
            {
                "profile_id": self.profile["profile_id"],
                "revision": self.profile["revision"],
            },
        )
        self.assertEqual(
            seeded["factory"]["method"]["roles"],
            self.profile["roles"],
        )
        self.assertEqual(self.generated_coding_assignments(seeded), [])
        self.assertNotIn("Agent Factory", json.dumps(seeded["factory"]))

    def test_seed_cli_projects_the_explicit_current_profile(self):
        context = (
            ROOT
            / "plugin/skills/frontier-context-discovery/examples/caldova-context.json"
        )
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "blueprint.json"
            result = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(BLUEPRINT / "scripts/seed_blueprint.py"),
                    "--context",
                    str(context),
                    "--out",
                    str(output),
                    "--naming-profile",
                    str(PROFILE),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=120,
            )

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            seeded = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(
            [
                phase["label"]
                for phase in seeded["factory"]["method"]["phases"]
            ],
            [phase["label"] for phase in self.profile["phases"]],
        )
        self.assertEqual(self.generated_coding_assignments(seeded), [])
        self.assertFalse(
            any(
                domain.get("id", "").startswith("D")
                and domain.get("kind") != "factory"
                and domain.get("id") == seeded["factory"]["journey"]
                for domain in seeded["domains"]
            ),
        )

    def test_default_seed_preserves_detailed_historical_reference_stages(self):
        bp = self.core_blueprint()

        added = self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
        )

        reference = next(
            domain for domain in bp["domains"] if domain.get("kind") == "factory"
        )
        self.assertIn(f"factory journey {reference['id']}", added)
        self.assertGreater(len(reference["stages"]), 0)
        self.assertEqual(
            reference["stages"],
            self.defaults["factory"]["journey"]["stages"],
        )
        self.assertNotIn("method", bp["factory"])
        self.assertEqual(bp["factory"].get("roles"), [])
        self.assertEqual(bp["factory"].get("phases"), [])

    def test_existing_factory_block_creates_its_missing_referenced_domain(self):
        bp = self.core_blueprint()
        bp["factory"] = {
            "journey": "D-HIST",
            "title": "Authored factory method",
            "controls": ["Authored control"],
        }

        added = self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        self.assertIn("factory domain D-HIST", added)
        reference = self.canon.factory_domain(bp)
        self.assertEqual(reference["id"], "D-HIST")
        self.assertEqual(bp["factory"]["journey"], reference["id"])
        self.assertEqual(bp["factory"]["title"], "Authored factory method")
        self.assertEqual(bp["factory"]["controls"], ["Authored control"])
        self.assertTrue(bp["factory"]["lifecycle"])
        self.assertEqual(
            bp["factory"]["naming_profile"],
            {
                "profile_id": self.profile["profile_id"],
                "revision": self.profile["revision"],
            },
        )
        self.assertEqual(
            [row["label"] for row in bp["factory"]["method"]["phases"]],
            [row["label"] for row in self.profile["phases"]],
        )

    def test_existing_factory_domain_creates_block_and_preserves_authored_lane(self):
        bp = self.core_blueprint()
        bp["domains"].append({
            "id": "D-REFERENCE",
            "kind": "factory",
            "name": "Authored reference lane",
            "stages": [{"name": "Historical step", "happens": "Retained"}],
            "agents": [{"id": "H-A01", "name": "Historical actor"}],
        })
        authored = copy.deepcopy(bp["domains"][-1])

        added = self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        self.assertIn("factory block D-REFERENCE", added)
        self.assertEqual(bp["factory"]["journey"], "D-REFERENCE")
        self.assertEqual(bp["domains"][-1], authored)
        self.assertEqual(
            [row["label"] for row in bp["factory"]["method"]["phases"]],
            [row["label"] for row in self.profile["phases"]],
        )
        self.assertEqual(
            bp["domains"][-1]["agents"],
            [{"id": "H-A01", "name": "Historical actor"}],
        )

    def test_existing_pair_fills_only_missing_profile_fields_and_rebinds_domain(self):
        bp = self.core_blueprint()
        domain = {
            "id": "D7",
            "kind": "factory",
            "name": "Retained lane",
            "stages": [{"name": "Authored stage"}],
            "agents": [],
        }
        bp["domains"].append(domain)
        bp["factory"] = {
            "journey": "D-MISSING",
            "title": "Retained title",
            "method": {
                "roles": [{"id": "reviewer", "label": "Authored", "kind": "checker"}],
            },
        }

        added = self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        self.assertIn("factory reference D7", added)
        self.assertEqual(bp["factory"]["journey"], "D7")
        self.assertEqual(bp["factory"]["title"], "Retained title")
        self.assertEqual(bp["domains"][-1], domain)
        self.assertEqual(
            bp["factory"]["method"]["roles"],
            [{"id": "reviewer", "label": "Authored", "kind": "checker"}],
        )
        self.assertEqual(
            bp["factory"]["method"]["phases"],
            self.profile["phases"],
        )

    def test_idless_factory_domain_rebinds_colliding_block_id_to_fresh_id(self):
        bp = self.core_blueprint()
        business = copy.deepcopy(bp["domains"][0])
        reference = {
            "kind": "factory",
            "name": "Retained reference lane",
            "stages": [{"name": "Retained stage"}],
            "agents": [],
        }
        bp["domains"].append(reference)
        bp["factory"] = {
            "journey": "D1",
            "title": "Retained method block",
        }

        added = self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        self.assertEqual(bp["domains"][0], business)
        reference = self.canon.factory_domain(bp)
        self.assertNotEqual(reference["id"], "D1")
        self.assertEqual(bp["factory"]["journey"], reference["id"])
        self.assertIn(f"factory reference {reference['id']}", added)
        self.assertEqual(reference["name"], "Retained reference lane")
        self.assertEqual(reference["stages"], [{"name": "Retained stage"}])

    def test_existing_factory_id_collision_rebinds_without_overwriting_business(self):
        bp = self.core_blueprint()
        business = copy.deepcopy(bp["domains"][0])
        reference = {
            "id": "D1",
            "kind": "factory",
            "name": "Retained factory identity",
            "stages": [{"name": "Retained stage"}],
            "agents": [],
        }
        bp["domains"].append(reference)
        bp["factory"] = {
            "journey": "D1",
            "title": "Retained method block",
        }

        added = self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        self.assertEqual(bp["domains"][0], business)
        reference = self.canon.factory_domain(bp)
        self.assertNotEqual(reference["id"], "D1")
        self.assertEqual(bp["factory"]["journey"], reference["id"])
        self.assertIn(f"factory reference {reference['id']}", added)
        self.assertEqual(reference["name"], "Retained factory identity")
        self.assertEqual(reference["stages"], [{"name": "Retained stage"}])

    def test_factory_collision_rekeys_dependent_ids_only_inside_reference_lane(self):
        bp = self.core_blueprint()
        bp["meta"] = {"customer": "Caldova Industrial AG"}
        bp["domains"][0]["agents"][0]["references"] = ["D1-A01"]
        business = copy.deepcopy(bp["domains"][0])
        reference = {
            "id": "D1",
            "kind": "factory",
            "name": "Legacy factory lane",
            "orchestrator": {
                "id": "D1-LEAD",
                "name": "Legacy Lead",
                "owner": "D1-A01",
            },
            "agents": [{
                "id": "D1-A01",
                "name": "Legacy Specialist",
                "source_agent": "D1-A01",
                "refs": ["D1-LEAD"],
            }],
            "stages": [],
        }
        bp["domains"].append(reference)
        bp["factory"] = {
            "journey": "D1",
            "roles": [
                {"id": "D1-LEAD", "decides": "D1-A01"},
            ],
            "id_map": {"D1-HIST": "D1-HIST"},
        }

        self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        self.assertEqual(bp["domains"][0]["id"], "D1")
        self.assertEqual(bp["domains"][0]["agents"][0]["references"], ["D1-A01"])
        factory = self.canon.factory_domain(bp)
        self.assertNotEqual(factory["id"], "D1")
        self.assertEqual(factory["orchestrator"]["id"], f"{factory['id']}-LEAD")
        self.assertEqual(factory["agents"][0]["id"], f"{factory['id']}-A01")
        self.assertEqual(
            factory["orchestrator"]["owner"],
            f"{factory['id']}-A01",
        )
        self.assertEqual(
            factory["agents"][0]["refs"],
            [f"{factory['id']}-LEAD"],
        )
        self.assertEqual(
            bp["factory"]["roles"][0],
            {
                "id": f"{factory['id']}-LEAD",
                "decides": f"{factory['id']}-A01",
            },
        )
        self.assertEqual(
            bp["factory"]["id_map"],
            {
                "D1-HIST": "D1-HIST",
                "D1": factory["id"],
                "D1-LEAD": f"{factory['id']}-LEAD",
                "D1-A01": f"{factory['id']}-A01",
            },
        )
        ids = [
            row.get("id")
            for domain in bp["domains"]
            for row in [domain.get("orchestrator")] + list(domain.get("agents") or [])
            if isinstance(row, dict) and row.get("id")
        ]
        self.assertEqual(len(ids), len(set(ids)))
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "blueprint.json"
            normalized = root / "normalized.json"
            source.write_text(json.dumps(bp), encoding="utf-8")
            built = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(BLUEPRINT / "scripts/build_blueprint.py"),
                    "--data",
                    str(source),
                    "--out",
                    str(root / "blueprint.html"),
                    "--save-normalized",
                    str(normalized),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=120,
            )
            self.assertEqual(built.returncode, 0, built.stdout + built.stderr)
            result = json.loads(normalized.read_text(encoding="utf-8"))
        normalized_ids = [
            row.get("id")
            for domain in result["domains"]
            for row in [domain.get("orchestrator")] + list(domain.get("agents") or [])
            if isinstance(row, dict) and row.get("id")
        ]
        self.assertEqual(len(normalized_ids), len(set(normalized_ids)))

    def test_nonprefixed_factory_agent_collision_gets_stable_fresh_id(self):
        bp = self.core_blueprint()
        bp["domains"][0]["agents"][0]["id"] = "LEGACY-A"
        business = copy.deepcopy(bp["domains"][0])
        reference = {
            "id": "D-FACTORY",
            "kind": "factory",
            "name": "Legacy factory lane",
            "orchestrator": {"id": "LEGACY-LEAD", "name": "Legacy Lead"},
            "agents": [{
                "id": "LEGACY-A",
                "name": "Legacy Specialist",
                "refs": ["LEGACY-A"],
            }],
            "stages": [],
        }
        bp["domains"].append(reference)
        bp["factory"] = {
            "journey": "D-FACTORY",
            "roles": [{"id": "LEGACY-LEAD", "decides": "LEGACY-A"}],
        }

        self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        self.assertEqual(bp["domains"][0], business)
        factory = self.canon.factory_domain(bp)
        self.assertEqual(factory["id"], "D-FACTORY")
        self.assertEqual(factory["agents"][0]["id"], "D-FACTORY-A01")
        self.assertEqual(factory["agents"][0]["refs"], ["D-FACTORY-A01"])
        self.assertEqual(
            bp["factory"]["roles"][0]["decides"],
            "D-FACTORY-A01",
        )
        self.assertEqual(
            bp["factory"]["id_map"],
            {
                "LEGACY-A": "D-FACTORY-A01",
            },
        )
        ids = [
            row.get("id")
            for domain in bp["domains"]
            for row in [domain.get("orchestrator")] + list(domain.get("agents") or [])
            if isinstance(row, dict) and row.get("id")
        ]
        self.assertEqual(len(ids), len(set(ids)))

    def test_duplicate_factory_agent_ids_are_distinct_and_refs_use_first(self):
        bp = self.core_blueprint()
        reference = {
            "id": "D1",
            "kind": "factory",
            "name": "Duplicate legacy lane",
            "agents": [
                {"id": "D1-A01", "name": "First legacy agent"},
                {
                    "id": "D1-A01",
                    "name": "Second legacy agent",
                    "refs": ["D1-A01"],
                },
            ],
            "stages": [],
        }
        bp["domains"].append(reference)
        bp["factory"] = {
            "journey": "D1",
            "roles": [{"id": "D1-A01", "decides": "D1-A01"}],
        }

        self.canon.add_canon(
            bp,
            self.defaults,
            parts=("factory",),
            naming_profile=self.profile,
        )

        factory = self.canon.factory_domain(bp)
        self.assertNotEqual(factory["id"], "D1")
        ids = [agent["id"] for agent in factory["agents"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(factory["agents"][1]["refs"], [ids[0]])
        self.assertEqual(bp["factory"]["roles"][0]["id"], ids[0])
        self.assertEqual(bp["factory"]["roles"][0]["decides"], ids[0])
        self.assertEqual(bp["factory"]["id_map"]["D1-A01"], ids[0])
        all_ids = [
            row.get("id")
            for domain in bp["domains"]
            for row in [domain.get("orchestrator")] + list(domain.get("agents") or [])
            if isinstance(row, dict) and row.get("id")
        ]
        self.assertEqual(len(all_ids), len(set(all_ids)))

    def test_conflicting_existing_profile_binding_is_rejected_atomically(self):
        bp = self.core_blueprint()
        bp["domains"].append({
            "id": "D7",
            "kind": "factory",
            "name": "Factory reference",
            "stages": [],
            "agents": [],
        })
        bp["factory"] = {
            "journey": "D7",
            "naming_profile": {"profile_id": "other-profile", "revision": 9},
        }
        before = copy.deepcopy(bp)

        with self.assertRaisesRegex(ValueError, "binding conflict"):
            self.canon.add_canon(
                bp,
                self.defaults,
                parts=("factory",),
                naming_profile=self.profile,
            )

        self.assertEqual(bp, before)

    def test_absent_optional_profile_keeps_non_factory_canon_functional(self):
        bp = self.core_blueprint()

        added = self.canon.add_canon(
            bp,
            self.defaults,
            parts=("risks",),
        )

        self.assertTrue(added)
        self.assertNotIn("factory", bp)
        self.assertEqual(
            self.business_agent_ids(bp),
            ["D1-LEAD", "D1-A01"],
        )

    def test_malformed_optional_profile_fails_only_requested_factory_method(self):
        malformed = copy.deepcopy(self.profile)
        malformed["phases"] = malformed["phases"][:-1]
        with self.assertRaisesRegex(ValueError, "thirteen C0 phases"):
            self.canon.add_canon(
                self.core_blueprint(),
                self.defaults,
                parts=("factory",),
                naming_profile=malformed,
            )

        bp = self.core_blueprint()
        self.canon.add_canon(
            bp,
            self.defaults,
            parts=("risks",),
            naming_profile=malformed,
        )
        self.assertTrue(bp["risks"]["items"])


if __name__ == "__main__":
    unittest.main()
