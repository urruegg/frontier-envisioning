# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""UX1 model contract: authored identity, typed data and new drafts, not consent."""
import copy
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.unit._util import ROOT, load

SCRIPT = "plugin/skills/frontier-user-experience/scripts/user_experience_lib.py"
SURFACES = ("m365-copilot", "teams", "react-control-plane", "ios-native")
UX_SCRIPTS = "plugin/skills/frontier-user-experience/scripts"


def fixtures():
    """Paired, self-contained records; public children also have private ancestry."""
    blueprint = {
        "meta": {"id": "synthetic-blueprint", "audience": "internal"},
        "domains": [{
            "id": "D1", "src": ["E1"],
            "personas": [{
                "role": "Procurement lead", "goal": "Review requests",
                "pain": "Missing context", "help": "A sourced brief", "src": ["E2"],
            }, {
                "role": "Requester", "goal": "Find the channel",
                "pain": "Unclear routing", "help": "A clear recommendation", "src": ["E1"],
            }],
            "orchestrator": {"id": "AG1", "name": "Lead", "src": ["E1"]},
            "agents": [{"id": "AG2", "name": "Research", "src": ["E1"]}],
            "use_cases": [{"id": "UC1", "domain": "D1", "src": ["E1"]}],
        }, {
            "id": "D2", "personas": [], "agents": [],
            "use_cases": [{"id": "UC2", "domain": "D2", "src": ["E1"]}],
        }],
        "evidence": [
            {"id": "E1", "title": "Synthetic public source", "visibility": "customer"},
            {"id": "E2", "title": "Synthetic private parent", "visibility": "internal"},
        ],
    }
    model = {
        "schema": "frontier-user-experience/1.0",
        "meta": {
            "blueprint_id": "synthetic-blueprint", "title": "Synthetic UX",
            "version": "0.1", "audience": "internal",
        },
        "roles": [{
            "id": "UXR-1", "label": "Review lead",
            "persona_bindings": [{"journey_id": "D1", "persona_role": "Procurement lead"}],
            "src": ["E1"], "provenance": "evidence", "gaps": [],
        }],
        "scenarios": [{
            "id": "UXS-1", "role_id": "UXR-1", "journey_id": "D1",
            "use_case_ids": ["UC1"], "agent_ids": ["AG1"], "title": "Review a request",
            "goal": "Understand the proposed channel",
            "recommendation": {"summary": "Review the brief", "why": "Context first", "src": ["E1"]},
            "actions": [{
                "id": "inspect", "label": "Inspect the brief", "kind": "inspect",
                "description": "Review supporting context", "agent_id": "AG1",
                "permission_requirements": ["Integration read scope requires owner review"],
                "requires_confirmation": False, "primary": True, "src": ["E1"],
                "proposed_tool": "A possible future brief reader; not executable",
            }],
            "src": ["E1"], "provenance": "evidence", "gaps": [],
        }],
        "surface_recommendations": [{
            "id": f"UXF-{index}", "scenario_id": "UXS-1", "surface": surface,
            "rationale": "Synthetic selected preview fixture", "decision": "selected",
            "src": ["E1"], "provenance": "evidence", "gaps": [],
        } for index, surface in enumerate(SURFACES)],
        "host_profiles": [{
            "surface": surface,
            "support": ("documented", "preview", "design-target", "design-target")[index],
            "checked_on": "2026-12-03",
            "sources": [{"title": "Synthetic guidance", "url": "https://example.org/guidance"}],
            "limitations": ["Offline concept; no tenant verification"],
        } for index, surface in enumerate(SURFACES)],
    }
    return blueprint, model


def customer_fixtures():
    """Keep a public scenario beside a public-looking child of an internal persona."""
    bp, model = fixtures()
    bp["domains"][0]["personas"][0]["role"] = "PRIVATE-PERSONA-SENTINEL"
    bp["evidence"][1]["title"] = "PRIVATE-SOURCE-SENTINEL"
    bp["evidence"][1]["url"] = "C:\\private\\PRIVATE-PATH-SENTINEL.txt"
    role = model["roles"][0]
    role["persona_bindings"][0]["persona_role"] = "PRIVATE-PERSONA-SENTINEL"
    role["label"] = "PRIVATE-ROLE-SENTINEL"
    scenario = model["scenarios"][0]
    scenario["title"] = "PRIVATE-CHILD-SENTINEL"
    scenario["recommendation"]["summary"] = "PRIVATE-RECOMMENDATION-SENTINEL"
    scenario["actions"][0]["description"] = "PRIVATE-ACTION-SENTINEL"
    public_role = copy.deepcopy(role)
    public_role.update(id="UXR-public", label="Requester")
    public_role["persona_bindings"][0]["persona_role"] = "Requester"
    public_scenario = copy.deepcopy(scenario)
    public_scenario.update(
        id="UXS-public", role_id="UXR-public", title="Find the right channel",
        provenance="hypothesis", gaps=["Confirm the public workflow with its owner"],
    )
    public_scenario["recommendation"]["summary"] = "Review the public brief"
    public_scenario["actions"][0]["description"] = "Inspect public context"
    model["roles"].append(public_role)
    model["scenarios"].append(public_scenario)
    model["surface_recommendations"] += [
        dict(row, id=row["id"] + "-public", scenario_id="UXS-public")
        for row in model["surface_recommendations"][:]
    ]
    return bp, model


class UserExperience(unittest.TestCase):
    def setUp(self):
        self.ux = load(SCRIPT)
        self.blueprint, self.model = fixtures()

    def test_binding_is_exact_unique_and_never_positional(self):
        original = copy.deepcopy(self.model)
        result = self.ux.normalise(self.model, self.blueprint, publish=True)
        self.assertEqual(self.model, original)
        self.assertEqual(result["roles"][0]["id"], "UXR-1")
        for mutation in ("renamed", "duplicate", "case", "wrong journey"):
            with self.subTest(mutation=mutation):
                bp = copy.deepcopy(self.blueprint)
                personas = bp["domains"][0]["personas"]
                if mutation == "renamed":
                    personas[0]["role"] = "Renamed role"
                elif mutation == "duplicate":
                    personas.append(copy.deepcopy(personas[0]))
                elif mutation == "case":
                    personas[0]["role"] = "procurement lead"
                else:
                    bp["domains"][1]["personas"].append(personas.pop(0))
                with self.assertRaisesRegex(self.ux.UXError, "persona binding"):
                    self.ux.normalise(self.model, bp, publish=True)
        bp = copy.deepcopy(self.blueprint)
        bp["domains"][0]["personas"].reverse()
        self.assertEqual(self.ux.normalise(self.model, bp, publish=True), result)
        bp["domains"][0]["personas"][1]["role"] = "Renamed role"
        changed = copy.deepcopy(self.model)
        changed["roles"][0]["persona_bindings"][0]["persona_role"] = "Renamed role"
        self.assertEqual(self.ux.normalise(changed, bp, publish=True)["roles"][0]["id"], "UXR-1")

    def test_selected_surfaces_and_actions_are_validated_without_input_mutation(self):
        before = copy.deepcopy((self.model, self.blueprint))
        result = self.ux.normalise(self.model, self.blueprint, publish=True)
        self.assertEqual((self.model, self.blueprint), before)
        self.assertEqual(result, self.model)
        result["scenarios"][0]["actions"][0]["permission_requirements"].append("Detached")
        self.assertEqual((self.model, self.blueprint), before)

        def mutate(model, case):
            scenario = model["scenarios"][0]
            action = scenario["actions"][0]
            if case == "wrong blueprint":
                model["meta"]["blueprint_id"] = "another"
            elif case == "duplicate UX ID":
                model["roles"].append(copy.deepcopy(model["roles"][0]))
            elif case == "cross-journey use case":
                scenario["use_case_ids"] = ["UC2"]
            elif case == "unknown agent":
                scenario["agent_ids"] = ["unknown"]
            elif case == "unknown evidence":
                action["src"] = ["missing"]
            elif case == "invalid decision":
                model["surface_recommendations"][0]["decision"] = "approved"
            elif case == "change without confirmation":
                action["kind"] = "propose-change"
            elif case == "three primary chat actions":
                scenario["actions"] += [dict(action, id=f"extra-{i}") for i in range(2)]
            elif case == "action agent outside scenario":
                action["agent_id"] = "AG2"
            elif case == "duplicate action":
                scenario["actions"].append(copy.deepcopy(action))
            elif case == "duplicate pair":
                model["surface_recommendations"].append(
                    dict(model["surface_recommendations"][0], id="different"))
            elif case == "missing evidence":
                model["roles"][0]["src"] = []
            elif case == "hypothesis without gaps":
                scenario["provenance"] = "hypothesis"
            elif case == "unselected":
                for selection in model["surface_recommendations"]:
                    selection["decision"] = "proposed"

        cases = (
            "wrong blueprint", "duplicate UX ID", "cross-journey use case", "unknown agent",
            "unknown evidence", "invalid decision", "change without confirmation",
            "three primary chat actions", "action agent outside scenario", "duplicate action",
            "duplicate pair", "missing evidence", "hypothesis without gaps", "unselected",
        )
        for case in cases:
            with self.subTest(case=case):
                model = copy.deepcopy(self.model)
                mutate(model, case)
                snapshot = copy.deepcopy(model)
                with self.assertRaises(self.ux.UXError):
                    self.ux.normalise(model, self.blueprint, publish=True)
                self.assertEqual(model, snapshot)
        model = copy.deepcopy(self.model)
        model["scenarios"][0]["actions"][0].update(kind="propose-change", requires_confirmation=True)
        self.ux.normalise(model, self.blueprint, publish=True)
        for selection in model["surface_recommendations"]:
            if selection["surface"] in SURFACES[:2]:
                selection["decision"] = "declined"
        action = model["scenarios"][0]["actions"][0]
        model["scenarios"][0]["actions"] += [dict(action, id=f"app-{i}") for i in range(2)]
        self.ux.normalise(model, self.blueprint, publish=True)

    def test_typed_shapes_enums_dates_sources_and_no_executable_action_fields(self):
        mutations = [
            (("schema",), "other"), (("roles",), {}), (("meta", "audience"), "public"),
            (("roles", 0, "id"), 1), (("roles", 0, "label"), ""),
            (("roles", 0, "persona_bindings"), []),
            (("scenarios", 0, "role_id"), "missing"),
            (("scenarios", 0, "journey_id"), "D2"),
            (("scenarios", 0, "use_case_ids"), ["missing"]),
            (("scenarios", 0, "agent_ids"), ["AG1", "AG1"]),
            (("scenarios", 0, "recommendation", "src"), ["missing"]),
            (("scenarios", 0, "actions", 0, "kind"), "execute"),
            (("scenarios", 0, "actions", 0, "requires_confirmation"), "false"),
            (("scenarios", 0, "actions", 0, "primary"), 1),
            (("scenarios", 0, "actions", 0, "permission_requirements"), [True]),
            (("scenarios", 0, "actions", 0, "url"), "https://example.org/invoke"),
            (("scenarios", 0, "actions", 0, "expression"), "run()"),
            (("scenarios", 0, "actions", 0, "proposed_tool"), {"command": "run"}),
            (("scenarios", 0, "actions", 0, "description"), "<button>Run</button>"),
            (("meta", "private_payload"), "withhold"),
            (("roles", 0, "private_payload"), "withhold"),
            (("roles", 0, "persona_bindings", 0, "private_payload"), "withhold"),
            (("scenarios", 0, "private_payload"), "withhold"),
            (("scenarios", 0, "recommendation", "private_payload"), "withhold"),
            (("surface_recommendations", 0, "private_payload"), "withhold"),
            (("host_profiles", 0, "private_payload"), "withhold"),
            (("host_profiles", 0, "sources", 0, "private_payload"), "withhold"),
            (("surface_recommendations", 0, "surface"), "web"),
            (("host_profiles", 0, "support"), "tenant-tested"),
            (("host_profiles", 0, "checked_on"), "2026-02-30"),
            (("host_profiles", 0, "checked_on"), "20261203"),
            (("host_profiles", 0, "sources", 0, "url"), "http://example.org"),
            (("host_profiles", 0, "sources", 0, "url"), "https://user:secret@example.org"),
            (("host_profiles", 0, "sources", 0, "url"), "https://@example.org"),
            (("host_profiles", 0, "sources", 0, "url"), "https://example.org:invalid"),
        ]
        for path, value in mutations:
            with self.subTest(path=path, value=value):
                model = copy.deepcopy(self.model)
                target = model
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = value
                with self.assertRaises(self.ux.UXError):
                    self.ux.normalise(model, self.blueprint, publish=True)
        for value in (None, [], "model", True):
            with self.subTest(top_level=value):
                with self.assertRaises(self.ux.UXError):
                    self.ux.normalise(value, self.blueprint, publish=True)
                with self.assertRaises(self.ux.UXError):
                    self.ux.normalise(self.model, value, publish=True)
        for value in ("false", 0, None):
            with self.subTest(publish=value):
                with self.assertRaises(self.ux.UXError):
                    self.ux.normalise(self.model, self.blueprint, publish=value)
        for collection in ("evidence", "domains"):
            bp = copy.deepcopy(self.blueprint)
            bp[collection].append(copy.deepcopy(bp[collection][0]))
            with self.subTest(duplicate_index=collection), self.assertRaises(self.ux.UXError):
                self.ux.normalise(self.model, bp, publish=True)

    def test_malformed_blueprint_references_and_seed_fields_raise_uxerror(self):
        for mutation in ("use-case journey type", "seed source type", "seed goal type"):
            with self.subTest(mutation=mutation):
                bp = copy.deepcopy(self.blueprint)
                if mutation == "use-case journey type":
                    bp["use_cases"] = [{"id": "UC3", "domain": []}]
                elif mutation == "seed source type":
                    bp["domains"][0]["personas"][0]["src"] = False
                else:
                    bp["domains"][0]["personas"][0]["goal"] = 0
                with self.assertRaises(self.ux.UXError):
                    self.ux.seed_draft(bp)

    def test_incomplete_draft_requires_named_gaps_not_silent_missing_scope(self):
        self.model["scenarios"][0].update(use_case_ids=[], agent_ids=[], actions=[])
        for selection in self.model["surface_recommendations"]:
            selection["decision"] = "proposed"
        with self.assertRaisesRegex(self.ux.UXError, "gaps"):
            self.ux.normalise(self.model, self.blueprint, publish=False)
        self.model["scenarios"][0].update(provenance="hypothesis", gaps=["Confirm scope and participating agents"])
        self.ux.normalise(self.model, self.blueprint, publish=False)

    def test_seed_is_new_deterministic_draft_not_implicit_merge(self):
        self.blueprint["user_experience"] = self.model
        before = copy.deepcopy(self.blueprint)
        draft = self.ux.seed_draft(self.blueprint)
        self.assertEqual(draft, self.ux.seed_draft(self.blueprint))
        self.assertEqual(self.blueprint, before)
        self.assertNotEqual(draft["roles"][0]["id"], "UXR-1")
        self.assertEqual({r["label"] for r in draft["roles"]}, {"Procurement lead", "Requester"})
        self.assertTrue(draft["scenarios"])
        self.assertIn("Review requests", {s["goal"] for s in draft["scenarios"]})
        self.assertTrue(all(not s["actions"] and s["gaps"] for s in draft["scenarios"]))
        self.assertFalse(any(s["decision"] == "selected" for s in draft["surface_recommendations"]))
        self.ux.normalise(draft, self.blueprint, publish=False)
        with self.assertRaises(self.ux.UXError):
            self.ux.normalise(draft, self.blueprint, publish=True)
        bp = copy.deepcopy(self.blueprint)
        bp.pop("user_experience")
        bp["domains"][0]["personas"].reverse()
        self.assertEqual(self.ux.seed_draft(bp), draft)
        bp["domains"][0]["personas"] = []
        empty = self.ux.seed_draft(bp)
        self.assertEqual(empty["roles"], [])
        self.assertEqual(empty["scenarios"], [])
        self.assertTrue(empty["meta"]["gaps"])
        self.ux.normalise(empty, bp, publish=False)
        bp, _ = fixtures()
        for persona in bp["domains"][0]["personas"]:
            persona.pop("src")
        self.assertEqual(self.ux.seed_draft(bp)["scenarios"], [])

    def test_curated_example_uses_actual_normalised_ids(self):
        bp = json.loads((ROOT / "plugin/skills/frontier-blueprint/examples/caldova-blueprint.json")
                        .read_text(encoding="utf-8"))
        builder = load("plugin/skills/frontier-blueprint/scripts/build_blueprint.py")
        bp = builder.normalise(bp, builder.Report())
        model = json.loads((ROOT / "plugin/skills/frontier-user-experience/examples/"
                           "caldova-user-experience.json").read_text(encoding="utf-8"))
        result = self.ux.normalise(model, bp, publish=True)
        self.assertEqual(len(result["scenarios"]), 2)
        self.assertEqual({r["surface"] for r in result["surface_recommendations"]
                          if r["decision"] == "selected"}, set(SURFACES))
        self.assertEqual({s["provenance"] for s in result["scenarios"]}, {"evidence", "hypothesis"})

    def projection(self):
        path = ROOT / UX_SCRIPTS / "user_experience_projection.py"
        self.assertTrue(path.is_file(), "Task 2 customer projection is not implemented")
        with mock.patch.object(sys, "path", [str(path.parent), *sys.path]):
            return load(str(path)).project_customer

    def test_public_child_cannot_recover_private_role_or_persona_ancestry(self):
        project = self.projection()
        builder = load("plugin/skills/frontier-blueprint/scripts/build_blueprint.py")
        cases = (
            "persona", "role source", "scenario source", "recommendation source",
            "selection source", "domain internal", "domain visibility", "persona internal",
            "agent visibility", "use case internal", "cross-linked private agent",
            "unknown original source", "public source with private parent",
            "public source with unknown parent", "source cycle", "mixed public/private sources",
        )
        for case in cases:
            with self.subTest(case=case):
                bp, model = fixtures()
                domain = bp["domains"][0]
                if case != "persona":
                    domain["personas"][0]["src"] = ["E1"]
                if case == "role source":
                    model["roles"][0]["src"] = ["E2"]
                elif case == "scenario source":
                    model["scenarios"][0]["src"] = ["E2"]
                elif case == "recommendation source":
                    model["scenarios"][0]["recommendation"]["src"] = ["E2"]
                elif case == "selection source":
                    for row in model["surface_recommendations"]:
                        row["src"] = ["E2"]
                elif case == "domain internal":
                    domain["internal"] = True
                elif case == "domain visibility":
                    domain["visibility"] = "internal"
                elif case == "persona internal":
                    domain["personas"][0]["internal"] = True
                elif case == "agent visibility":
                    domain["orchestrator"]["visibility"] = "internal"
                elif case == "use case internal":
                    domain["use_cases"][0]["internal"] = True
                elif case == "cross-linked private agent":
                    domain["agents"][0]["internal"] = True
                    domain["use_cases"][0]["agents"] = ["AG2"]
                elif case == "unknown original source":
                    domain["personas"][0]["src"] = ["absent"]
                elif case.startswith("public source with"):
                    bp["evidence"][0]["src"] = ["E2" if "private" in case else "absent"]
                elif case == "source cycle":
                    bp["evidence"][0]["src"] = ["E1"]
                elif case == "mixed public/private sources":
                    domain["personas"][0]["src"] = ["E1", "E2"]
                before = copy.deepcopy((bp, model))
                projected = builder.customer_version(copy.deepcopy(bp), builder.Report())
                projected_before = copy.deepcopy(projected)
                self.assertIsNone(project(model, bp, projected))
                self.assertEqual((bp, model), before)
                self.assertEqual(projected, projected_before)
        # A detached projected entity is not allowed to introduce unknown ancestry.
        for entity in ("persona", "domain", "agent", "use case"):
            with self.subTest(projected_entity=entity):
                bp, model = fixtures()
                bp["domains"][0]["personas"][0]["src"] = ["E1"]
                projected = builder.customer_version(copy.deepcopy(bp), builder.Report())
                domain = projected["domains"][0]
                target = {"persona": domain["personas"][0], "domain": domain,
                          "agent": domain["orchestrator"], "use case": domain["use_cases"][0]}[entity]
                target["src"] = ["unresolved-after-projection"]
                self.assertIsNone(project(model, bp, projected))

    def test_projection_prunes_orphans_and_reports_all_withheld_without_ids(self):
        project = self.projection()
        builder = load("plugin/skills/frontier-blueprint/scripts/build_blueprint.py")
        bp, model = customer_fixtures()
        optional = copy.deepcopy(model["scenarios"][1]["actions"][0])
        optional.update(id="PRIVATE-OPTIONAL-SENTINEL", description="PRIVATE-OPTIONAL-TEXT", src=["E2"])
        model["scenarios"][1]["actions"].append(optional)
        before = copy.deepcopy((bp, model))
        projected = builder.customer_version(copy.deepcopy(bp), builder.Report())
        result = project(model, bp, projected)
        self.assertEqual([r["id"] for r in result["roles"]], ["UXR-public"])
        self.assertEqual([s["id"] for s in result["scenarios"]], ["UXS-public"])
        self.assertEqual([a["id"] for a in result["scenarios"][0]["actions"]], ["inspect"])
        self.assertEqual(result["scenarios"][0]["provenance"], "hypothesis")
        self.assertEqual(result["meta"]["audience"], "customer")
        self.assertNotIn("PRIVATE-", json.dumps(result))
        self.ux.normalise(result, projected, publish=True)
        result["roles"][0]["label"] = "Detached"
        self.assertEqual((bp, model), before)
        # A required original agent disappearing is not repaired by another agent.
        projected["domains"][0].pop("orchestrator")
        self.assertIsNone(project(model, bp, projected))
        # Losing all selected surfaces also prunes roles, scenarios and profiles.
        for row in model["surface_recommendations"]:
            if row["scenario_id"] == "UXS-public":
                row["decision"] = "proposed"
        self.assertIsNone(project(model, bp, builder.customer_version(copy.deepcopy(bp), builder.Report())))


class UserExperiencePolicy(unittest.TestCase):
    def test_quote_cache_and_budget_gates_apply_only_to_explicit_versions(self):
        checker = load("tools/check_repo.py")
        package = load("tools/build_package.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            plugin = root / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            (root / "tools").mkdir()
            shutil.copyfile(ROOT / "tools/zip_stream.py", root / "tools/zip_stream.py")
            skill = plugin / "skills/frontier-blueprint"
            path = skill / "SKILL.md"
            path.write_text(path.read_text(encoding="utf-8").replace(
                '  optional: "false"', "  optional: false"), encoding="utf-8", newline="\n")
            cache = skill / "__pycache__"
            cache.mkdir(exist_ok=True)
            (cache / "example.pyc").write_bytes(b"synthetic cache")
            for index in range(21):
                (skill / f"extra-{index}.txt").write_text("Synthetic\n", encoding="utf-8", newline="\n")
            manifest_path = plugin / "package/manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            for version in ("1.11.1", "1.12.0", "1.11.0", "1.12.1", "1.12.2"):
                with self.subTest(version=version):
                    manifest["version"] = version
                    manifest_path.write_text(json.dumps(manifest), encoding="utf-8", newline="\n")
                    with mock.patch.object(checker, "ROOT", root), \
                            mock.patch.object(checker, "PLUGIN", plugin), \
                            mock.patch.object(checker, "SKILLS", plugin / "skills"):
                        report = checker.Report()
                        checker.check_skills(report)
                    output = io.StringIO()
                    with mock.patch.object(package, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                        package.main(["--dist", str(root / "dist")])
                    for gate, errors in (("repo", "\n".join(report.errors)), ("package", output.getvalue())):
                        for diagnostic in ("quoted true/false", "cache/temporary", "limit of 20"):
                            with self.subTest(gate=gate, diagnostic=diagnostic):
                                self.assertEqual(diagnostic in errors, version in {"1.11.1", "1.12.0", "1.12.1", "1.12.2"})

    def test_finite_1120_extends_only_current_inventory(self):
        installer = load("plugin/install/prepare_install.py")
        self.assertIn("1.12.0", installer.FINITE_SKILLS)
        shipped, retained = installer.FINITE_SKILLS["1.12.0"]
        self.assertEqual(shipped, installer.RELEASE_SKILLS_1111 | {"skills/frontier-user-experience"})
        self.assertEqual(retained, installer.RETAINED_SOURCE_1111)
        self.assertNotIn("1.12.3", installer.FINITE_SKILLS)
        self.assertNotIn("skills/frontier-finops", shipped)

    def test_finite_1121_keeps_the_same_nine_shipped_skills(self):
        installer = load("plugin/install/prepare_install.py")
        self.assertIn("1.12.1", installer.FINITE_SKILLS)
        self.assertEqual(installer.FINITE_SKILLS["1.12.1"], installer.FINITE_SKILLS["1.12.0"])

    def test_1121_ga_ux_contract_does_not_reclassify_released_preview(self):
        lib = load("tools/fe_lib.py")
        ga = {"version": "1.12.1", "maturity": "ga", "optional": True, "requires_preview_ack": False}
        self.assertEqual(lib.maturity_errors("frontier-user-experience", ga), [])
        for key, value in (("maturity", "preview"), ("optional", False), ("requires_preview_ack", True),
                           ("optional", 1), ("requires_preview_ack", 0), ("version", "1.12.0")):
            with self.subTest(key=key, value=value):
                self.assertTrue(lib.maturity_errors("frontier-user-experience", dict(ga, **{key: value})))
        self.assertEqual(lib.maturity_errors("frontier-user-experience", dict(
            ga, version="1.12.0", maturity="preview")), [])
        self.assertTrue(lib.maturity_errors("frontier-agent-factory", ga))

    def test_ux_is_explicit_optional_preview_without_financial_acknowledgement(self):
        lib = load("tools/fe_lib.py")
        expected = {"maturity": "preview", "optional": True, "requires_preview_ack": False}
        self.assertEqual(lib.maturity_errors("frontier-user-experience", expected), [])
        for key, value in (("maturity", "ga"), ("optional", False), ("requires_preview_ack", True),
                           ("optional", 1), ("requires_preview_ack", 0)):
            with self.subTest(key=key, value=value):
                self.assertTrue(lib.maturity_errors("frontier-user-experience", dict(expected, **{key: value})))
        self.assertTrue(lib.maturity_errors("frontier-finops", expected))
        self.assertTrue(lib.maturity_errors("frontier-blueprint", expected))
