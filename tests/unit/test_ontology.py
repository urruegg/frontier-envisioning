"""Process ontology (frontier-process): seed from the blueprint, Fabric ontology (preview) rules, Turtle export,
design documents, the grounding in the Common Data Model, the semantic data layer, data products, the blueprint's
Ontology page data and workshop verdicts."""
from __future__ import annotations

import contextlib
import copy
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from tests.unit._util import ROOT, load

SK = "plugin/skills/frontier-process"
lib = load(f"{SK}/scripts/ontology_lib.py", "on_lib")
seed = load(f"{SK}/scripts/seed_ontology.py", "on_seed")
build = load(f"{SK}/scripts/build_ontology.py", "on_build")
apply_ = load(f"{SK}/scripts/apply_ontology.py", "on_apply")
merge = load(f"{SK}/scripts/merge_ontology_feedback.py", "on_merge")
bpbuild = load("plugin/skills/frontier-blueprint/scripts/build_blueprint.py", "on_bpbuild")
BLUEPRINT = ROOT / "plugin/skills/frontier-blueprint/examples/caldova-blueprint.json"
EXAMPLE = ROOT / SK / "examples/caldova-ontology.json"


def quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
        code = fn(*a)
    return code, out.getvalue()


def normalized_blueprint(tmp: Path) -> Path:
    quiet(bpbuild.main, ["--data", str(BLUEPRINT), "--out", str(tmp / "bp.html"), "--save-normalized", str(tmp / "bp.json")])
    return tmp / "bp.json"


def mini():
    return {"meta": {"short": "Acme"}, "namespaces": [{"id": "core"}, {"id": "svc", "journey": "D1"}],
            "entity_types": [
                {"id": "Asset", "namespace": "core", "key": ["assetId"], "properties": [{"name": "assetId", "type": "string"}, {"name": "status", "type": "string"}],
                 "timeseries": [{"name": "temperature", "type": "double", "unit": "C"}], "source": "s-fs"},
                {"id": "WorkOrder", "name": "Work order", "namespace": "svc", "key": ["workOrderId"], "synonyms": ["Job"],
                 "properties": [{"name": "workOrderId", "type": "string"}, {"name": "status", "type": "string"}, {"name": "cost", "type": "decimal"}], "source": "s-fs"}],
            "relationship_types": [{"name": "concerns", "from": "WorkOrder", "to": "Asset", "cardinality": "n:1"}],
            "sources": [{"id": "s-fs", "name": "Field Service", "path": "shortcut"}],
            "rules": ["A work order is closed only after the technician confirms it."],
            "data_agents": [{"name": "Service data agent", "entities": ["WorkOrder", "Asset"], "questions": ["Which work orders are open?"]}]}


class Rules(unittest.TestCase):
    def test_normalize_completes_and_counts(self):
        rep = lib.Rep()
        o = lib.normalize(mini(), None, rep)
        self.assertEqual(rep.errors, [])
        self.assertEqual(o["relationship_types"][0]["id"], "WorkOrder_concerns_Asset")
        self.assertEqual(o["entity_types"][1]["properties"][2]["type"], "double", "decimal maps to double")
        self.assertEqual(o["sources"][0]["item"], "lakehouse", "a shortcut lands in a lakehouse")
        self.assertEqual(o["data_agents"][0]["sources"], ["ontology"])
        self.assertEqual(o["rules"][0]["id"], "RU-01")
        self.assertEqual(o["stats"]["timeseries"], 1)
        self.assertTrue(o["readiness"] and o["risks"] and o["sources_doc"], "canon blocks added")

    def test_fabric_rules_are_enforced(self):
        bad = mini()
        bad["entity_types"][0]["key"] = ["temperature"]
        bad["entity_types"][1]["properties"].append({"name": "assetId", "type": "integer"})
        bad["entity_types"].append({"id": "2Bad", "properties": []})
        bad["relationship_types"].append({"name": "x", "from": "WorkOrder", "to": "Nope"})
        bad["data_agents"][0]["sources"] = ["ontology", "a", "b", "c", "d", "e"]
        rep = lib.Rep()
        lib.normalize(bad, None, rep)
        text = " | ".join(rep.errors)
        for part in ("key Asset.temperature is not a static property", "property name 'assetId' is string", "'2Bad' must start with a letter",
                     "connects unknown entity types", "has 6 sources: a Fabric data agent uses up to 5"):
            self.assertIn(part, text)

    def test_semantic_model_binding_warns_for_agents(self):
        o = mini()
        o["sources"].append({"id": "s-sm", "name": "Service KPIs", "path": "semantic model"})
        o["entity_types"][1]["source"] = "s-sm"
        rep = lib.Rep()
        lib.normalize(o, None, rep)
        self.assertTrue(any("known issue" in w for w in rep.warnings))


class Turtle(unittest.TestCase):
    def test_owl_subset_for_the_fabric_import(self):
        o = lib.normalize(mini())
        ttl = lib.to_turtle(o)
        self.assertIn("@prefix owl: <http://www.w3.org/2002/07/owl#> .", ttl)
        self.assertIn(":WorkOrder a owl:Class ;", ttl)
        self.assertIn('skos:altLabel "Job"', ttl)
        self.assertIn(":WorkOrder_workOrderId a owl:DatatypeProperty ;\n  rdfs:label \"workOrderId\" ;\n  rdfs:domain :WorkOrder ;\n  rdfs:range xsd:string", ttl)
        self.assertIn(":WorkOrder_concerns_Asset a owl:ObjectProperty ;", ttl)
        self.assertIn("rdfs:range xsd:double", ttl)
        self.assertIn("Time series (C)", ttl)
        # every statement ends with " ." and strings are balanced
        stmts = [s for s in re.split(r"\n(?=:|<)", ttl.split("\n\n", 1)[1]) if s.strip() and not s.startswith("#")]
        for st in stmts:
            self.assertTrue(st.rstrip().endswith("."), st[:60])
            self.assertEqual(st.count('"') % 2, 0, st[:60])

    def test_escaping_and_namespace(self):
        o = mini()
        o["entity_types"][1]["description"] = 'Line one\nwith "quotes" and \\ backslash'
        o["meta"]["namespace_uri"] = "https://caldova.example/onto#"
        ttl = lib.to_turtle(lib.normalize(o))
        self.assertIn('rdfs:comment "Line one\\nwith \\"quotes\\" and \\\\ backslash Key: workOrderId. Dataverse, Dynamics 365 Field Service: Work Order (msdyn_workorder)."', ttl)
        self.assertIn("@prefix : <https://caldova.example/onto#> .", ttl)


class Caldova(unittest.TestCase):
    def test_seed_from_the_blueprint(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            bp = normalized_blueprint(t)
            code, out = quiet(seed.main, ["--blueprint", str(bp), "--out", str(t / "o.json")])
            self.assertEqual(code, 0, out)
            res = json.loads(out)
            o = json.loads((t / "o.json").read_text(encoding="utf-8"))
        self.assertEqual(res["patterns"], {"commercial": "lead-to-order", "procurement": "source-to-pay", "service": "request-to-resolution", "finance": "record-to-report"})
        ids = {e["id"] for e in o["entity_types"]}
        self.assertTrue({"Customer", "Opportunity", "Quote", "SalesOrder", "Supplier", "PurchaseOrder", "WorkOrder", "AlarmEvent", "LedgerAccount"} <= ids)
        sap = next(s for s in o["sources"] if s["id"] == "src-sap-s-4hana")
        self.assertEqual((sap["path"], sap["item"], sap["status"]), ("unresolved", None, "later"))
        self.assertEqual(len(sap["route_assessment"]["prerequisites"]), 5)
        self.assertTrue(all(p["status"] == "unknown" for p in sap["route_assessment"]["prerequisites"].values()))
        for entity in o["entity_types"]:
            if entity.get("source") == sap["id"]:
                self.assertEqual({key: entity["binding"][key] for key in ("layer", "item", "table", "origin")},
                                 {"layer": "silver", "item": None, "table": None, "origin": "default"})
        self.assertIn("FI/CO", sap["system"])
        iot = next(s for s in o["sources"] if s["id"] == "src-iot-platform")
        self.assertEqual(iot["item"], "eventhouse")
        self.assertFalse(any("sharepoint" in s["id"] for s in o["sources"]), "documents stay with Foundry IQ")
        asset = next(e for e in o["entity_types"] if e["id"] == "Asset")
        self.assertEqual(asset["source"], "src-dynamics-365-field-service", "static data first")
        self.assertIn("src-iot-platform", asset["secondary"], "time series from the eventhouse")
        self.assertEqual(next(e for e in o["entity_types"] if e["id"] == "AlarmEvent")["source"], "src-iot-platform")
        das = {a["journey"]: a for a in o["data_agents"]}
        self.assertEqual(das["D3"]["name"], "Service Data Agent")
        self.assertEqual({p["name"]: p["note"] for p in das["D3"]["products"]}["Knowledge articles"], "documents: Foundry IQ")
        self.assertEqual(len(o["operations_agents"]), 1)
        self.assertEqual(o["operations_agents"][0]["actions"][0]["approver"], "Planner")
        self.assertIn("E05", next(e for e in o["entity_types"] if e["id"] == "Asset")["src"])

    def test_example_builds_and_applies(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            bp = normalized_blueprint(t)
            code, out = quiet(build.main, ["--ontology", str(EXAMPLE), "--blueprint", str(bp), "--out-dir", str(t / "out")])
            self.assertEqual(code, 0, out)
            res = json.loads(out)
            self.assertEqual(res["stats"]["entity_types"], 27)
            current = json.loads(EXAMPLE.read_text(encoding="utf-8"))
            self.assertIn("conditional", current["intro"])
            for source in current["sources"]:
                if source["id"] not in ("src-sap-s-4hana", "src-sap-ariba"):
                    continue
                self.assertEqual((source["path"], source["item"], source["status"]), ("unresolved", None, "later"))
                assessment = source["route_assessment"]
                self.assertEqual(assessment["state"], "conditional")
                self.assertEqual(assessment["candidate_path"], "mirroring" if source["id"] == "src-sap-s-4hana" else None)
                self.assertEqual(set(assessment["prerequisites"]), set(ProcessGrounding.prerequisite_keys))
                self.assertTrue(all(p["status"] == "unknown" and p["note"] and p["src"] == []
                                    for p in assessment["prerequisites"].values()))
                self.assertIn("unpriced / to confirm", assessment["commercial_note"])
            # Route warnings remain exact; no Employee warning is lost among them.
            expected_route_warnings = [
                f"source {sid} route prerequisite {key}: unknown; estate confirmation required"
                for sid in ("src-sap-s-4hana", "src-sap-ariba")
                for key in ProcessGrounding.prerequisite_keys
            ]
            expected_route_warnings.insert(5, "source src-sap-s-4hana route is conditional; recorded choices are not binding or publication proof")
            expected_route_warnings.append("source src-sap-ariba route is conditional; recorded choices are not binding or publication proof")
            self.assertEqual(res["warnings"], expected_route_warnings + ["entity type Employee has no data binding yet"])
            md = (t / "out/ontology.md").read_text(encoding="utf-8")
            kit = (t / "out/data-agents.md").read_text(encoding="utf-8")
            ttl = (t / "out/ontology.ttl").read_text(encoding="utf-8")
            self.assertEqual(ttl.count(" a owl:Class"), 27)
            self.assertEqual(ttl.count(" a owl:ObjectProperty"), 33)
            for part in ("## 4 Grounding in the Common Data Model", "## 6 Semantic data layer", "## 7 Data products", "```mermaid", "erDiagram",
                         "## 11 Build it in Fabric IQ", "learn.microsoft.com/en-us/fabric/iq/ontology/overview", "learn.microsoft.com/en-us/common-data-model/"):
                self.assertIn(part, md)
            self.assertIn("## DA-03 · Service Data Agent", kit)
            self.assertIn("Support group by in GQL.", kit)
            code, out = quiet(apply_.main, ["--blueprint", str(bp), "--ontology", str(t / "out/ontology.normalized.json"), "--out", str(t / "bp2.json")])
            self.assertEqual(code, 0, out)
            b2 = json.loads((t / "bp2.json").read_text(encoding="utf-8"))
        onto = b2["ontology"]
        self.assertNotIn("ttl", onto, "the page writes the Turtle itself")
        self.assertNotIn("kit", onto)
        self.assertTrue(all(a.get("instructions") or a.get("instructions_default") for a in onto["data_agents"]))
        group = next(g for g in b2["it_readiness"]["groups"] if g["id"] == "fabric-iq")
        self.assertEqual(len(group["items"]), 15)
        self.assertEqual(len(onto["data_products"]), 19)
        self.assertEqual([m["name"] for m in onto["semantic_models"]], ["Commercial model", "Procurement model", "Service model", "Finance close (Power BI)"])
        svc = next(p for p in onto["process"] if p["journey"] == "D3")
        self.assertEqual([s["entities"] for s in svc["stages"]][0], ["ServiceRequest", "AlarmEvent"])

    def test_risks_and_verdicts(self):
        risks = load("plugin/skills/frontier-blueprint/scripts/risks.py", "on_risks")
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            bp = json.loads(normalized_blueprint(t).read_text(encoding="utf-8"))
            rep = lib.Rep()
            bp = apply_.apply(bp, json.loads(EXAMPLE.read_text(encoding="utf-8")), rep)
            reg = risks.fill_risks(bp)
            ont = [r for r in reg["items"] if r["origin"] == "ontology"]
            self.assertEqual(sorted(r["id"] for r in ont), ["R-ONT-1", "R-ONT-2", "R-ONT-3", "R-ONT-4", "R-ONT-5", "R-ONT-6", "R-ONT-7"])
            fb = {"type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                  "validations": {"onto:WorkOrder": {"status": "validated", "note": "Key confirmed by the service applications lead"},
                                  "onto:DA-03": {"status": "adjusted", "note": "Add parts availability"}, "onto:model": {"status": "validated"},
                                  "onto:Nope": {"status": "validated"}, "risk:R-01": {"status": "open"}}}
            (t / "fb.json").write_text(json.dumps(fb), encoding="utf-8")
            code, out = quiet(merge.main, ["--ontology", str(EXAMPLE), "--feedback", str(t / "fb.json"), "--out", str(t / "o2.json")])
            self.assertEqual(code, 0, out)
            res = json.loads(out)
            o2 = json.loads((t / "o2.json").read_text(encoding="utf-8"))
        self.assertEqual((res["changed"], res["unknown"], res["version"]), (3, ["onto:Nope"], "0.2"))
        self.assertEqual(next(e for e in o2["entity_types"] if e["id"] == "WorkOrder")["status"], "validated")
        self.assertEqual(next(a for a in o2["data_agents"] if a["id"] == "DA-03")["status"], "adjusted")
        self.assertEqual(o2["meta"]["status"], "validated")


class ProcessGrounding(unittest.TestCase):
    prerequisite_keys = ("supported_source", "fabric_capacity", "datasphere_environment",
                         "premium_outbound_integration", "adls_gen2_permissions")

    def selected(self):
        model = mini()
        model["sources"][0].update(name="SAP S/4HANA", system="SAP S/4HANA", path="mirroring",
                                    item="mirrored database", status="now", owner="Synthetic SAP data owner",
                                    route_assessment={
                                        "state": "owner_confirmed", "candidate_path": "mirroring",
                                        "prerequisites": {
                                            key: {"status": "confirmed", "note": f"Synthetic owner assertion: {key}",
                                                  "src": [f"ESTATE-{i}"]}
                                            for i, key in enumerate(self.prerequisite_keys)
                                        },
                                        "commercial_note": "SAP Datasphere Premium Outbound Integration: unpriced / to confirm.",
                                        "src": ["G59-P3", "G59-P7"],
                                    })
        bp = {"evidence": [{"id": f"ESTATE-{i}", "type": "estate", "title": f"Synthetic owner record {key}"}
                           for i, key in enumerate(self.prerequisite_keys)]}
        return model, bp

    def test_sap_name_never_selects_a_route(self):
        canon = lib.load_canon()
        for name in ("SAP S/4HANA", "S/4HANA", "S4", "S4HANA", "SAP ECC", "ECC", "SAP Datasphere", "Datasphere", "SAP Ariba", "Ariba", "SuccessFactors"):
            with self.subTest(name=name):
                bp = {"meta": {"short": "Caldova", "date": "2026-11-17"},
                      "domains": [{"id": "D1", "name": "Finance", "systems": [name]}]}
                model = seed.seed(bp, lib.load_patterns(), canon)
                self.assertEqual(seed.system_path(name, canon), "unresolved")
                source = model["sources"][0]
                self.assertEqual((source["path"], source["item"], source["status"]), ("unresolved", None, "later"))
                self.assertIn("route_assessment", source)
                assessment = source["route_assessment"]
                self.assertEqual(assessment["candidate_path"], None if name.lower() in ("sap ariba", "ariba", "successfactors") else "mirroring")
                self.assertEqual(assessment["state"], "conditional")
                self.assertEqual(set(assessment["prerequisites"]), set(self.prerequisite_keys))
                self.assertTrue(all(p["status"] == "unknown" and p["note"] and p["src"] == []
                                    for p in assessment["prerequisites"].values()))
                for key in self.prerequisite_keys:
                    self.assertTrue(any(key in todo for todo in model["_todo"]), key)

    def test_unresolved_source_survives_normalize_twice(self):
        original = mini()
        original["sources"][0].update(name="SAP ECC", path="unresolved", item=None, status="later")
        before = copy.deepcopy(original)
        first = lib.normalize(original)
        second = lib.normalize(first)
        for model in (first, second):
            source = model["sources"][0]
            self.assertEqual((source["path"], source["item"], source["status"]), ("unresolved", None, "later"))
            self.assertIn("route_assessment", source)
            self.assertEqual(source["route_assessment"]["state"], "conditional")
        self.assertEqual(original, before)

    def test_sap_selected_route_requires_estate_evidence(self):
        model, bp = self.selected()
        rep = lib.Rep()
        selected = lib.normalize(model, bp, rep)
        self.assertEqual(rep.errors, [])
        self.assertEqual(selected["sources"][0]["route_assessment"]["state"], "owner_confirmed")
        cases = {
            "unknown": lambda s: s["route_assessment"]["prerequisites"]["fabric_capacity"].update(status="unknown"),
            "unsupported": lambda s: s["route_assessment"]["prerequisites"]["supported_source"].update(status="unsupported"),
            "blank-note": lambda s: s["route_assessment"]["prerequisites"]["fabric_capacity"].update(note=" "),
            "public-only": lambda s: s["route_assessment"]["prerequisites"]["fabric_capacity"].update(src=["G59-P7"]),
            "unresolved-ref": lambda s: s["route_assessment"]["prerequisites"]["fabric_capacity"].update(src=["ESTATE-missing"]),
            "no-owner": lambda s: s.update(owner=None),
            "placeholder-owner": lambda s: s.update(owner="to confirm"),
            "unselected": lambda s: s.update(path="unresolved", item=None),
            "empty-path": lambda s: s.update(path=""),
            "unsupported-path": lambda s: s.update(path="not-a-route"),
            "wrong-item": lambda s: s.update(item="lakehouse"),
            "missing-assessment": lambda s: s.pop("route_assessment"),
            "missing-item": lambda s: s.pop("item"),
        }
        for name, change in cases.items():
            with self.subTest(case=name):
                candidate = copy.deepcopy(model)
                change(candidate["sources"][0])
                rep = lib.Rep()
                result = lib.normalize(candidate, bp, rep)
                self.assertIn("route_assessment", result["sources"][0])
                self.assertEqual(result["sources"][0]["route_assessment"]["state"], "conditional")
                self.assertTrue(rep.warnings)
                self.assertEqual(result["sources"][0]["path"], candidate["sources"][0]["path"])
                self.assertEqual(lib.normalize(result, bp)["sources"][0]["route_assessment"]["state"], "conditional")
        self.assertEqual(lib.normalize(model)["sources"][0]["route_assessment"]["state"], "conditional",
                         "an authored flag is retained as data, not evidence")
        public_bp = {"evidence": [{"id": f"ESTATE-{i}", "type": "public",
                                  "url": "https://learn.microsoft.com/en-us/fabric/mirroring/sap"}
                                 for i in range(5)]}
        self.assertEqual(lib.normalize(model, public_bp)["sources"][0]["route_assessment"]["state"], "conditional")

    def test_malformed_assessment_is_an_error(self):
        for bad in (None, [], "confirmed", {"prerequisites": []}):
            model, bp = self.selected()
            model["sources"][0]["route_assessment"] = bad
            rep = lib.Rep()
            lib.normalize(model, bp, rep)
            self.assertTrue(rep.errors, repr(bad))
        for field, value in (("status", True), ("status", "ready"), ("note", []),
                             ("src", "ESTATE-0"), ("src", [{}])):
            model, bp = self.selected()
            model["sources"][0]["route_assessment"]["prerequisites"]["supported_source"][field] = value
            rep = lib.Rep()
            lib.normalize(model, bp, rep)
            self.assertTrue(rep.errors, (field, value))

    def test_conditional_sources_do_not_become_bound_or_publishable(self):
        for authored in (False, True):
            with self.subTest(authored=authored):
                model = mini()
                model["sources"][0].update(name="SAP ECC", path="unresolved", item=None, status="later")
                model["sources"].append({"id": "s-live", "name": "IoT", "path": "eventstream"})
                model["entity_types"][0]["secondary"] = ["s-live"]
                model["entity_types"][1].update(source="s-live", event=True)
                if authored:
                    model["sources"][0].update(path="mirroring", item="mirrored database", status="now")
                    model["entity_types"][0]["binding"] = {"layer": "silver", "item": "lakehouse", "table": "recorded.asset"}
                model["data_products"] = [
                    {"id": identity, "name": identity, "entities": entities, "owner": "Synthetic owner",
                     "purpose": "Synthetic", "uses": [{"use": "analytics"}], "access": "Request owner", "quality": "Proposed"}
                    for identity, entities in (("SAP-only", ["Asset"]), ("Mixed", ["Asset", "WorkOrder"]), ("Live-only", ["WorkOrder"]))
                ]
                before = copy.deepcopy(model)
                normalized = lib.normalize(model)
                again = lib.normalize(normalized)
                for result in (normalized, again):
                    entities = {e["id"]: e for e in result["entity_types"]}
                    self.assertEqual(result["stats"]["bound"], 1)
                    self.assertEqual(result["stats"]["data_products_ready"], 1)
                    binding = entities["Asset"]["binding"]
                    self.assertEqual(binding["table"], "recorded.asset" if authored else None)
                    if not authored:
                        self.assertEqual({k: binding[k] for k in ("layer", "item", "table", "origin")},
                                         {"layer": "silver", "item": None, "table": None, "origin": "default"})
                    self.assertEqual(binding["timeseries_table"], "core_events.asset_telemetry")
                    self.assertEqual(entities["WorkOrder"]["binding"]["item"], "eventhouse")
                    for product in result["data_products"]:
                        self.assertEqual(product["gaps"], [] if product["id"] == "Live-only"
                                         else ["source route s-fs: conditional"])
                self.assertEqual(model, before)

    def test_current_governance_is_grouping_not_access(self):
        canon = lib.load_canon()
        self.assertIn("current_guidance", canon)
        governance = canon["current_guidance"]["governance"]
        for text in ("OneLake catalog", "Fabric domain", "does not", "access", "Purview",
                     "DLP", "sensitivity labels", "existing", "account team", "parity"):
            self.assertIn(text, governance["text"])
        self.assertEqual(governance["src"], ["G59-P1", "G59-P2", "G59-P5", "G59-P6"])
        self.assertEqual(len(canon["readiness"]), 15)
        self.assertEqual(len(canon["risks"]), 7)
        readiness = {r["id"]: r for r in canon["readiness"]}
        self.assertIn("DLP", readiness["F-10"]["item"])
        self.assertIn("G59-P6", readiness["F-05"]["src"])
        self.assertIn("G59-P7", readiness["F-06"]["src"])
        self.assertIn("OneLake catalog", readiness["F-14"]["item"])
        self.assertIn("G59-P1", readiness["F-14"]["src"])
        self.assertIn("G59-P3", next(d for d in canon["decisions"] if d["id"] == "OD-ONT-3")["src"])
        model, bp = self.selected()
        model["sources"][0]["route_assessment"]["prerequisites"]["fabric_capacity"]["status"] = "unknown"
        model["readiness"] = [dict(readiness["F-06"], status="done", note="Recorded workshop verdict")]
        normalized = lib.normalize(model, bp)
        self.assertEqual(normalized["readiness"], model["readiness"])
        self.assertEqual(normalized["current_readiness"]["F-06"]["status"], "open")
        self.assertEqual(normalized["current_readiness"]["F-06"]["gaps"], ["source route s-fs: conditional"])
        for key in ("governance", "sap"):
            self.assertEqual(normalized["current_guidance"][key], canon["current_guidance"][key])

    def test_legacy_choices_and_citations_are_not_retargeted(self):
        model, _ = self.selected()
        model["sources"][0].pop("route_assessment")
        model["entity_types"][0]["binding"] = {"layer": "silver", "item": "lakehouse", "table": "recorded.asset"}
        old_sources = [copy.deepcopy(s) for s in lib.load_canon()["sources"] if s["id"] in ("S38", "S39")]
        model["sources_doc"] = old_sources
        model["domains"] = [{"id": "core", "fabric_domain": "Legacy shared estate",
                             "governance_domain": "Data domain", "note": "Recorded owner choice"},
                            {"id": "retired-domain", "governance_domain": "Functional unit", "name": "Legacy journey"}]
        model["readiness"] = [{"id": "F-06", "item": "Recorded route", "status": "done", "note": "Workshop decision", "src": ["S38"]}]
        model["verdicts"] = {"onto:Asset": {"status": "validated", "note": "Recorded proposal", "src": ["S39"]}}
        before = copy.deepcopy(model)
        normalized = lib.normalize(model)
        self.assertEqual(model, before)
        self.assertEqual(normalized["domains"][:2], model["domains"])
        for field in ("path", "item", "status", "owner"):
            self.assertEqual(normalized["sources"][0][field], model["sources"][0][field])
        self.assertEqual(normalized["entity_types"][0]["binding"], model["entity_types"][0]["binding"]
                         | {"timeseries_table": "core_events.asset_telemetry"})
        for field in ("readiness", "verdicts"):
            self.assertEqual(normalized[field], model[field])
        self.assertEqual(normalized["sources_doc"][:2], old_sources)
        self.assertEqual([s["id"] for s in normalized["sources_doc"][2:]],
                         ["G59-P1", "G59-P2", "G59-P3", "G59-P5", "G59-P6", "G59-P7"])
        self.assertEqual(normalized["sources"][0]["route_assessment"]["state"], "conditional")
        self.assertEqual(normalized["current_readiness"]["F-06"]["status"], "open")
        self.assertEqual(lib.normalize(normalized)["sources_doc"], normalized["sources_doc"])

    def test_new_citation_collision_fails_without_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for identity in ("G59-P1", "G59-P2", "G59-P3", "G59-P5", "G59-P6", "G59-P7"):
                with self.subTest(identity=identity):
                    model = mini()
                    model["sources_doc"] = [{"id": identity, "title": "Different saved fact", "url": "https://example.org/old"}]
                    path = root / "input.json"
                    path.write_text(json.dumps(model), encoding="utf-8")
                    original = path.read_bytes()
                    out = root / identity
                    for existing in (False, True):
                        if existing:
                            out.mkdir(exist_ok=True)
                            (out / "ontology.md").write_bytes(b"prior good output\n")
                        code, text = quiet(build.main, ["--ontology", str(path), "--out-dir", str(out)])
                        self.assertEqual(code, 1, text)
                        summary = json.loads(text)
                        self.assertEqual(summary["files"], {})
                        self.assertTrue(any("citation collision" in error for error in summary["errors"]))
                        if existing:
                            self.assertEqual((out / "ontology.md").read_bytes(), b"prior good output\n")
                        else:
                            self.assertFalse(out.exists())
                    self.assertEqual(path.read_bytes(), original)

    def test_guidance_agrees_across_python_documents(self):
        model, _ = self.selected()
        model["sources"][0]["route_assessment"]["prerequisites"]["fabric_capacity"]["status"] = "unknown"
        model["entity_types"][0]["binding"] = {"layer": "silver", "item": "lakehouse", "table": "recorded.asset"}
        model["data_products"] = [{"id": "DP-01", "name": "Assets", "entities": ["Asset"], "owner": "Synthetic owner",
                                   "purpose": "Synthetic", "uses": [{"use": "analytics"}], "access": "Owner", "quality": "Proposed"}]
        normalized = lib.normalize(model)
        for document in (lib.to_markdown(normalized), lib.data_products_md(normalized), lib.data_agent_kit(normalized)):
            for guidance in normalized["current_guidance"].values():
                self.assertIn(guidance["text"], document)
                for ref in guidance["src"]:
                    self.assertIn(ref, document)
            for text in ("source route s-fs: conditional", "fabric_capacity", "unpriced / to confirm", "read-only SQL"):
                self.assertIn(text, document)
            self.assertNotIn("## Set it up in Fabric and Purview", document)
        for document in (lib.to_markdown(normalized), lib.data_agent_kit(normalized)):
            self.assertIn("Recorded proposal (conditional): `recorded.asset`", document)
        self.assertNotIn("### Bound tables", lib.data_agent_kit(normalized))

    def test_assessment_ancestry_survives_projection_and_feedback(self):
        marker = "SYNTHETIC_G59_PRIVATE"
        for restriction in ("internal", "src", "content_src", "mixed src", "mixed content_src", "assessment", "journey"):
            with self.subTest(restriction=restriction), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                model, estate = self.selected()
                bp = CustomerPrivacy().blueprint()
                bp["evidence"] += estate["evidence"]
                source = model["sources"][0]
                record = source["route_assessment"]["prerequisites"]["fabric_capacity"]
                record["note"] = marker + " owner note"
                if restriction == "internal":
                    record["internal"] = True
                elif restriction in ("src", "content_src"):
                    record[restriction] = ["private28"]
                elif restriction.startswith("mixed "):
                    record[restriction.removeprefix("mixed ")] = ["private28", "G59-P7"]
                elif restriction == "assessment":
                    source["route_assessment"]["content_src"] = ["private28"]
                else:
                    source["journeys"] = ["D1"]
                    bp["domains"][0]["visibility"] = "internal"
                before = copy.deepcopy(model)
                normalized = lib.normalize(model, bp)
                self.assertTrue(lib.private_content(normalized["sources"][0], bp),
                                "a private prerequisite/journey restricts its source, not just the leaf")
                anchors = lib.feedback_ancestry(normalized, "Asset", bp)
                verdict = {"id": "Asset", "target_ancestry": anchors, "note": marker + " retired verdict"}
                normalized["entity_types"] = []
                self.assertTrue(lib.feedback_privacy(normalized, verdict, bp)[0])
                self.assertEqual(model, before)
                path, bp_path = root / "input.json", root / "bp.json"
                path.write_text(json.dumps(model), encoding="utf-8")
                bp_path.write_text(json.dumps(bp), encoding="utf-8")
                originals = (path.read_bytes(), bp_path.read_bytes())
                code, text = quiet(build.main, ["--ontology", str(path), "--blueprint", str(bp_path),
                                                "--out-dir", str(root / "customer"), "--audience", "customer"])
                self.assertEqual(code, 0, text)
                for file in (root / "customer").iterdir():
                    self.assertNotIn(marker, file.read_text(encoding="utf-8"), file.name)
                projected = lib.customer_ontology(lib.normalize(model, bp), bp)
                self.assertNotIn(marker, json.dumps(projected))
                applied = apply_.apply(copy.deepcopy(bp), model, lib.Rep())
                applied_path = root / "applied.json"
                applied_path.write_text(json.dumps(applied), encoding="utf-8")
                code, text = quiet(bpbuild.main, ["--data", str(applied_path), "--audience", "customer",
                                                  "--out", str(root / "customer.html"), "--no-product-icons"])
                self.assertEqual(code, 0, text)
                self.assertNotIn(marker, (root / "customer.html").read_text(encoding="utf-8"))
                self.assertEqual((path.read_bytes(), bp_path.read_bytes()), originals)

    def test_reused_sap_source_carries_every_journey(self):
        bp = {"domains": [{"id": "D1", "name": "Finance", "systems": ["SAP ECC"]},
                          {"id": "D2", "name": "Procurement", "systems": ["SAP ECC"], "visibility": "internal"}]}
        model = seed.seed(bp, lib.load_patterns(), lib.load_canon())
        self.assertEqual(len(model["sources"]), 1)
        self.assertEqual(model["sources"][0]["journeys"], ["D1", "D2"])
        self.assertTrue(lib.private_content(model["sources"][0], bp))
        self.assertEqual(lib.customer_ontology(model, bp)["sources"], [])

    def test_unknown_path_does_not_invent_an_item_or_binding(self):
        model = mini()
        model["sources"][0]["path"] = "not-a-selected-route"
        rep = lib.Rep()
        first = lib.normalize(model, None, rep)
        self.assertTrue(rep.warnings)
        for result in (first, lib.normalize(first)):
            self.assertIsNone(result["sources"][0]["item"])
            self.assertEqual(result["stats"]["bound"], 0)
            for entity in result["entity_types"]:
                self.assertIsNone(entity["binding"]["table"])
                self.assertIsNone(entity["binding"]["item"])

    def test_candidate_and_unscheduled_defaults_are_source_qualified(self):
        model, _ = self.selected()
        model["sources"][0].update(name="SAP Ariba", system="SAP Ariba", path="unresolved", item=None)
        model["sources"][0].pop("status")
        model["sources"][0].pop("route_assessment")
        first = lib.normalize(model)
        with self.subTest(field="status"):
            self.assertEqual(first["sources"][0]["status"], "later")
        first["sources"][0]["route_assessment"]["candidate_path"] = "mirroring"
        second = lib.normalize(first)
        with self.subTest(field="candidate_path"):
            self.assertIsNone(second["sources"][0]["route_assessment"]["candidate_path"])

    def test_route_diagnostics_preserve_good_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for kind in ("unknown", "unsupported", "malformed-object", "malformed-status", "malformed-refs"):
                with self.subTest(kind=kind):
                    model, bp = self.selected()
                    record = model["sources"][0]["route_assessment"]["prerequisites"]["fabric_capacity"]
                    if kind in ("unknown", "unsupported"):
                        record["status"] = kind
                    elif kind == "malformed-object":
                        model["sources"][0]["route_assessment"] = []
                    elif kind == "malformed-status":
                        record["status"] = "ready"
                    else:
                        record["src"] = [{}]
                    path, bp_path = root / "input.json", root / "bp.json"
                    path.write_text(json.dumps(model), encoding="utf-8")
                    bp_path.write_text(json.dumps(bp), encoding="utf-8")
                    originals = path.read_bytes(), bp_path.read_bytes()
                    out = root / kind
                    args = ["--ontology", str(path), "--blueprint", str(bp_path), "--out-dir", str(out)]
                    code, text = quiet(build.main, args)
                    if kind in ("unknown", "unsupported"):
                        self.assertEqual(code, 0, text)
                        self.assertTrue(json.loads(text)["warnings"])
                        before = {file.name: file.read_bytes() for file in out.iterdir()}
                        code, text = quiet(build.main, args)
                        self.assertEqual(code, 0, text)
                        self.assertEqual(before, {file.name: file.read_bytes() for file in out.iterdir()})
                        self.assertTrue(all(b"\r\n" not in content for content in before.values()))
                        code, text = quiet(build.main, args + ["--strict"])
                        self.assertEqual(code, 1, text)
                        self.assertEqual(json.loads(text)["files"], {})
                        self.assertEqual(before, {file.name: file.read_bytes() for file in out.iterdir()})
                        args[-1] = str(root / (kind + "-new"))
                        code, text = quiet(build.main, args + ["--strict"])
                        self.assertEqual(code, 1, text)
                        self.assertFalse(Path(args[-1]).exists())
                    else:
                        self.assertEqual(code, 1, text)
                        self.assertTrue(json.loads(text)["errors"])
                        self.assertEqual(json.loads(text)["files"], {})
                        self.assertFalse(out.exists())
                        out.mkdir()
                        (out / "ontology.md").write_bytes(b"prior good output\n")
                        code, text = quiet(build.main, args)
                        self.assertEqual(code, 1, text)
                        self.assertEqual((out / "ontology.md").read_bytes(), b"prior good output\n")
                    self.assertEqual((path.read_bytes(), bp_path.read_bytes()), originals)


class ProcessGroundingRawBoundary(unittest.TestCase):
    marker = "SYNTHETIC_G60_PRIVATE"
    process_files = ("ontology.normalized.json", "ontology.ttl", "ontology.md", "data-agents.md", "data-products.md")
    malformed = ("src-string", "src-nested", "missing-src", "status", "record", "prerequisites", "assessment", "content-src")

    @classmethod
    def fixture(cls, private=False, malformed=None):
        model, estate = ProcessGrounding().selected()
        model["schema"] = lib.SCHEMA
        model["meta"].update(short="Caldova", date="2026-11-17")
        source = model["sources"][0]
        source["owner"] = cls.marker + " owner"
        if private:
            source["internal"] = True
        assessment = source["route_assessment"]
        record = assessment["prerequisites"]["fabric_capacity"]
        record["note"] = cls.marker + " prerequisite note"
        if malformed == "src-string":
            record["src"] = "ESTATE-1"
        elif malformed == "src-nested":
            record["src"] = [["ESTATE-1"]]
        elif malformed == "missing-src":
            record.pop("src")
        elif malformed == "status":
            record["status"] = cls.marker
        elif malformed == "record":
            assessment["prerequisites"]["fabric_capacity"] = [record]
        elif malformed == "prerequisites":
            assessment["prerequisites"] = [assessment["prerequisites"]]
        elif malformed == "assessment":
            source["route_assessment"] = [assessment]
        elif malformed == "content-src":
            record["content_src"] = cls.marker
        bp = CustomerPrivacy().blueprint()
        bp["evidence"] += estate["evidence"]
        return model, bp

    @staticmethod
    def call(function, args):
        output, error = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(error):
            code = function(list(map(str, args)))
        return code, output.getvalue(), error.getvalue()

    def assert_rejected(self, code, output, error, *, customer_wrapper=False):
        if customer_wrapper:
            self.assertEqual(code, 2, output + error)
            self.assertEqual(output, "")
            self.assertEqual(error, "ERROR: Customer build failed; no success receipt; inspect target\n")
        else:
            self.assertNotEqual(code, 0, "malformed raw assessment was accepted")
            self.assertIn("route_assessment", output + error)
        self.assertNotIn(self.marker, output + error, "diagnostics disclosed private payload or input path")

    def test_raw_validator_is_pure_and_does_not_assess_or_default(self):
        validate = getattr(lib, "validate_route_assessments", None)
        self.assertTrue(callable(validate), "one shared pure raw-assessment validator is required")
        for kind in (None, *self.malformed):
            with self.subTest(kind=kind):
                model, _ = self.fixture(True, kind)
                before = copy.deepcopy(model)
                rep = lib.Rep()
                self.assertEqual(validate(model, rep), kind is None)
                self.assertEqual(bool(rep.errors), kind is not None)
                self.assertEqual(rep.warnings, [])
                self.assertNotIn(self.marker, json.dumps(rep.errors))
                self.assertEqual(model, before)
        model, _ = self.fixture()
        model["sources"][0].pop("route_assessment")
        before = copy.deepcopy(model)
        self.assertTrue(validate(model, lib.Rep()), "missing legacy assessment is not a malformed authored object")
        self.assertEqual(model, before)

    def test_process_build_rejects_public_and_private_raw_shapes_before_projection(self):
        for audience in ("internal", "customer"):
            for private in (False, True):
                for kind in self.malformed:
                    with self.subTest(audience=audience, private=private, kind=kind), tempfile.TemporaryDirectory() as directory:
                        root = Path(directory)
                        model, bp = self.fixture(private, kind)
                        source, context = root / (self.marker + ".json"), root / "bp.json"
                        source.write_text(json.dumps(model), encoding="utf-8")
                        context.write_text(json.dumps(bp), encoding="utf-8")
                        originals = source.read_bytes(), context.read_bytes()
                        out = root / "output"
                        args = ["--ontology", source, "--blueprint", context, "--out-dir", out, "--audience", audience]
                        for existing in (False, True):
                            if existing:
                                out.mkdir(exist_ok=True)
                                for name in self.process_files:
                                    (out / name).write_bytes(b"prior good output\n")
                            code, output, error = self.call(build.main, args)
                            self.assertEqual(code, 1, output + error)
                            summary = json.loads(output)
                            self.assertEqual(summary["files"], {})
                            self.assertTrue(summary["errors"])
                            self.assertNotIn("ontology is internal-only", summary["errors"])
                            self.assert_rejected(code, output, error)
                            if existing:
                                self.assertTrue(all((out / name).read_bytes() == b"prior good output\n" for name in self.process_files))
                            else:
                                self.assertFalse(out.exists())
                        self.assertEqual((source.read_bytes(), context.read_bytes()), originals)

    def test_blueprint_cli_rejects_raw_shapes_before_normalisation_and_customer_scrub(self):
        for audience in ("internal", "customer"):
            for private in (False, True):
                for kind in ("src-string", "status", "record", "content-src"):
                    with self.subTest(audience=audience, private=private, kind=kind), tempfile.TemporaryDirectory() as directory:
                        root = Path(directory)
                        model, bp = self.fixture(private, kind)
                        bp["ontology"] = model
                        source = root / (self.marker + ".json")
                        source.write_text(json.dumps(bp), encoding="utf-8")
                        original = source.read_bytes()
                        out = root / "output"
                        paths = [out / name for name in ("blueprint.html", "blueprint.json", "report.json")]
                        args = ["--data", source, "--audience", audience, "--out", paths[0],
                                "--save-normalized", paths[1], "--report", paths[2], "--no-product-icons"]
                        for existing in (False, True):
                            if existing:
                                out.mkdir(exist_ok=True)
                                for path in paths:
                                    path.write_bytes(b"prior good output\n")
                            code, output, error = self.call(bpbuild.main, args)
                            self.assert_rejected(code, output, error)
                            if existing:
                                self.assertTrue(all(path.read_bytes() == b"prior good output\n" for path in paths))
                            else:
                                self.assertFalse(out.exists())
                        self.assertEqual(source.read_bytes(), original)

    def test_direct_customer_and_normalise_reject_before_mutating_raw_shapes(self):
        for kind in self.malformed:
            for private in (False, True):
                model, bp = self.fixture(private, kind)
                bp["ontology"] = model
                before = copy.deepcopy(bp)
                with self.subTest(kind=kind, private=private, operation="customer_version"):
                    with self.assertRaisesRegex(ValueError, "route_assessment") as raised:
                        bpbuild.customer_version(bp, bpbuild.Report())
                    self.assertNotIn(self.marker, str(raised.exception))
                    self.assertEqual(bp, before)
                with self.subTest(kind=kind, private=private, operation="normalise"):
                    rep = bpbuild.Report()
                    bpbuild.normalise(bp, rep)
                    self.assertTrue(rep.errors)
                    self.assertNotIn(self.marker, json.dumps(rep.errors))
                    self.assertEqual(bp, before)

    def test_core_wrapper_rejects_embedded_and_separate_raw_shapes_before_mkdir(self):
        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "g60_raw_wrapper")
        for audience in ("internal", "customer"):
            for private in (False, True):
                for separate in (False, True):
                    with self.subTest(audience=audience, private=private, separate=separate), tempfile.TemporaryDirectory() as directory:
                        root = Path(directory)
                        model, bp = self.fixture(private, "src-string")
                        source, ontology = root / (self.marker + ".json"), root / "model.json"
                        if not separate:
                            bp["ontology"] = model
                        source.write_text(json.dumps(bp), encoding="utf-8")
                        ontology.write_text(json.dumps(model), encoding="utf-8")
                        originals = source.read_bytes(), ontology.read_bytes()
                        out = root / "output"
                        args = ["--data", source, "--out-dir", out, "--audience", audience, "--no-identity"]
                        if separate:
                            args += ["--ontology", ontology]
                        code, output, error = self.call(wrapper.main, args)
                        self.assert_rejected(code, output, error, customer_wrapper=audience == "customer")
                        self.assertFalse(out.exists())
                        out.mkdir()
                        good = out / "Caldova - Frontier Company Blueprint.html"
                        good.write_bytes(b"prior good output\n")
                        code, output, error = self.call(wrapper.main, args)
                        # Customer target reuse may refuse before raw validation;
                        # the absent-target call and direct tests cover that gate.
                        self.assert_rejected(code, output, error, customer_wrapper=audience == "customer")
                        self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()}, {good.name: b"prior good output\n"})
                        self.assertEqual((source.read_bytes(), ontology.read_bytes()), originals)

    def test_authoritative_combined_route_rejects_raw_assessment_first(self):
        from tests.unit.test_finops_baseline import DAY, example

        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "g60_raw_combined_wrapper")
        for private in (False, True):
            for separate in (False, True):
                with self.subTest(private=private, separate=separate), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    model, bp = self.fixture(private, "src-string")
                    source, ontology, baseline = root / (self.marker + ".json"), root / "model.json", root / "baseline.json"
                    if not separate:
                        bp["ontology"] = model
                    for path, document in ((source, bp), (ontology, model), (baseline, example())):
                        path.write_text(json.dumps(document), encoding="utf-8")
                    originals = [path.read_bytes() for path in (source, ontology, baseline)]
                    out = root / "output"
                    args = ["--data", source, "--out-dir", out, "--audience", "customer", "--no-identity",
                            "--agent-finops", baseline, "--as-of", DAY.isoformat(), "--acknowledge-finops-preview"]
                    if separate:
                        args += ["--ontology", ontology]
                    code, output, error = self.call(wrapper.main, args)
                    self.assert_rejected(code, output, error, customer_wrapper=True)
                    self.assertFalse(out.exists())
                    self.assertEqual([path.read_bytes() for path in (source, ontology, baseline)], originals)
                    with self.assertRaisesRegex(ValueError, "route_assessment") as raised:
                        bpbuild.agent_finops_preflight(dict(bp, ontology=model), baselines=[str(baseline)], as_of=DAY,
                                                      audience="customer", acknowledge_finops_preview=True)
                    self.assertNotIn(self.marker, str(raised.exception))

    def test_valid_customer_projection_preserves_owner_selection_and_omits_private_source(self):
        for private in (False, True):
            with self.subTest(private=private):
                model, bp = self.fixture(private)
                bp["ontology"] = model
                before = copy.deepcopy(bp)
                projected = bpbuild.customer_version(bp, bpbuild.Report())
                if private:
                    self.assertEqual(projected["ontology"]["sources"], [])
                    self.assertNotIn(self.marker, json.dumps(projected))
                else:
                    self.assertEqual(projected["ontology"]["sources"][0]["route_assessment"]["state"], "owner_confirmed")
                self.assertEqual(bp, before)


class ProcessGroundingProjectionReview(unittest.TestCase):
    marker = "SYNTHETIC_G60_REVIEW_PRIVATE"
    call = staticmethod(ProcessGroundingRawBoundary.call)

    def empty_fixture(self, status, location):
        model, bp = ProcessGroundingRawBoundary.fixture()
        assessment = model["sources"][0]["route_assessment"]
        assessment["prerequisites"]["fabric_capacity"]["status"] = status
        if location == "prerequisite":
            assessment["prerequisites"]["fabric_capacity"]["src"] = []
        else:
            assessment["src"] = []
        bp["ontology"] = model
        return model, bp

    def test_empty_valid_references_survive_direct_customer_projection(self):
        for status in ("unknown", "confirmed", "unsupported"):
            for location in ("prerequisite", "assessment"):
                with self.subTest(status=status, location=location):
                    model, bp = self.empty_fixture(status, location)
                    before = copy.deepcopy(bp)
                    direct = lib.normalize(model, bp)
                    expected = "owner_confirmed" if status == "confirmed" and location == "assessment" else "conditional"
                    self.assertEqual(direct["sources"][0]["route_assessment"]["state"], expected)
                    try:
                        projected = bpbuild.customer_version(bp, bpbuild.Report())
                    except KeyError as error:
                        self.fail(f"valid empty reference list caused customer projection to crash: {error}")
                    actual = projected["ontology"]["sources"][0]["route_assessment"]
                    self.assertEqual(actual["state"], expected)
                    self.assertEqual(actual["src"], model["sources"][0]["route_assessment"]["src"])
                    self.assertEqual(actual["prerequisites"]["fabric_capacity"]["src"],
                                     model["sources"][0]["route_assessment"]["prerequisites"]["fabric_capacity"]["src"])
                    self.assertEqual(bp, before)

    def test_empty_valid_references_survive_real_customer_clis(self):
        for status in ("unknown", "confirmed", "unsupported"):
            for location in ("prerequisite", "assessment"):
                with self.subTest(status=status, location=location), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    model, bp = self.empty_fixture(status, location)
                    source, ontology = root / "bp.json", root / "ontology.json"
                    source.write_text(json.dumps(bp), encoding="utf-8")
                    ontology.write_text(json.dumps(model), encoding="utf-8")
                    originals = source.read_bytes(), ontology.read_bytes()
                    code, text, error = self.call(build.main, ["--ontology", ontology, "--blueprint", source,
                                                              "--audience", "customer", "--out-dir", root / "process"])
                    self.assertEqual(code, 0, text + error)
                    args = ["--data", source, "--audience", "customer", "--out", root / "bp.html",
                            "--save-normalized", root / "customer.json", "--no-product-icons"]
                    try:
                        code, text, error = self.call(bpbuild.main, args)
                    except KeyError as error:
                        self.fail(f"real Blueprint CLI crashed for a valid empty reference list: {error}")
                    self.assertEqual(code, 0, text + error)
                    projected = json.loads((root / "customer.json").read_text(encoding="utf-8"))["ontology"]
                    expected = lib.normalize(model, bp)["sources"][0]["route_assessment"]
                    self.assertEqual(projected["sources"][0]["route_assessment"]["state"], expected["state"])
                    self.assertEqual(projected["sources"][0]["route_assessment"]["src"], expected["src"])
                    self.assertEqual(projected["sources"][0]["route_assessment"]["prerequisites"]["fabric_capacity"]["src"],
                                     expected["prerequisites"]["fabric_capacity"]["src"])
                    self.assertEqual((source.read_bytes(), ontology.read_bytes()), originals)

    def test_empty_content_references_are_preserved_not_reinterpreted(self):
        model, bp = self.empty_fixture("confirmed", "prerequisite")
        assessment = model["sources"][0]["route_assessment"]
        assessment["content_src"] = []
        assessment["prerequisites"]["fabric_capacity"]["content_src"] = []
        try:
            projected = bpbuild.customer_version(bp, bpbuild.Report())
        except KeyError as error:
            self.fail(f"valid empty provenance references caused projection to crash: {error}")
        actual = projected["ontology"]["sources"][0]["route_assessment"]
        self.assertEqual(actual["content_src"], [])
        self.assertEqual(actual["prerequisites"]["fabric_capacity"]["content_src"], [])
        self.assertEqual(actual["state"], "conditional")

    def domain_fixture(self):
        model, bp = ProcessGroundingRawBoundary.fixture()
        model["namespaces"][1].update(name="Current service grouping", owner="Current service owner")
        legacy = {"id": "core", "fabric_domain": "Recorded shared estate", "governance_domain": "Data domain",
                  "owner": "Recorded data owner", "note": "Recorded workshop domain choice"}
        model["domains"] = [
            legacy,
            {"id": "svc", "origin": "derived", "fabric_domain": "Stale grouping",
             "governance_domain": "Stale derived label", "owner": "Stale owner", "note": "Stale generated cache"},
            {"id": "private-domain", "namespace": "private-ns", "note": self.marker + " linked domain"},
            {"id": "nested-domain", "fabric_domain": "Retained public grouping",
             "note": {"text": self.marker + " nested note", "src": ["G59-P5"], "content_src": ["private28"]}},
        ]
        model["namespaces"].append({"id": "private-ns", "visibility": "internal", "owner": self.marker + " owner"})
        bp["ontology"] = model
        return model, bp, copy.deepcopy(legacy)

    def test_authored_domains_survive_both_audiences_and_roundtrips(self):
        for audience in ("internal", "customer"):
            with self.subTest(audience=audience):
                model, bp, legacy = self.domain_fixture()
                before = copy.deepcopy(model)
                normalized = lib.normalize(model, bp)
                if audience == "customer":
                    normalized = bpbuild.customer_version(dict(bp, ontology=normalized), bpbuild.Report())["ontology"]
                rows = {row["id"]: row for row in normalized["domains"]}
                self.assertEqual(rows["core"], legacy)
                again = lib.normalize(normalized, bp if audience == "internal" else lib.customer_context(bp))
                if audience == "customer":
                    again = bpbuild.customer_version(dict(lib.customer_context(bp), ontology=again), bpbuild.Report())["ontology"]
                self.assertEqual(next(row for row in again["domains"] if row["id"] == "core"), legacy)
                self.assertEqual(model, before)

    def test_only_derived_domains_refresh(self):
        model, bp, legacy = self.domain_fixture()
        for audience in ("internal", "customer"):
            with self.subTest(audience=audience):
                normalized = lib.normalize(model, bp)
                if audience == "customer":
                    normalized = bpbuild.customer_version(dict(bp, ontology=normalized), bpbuild.Report())["ontology"]
                rows = {row["id"]: row for row in normalized["domains"]}
                self.assertEqual(rows["core"], legacy)
                self.assertEqual(rows["svc"]["fabric_domain"], "Current service grouping")
                self.assertEqual(rows["svc"]["owner"], "Current service owner")
                self.assertEqual(rows["svc"]["origin"], "derived")
                self.assertNotIn("note", rows["svc"])

    def test_domain_projection_retains_public_rows_but_not_private_dependencies_or_nested_notes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            model, bp, legacy = self.domain_fixture()
            source, ontology = root / "bp.json", root / "model.json"
            source.write_text(json.dumps(bp), encoding="utf-8")
            ontology.write_text(json.dumps(model), encoding="utf-8")
            code, text, error = self.call(build.main, ["--ontology", ontology, "--blueprint", source,
                                                      "--audience", "customer", "--out-dir", root / "customer"])
            self.assertEqual(code, 0, text + error)
            projected = json.loads((root / "customer/ontology.normalized.json").read_text(encoding="utf-8"))
            rows = {row["id"]: row for row in projected["domains"]}
            self.assertEqual(rows["core"], legacy)
            self.assertNotIn("private-domain", rows)
            self.assertIn("nested-domain", rows)
            self.assertNotIn("note", rows["nested-domain"])
            for file in (root / "customer").iterdir():
                self.assertNotIn(self.marker, file.read_text(encoding="utf-8"), file.name)
            code, text, error = self.call(bpbuild.main, ["--data", source, "--audience", "customer",
                                                        "--out", root / "customer.html", "--no-product-icons"])
            self.assertEqual(code, 0, text + error)
            self.assertNotIn(self.marker, (root / "customer.html").read_text(encoding="utf-8"))

    def test_reserved_citation_validator_is_separate_pure_and_idempotent(self):
        validate = getattr(lib, "validate_reserved_citations", None)
        self.assertTrue(callable(validate), "raw reserved citation collisions need their own pure validator")
        current = [row for row in lib.load_canon()["sources"] if row["id"].startswith("G59-")]
        for canonical in current:
            for private in (False, True):
                with self.subTest(identity=canonical["id"], private=private):
                    model, _ = ProcessGroundingRawBoundary.fixture()
                    collision = dict(canonical, title=self.marker + " different fact")
                    if private:
                        collision["internal"] = True
                    model["sources_doc"] = [collision]
                    before = copy.deepcopy(model)
                    self.assertTrue(lib.validate_route_assessments(model, lib.Rep()), "citation validation is not route-shape validation")
                    rep = lib.Rep()
                    self.assertFalse(validate(model, rep))
                    self.assertTrue(any("citation collision" in error for error in rep.errors))
                    self.assertNotIn(self.marker, json.dumps(rep.errors))
                    self.assertEqual(model, before)
        model, bp = ProcessGroundingRawBoundary.fixture()
        model["sources_doc"] = copy.deepcopy(current)
        before = copy.deepcopy(model)
        self.assertTrue(validate(model, lib.Rep()), "identical legitimate reserved records remain valid")
        self.assertTrue(validate(model, lib.Rep()))
        self.assertEqual(model, before)
        first = lib.normalize(model, bp)
        second = lib.normalize(first, bp)
        self.assertEqual(first["sources_doc"], current)
        self.assertEqual(second["sources_doc"], current)
        missing, _ = ProcessGroundingRawBoundary.fixture()
        before = copy.deepcopy(missing)
        self.assertTrue(validate(missing, lib.Rep()))
        self.assertEqual(missing, before, "preflight must not append missing canon citations")

    def test_raw_reserved_collision_rejected_before_projection_and_output(self):
        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "g60_citation_wrapper")
        canonical = next(row for row in lib.load_canon()["sources"] if row["id"] == "G59-P1")
        for private in (False, True):
            for audience in ("internal", "customer"):
                with self.subTest(private=private, audience=audience), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    model, bp = ProcessGroundingRawBoundary.fixture()
                    collision = dict(canonical, title=self.marker + " collision", note=self.marker + " note")
                    if private:
                        collision["internal"] = True
                    model["sources_doc"] = [collision]
                    bp["ontology"] = model
                    source, ontology = root / (self.marker + ".json"), root / "model.json"
                    source.write_text(json.dumps(bp), encoding="utf-8")
                    ontology.write_text(json.dumps(model), encoding="utf-8")
                    originals = source.read_bytes(), ontology.read_bytes()
                    for entry in ("process", "blueprint", "wrapper-embedded", "wrapper-separate"):
                        with self.subTest(entry=entry):
                            out = root / entry
                            if entry == "process":
                                function = build.main
                                args = ["--ontology", ontology, "--blueprint", source, "--audience", audience, "--out-dir", out]
                            elif entry == "blueprint":
                                function = bpbuild.main
                                args = ["--data", source, "--audience", audience, "--out", out / "bp.html",
                                        "--save-normalized", out / "bp.json", "--report", out / "report.json", "--no-product-icons"]
                            else:
                                function = wrapper.main
                                args = ["--data", source, "--audience", audience, "--out-dir", out, "--no-identity"]
                                if entry == "wrapper-separate":
                                    clean = root / "clean.json"
                                    clean.write_text(json.dumps({key: value for key, value in bp.items() if key != "ontology"}), encoding="utf-8")
                                    args[1] = clean
                                    args += ["--ontology", ontology]
                            for existing in (False, True):
                                if existing:
                                    out.mkdir(exist_ok=True)
                                    (out / "prior-good.txt").write_bytes(b"prior good output\n")
                                code, text, error = self.call(function, args)
                                if audience == "customer" and entry.startswith("wrapper-"):
                                    self.assertEqual(code, 2, text + error)
                                    self.assertEqual(text, "")
                                    self.assertEqual(error, "ERROR: Customer build failed; no success receipt; inspect target\n")
                                else:
                                    self.assertNotEqual(code, 0, "raw reserved citation collision was filtered away")
                                    self.assertIn("citation collision", text + error)
                                self.assertNotIn(self.marker, text + error)
                                if entry == "process":
                                    self.assertEqual(json.loads(text)["files"], {})
                                if existing:
                                    self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()}, {"prior-good.txt": b"prior good output\n"})
                                else:
                                    self.assertFalse(out.exists())
                    self.assertEqual((source.read_bytes(), ontology.read_bytes()), originals)

    def test_identical_reserved_citations_retain_provenance_without_becoming_collisions(self):
        canonical = next(row for row in lib.load_canon()["sources"] if row["id"] == "G59-P1")
        for metadata in ({"internal": True}, {"visibility": "internal"}, {"content_src": ["private28"]}):
            with self.subTest(metadata=metadata):
                model, bp = ProcessGroundingRawBoundary.fixture()
                record = dict(canonical, **metadata)
                model["sources_doc"] = [record]
                before = copy.deepcopy(model)
                rep = lib.Rep()
                self.assertTrue(lib.validate_reserved_citations(model, rep), "privacy metadata does not change the canonical fact")
                self.assertEqual(rep.errors, [])
                self.assertEqual(model, before)
                normalized = lib.normalize(model, bp)
                retained = next(row for row in normalized["sources_doc"] if row["id"] == canonical["id"])
                for key, value in record.items():
                    self.assertEqual(retained[key], value)
                bp["ontology"] = normalized
                projected = bpbuild.customer_version(bp, bpbuild.Report())
                current = next(row for row in projected["ontology"]["sources_doc"] if row["id"] == canonical["id"])
                self.assertEqual(current, canonical, "only the known public fact is re-derived, never private annotations")

    def test_direct_blueprint_rejects_raw_reserved_collision_without_mutation(self):
        canonical = next(row for row in lib.load_canon()["sources"] if row["id"] == "G59-P1")
        for private in (False, True):
            model, bp = ProcessGroundingRawBoundary.fixture()
            model["sources_doc"] = [dict(canonical, title=self.marker, internal=private)]
            bp["ontology"] = model
            before = copy.deepcopy(bp)
            with self.subTest(private=private, operation="customer_version"):
                with self.assertRaisesRegex(ValueError, "citation collision") as raised:
                    bpbuild.customer_version(bp, bpbuild.Report())
                self.assertNotIn(self.marker, str(raised.exception))
                self.assertEqual(bp, before)
            with self.subTest(private=private, operation="normalise"):
                rep = bpbuild.Report()
                bpbuild.normalise(bp, rep)
                self.assertTrue(any("citation collision" in error for error in rep.errors))
                self.assertNotIn(self.marker, json.dumps(rep.errors))
                self.assertEqual(bp, before)


class ProcessGroundingDomainPrivacyReview(unittest.TestCase):
    marker = "SYNTHETIC_G60_DOMAIN_PRIVATE"
    call = staticmethod(ProcessGroundingRawBoundary.call)

    @classmethod
    def fixture(cls, field="content_src", refs=None):
        model, bp = ProcessGroundingRawBoundary.fixture()
        refs = ["private28", "G59-P5"] if refs is None else list(refs)
        restricted = "private28" in refs
        label = cls.marker if restricted else "Public recorded"
        row = {"id": "core", "fabric_domain": label + " grouping", "governance_domain": "Data domain",
               "owner": label + " owner", "note": label + " note", field: refs}
        if field == "content_src":
            row["src"] = ["G59-P5"]
        model["domains"] = [row]
        bp["ontology"] = model
        return model, bp

    def test_domain_references_are_independent_contributors_in_either_order(self):
        cases = (["private28", "G59-P5"], ["G59-P5", "private28"], ["private28"],
                 ["G59-P5"], [], ["unknown-domain-reference"], ["unknown-domain-reference", "G59-P5"],
                 ["private28", "unknown-domain-reference"])
        for field in ("src", "content_src"):
            for refs in cases:
                with self.subTest(field=field, refs=refs):
                    model, bp = self.fixture(field, refs)
                    before = copy.deepcopy(bp)
                    projected = bpbuild.customer_version(bp, bpbuild.Report())
                    text = json.dumps(projected)
                    if "private28" in refs:
                        self.assertNotIn(self.marker, text)
                        rows = {row["id"]: row for row in projected["ontology"]["domains"]}
                        if "core" in rows:
                            self.assertEqual(rows["core"]["origin"], "derived")
                            self.assertNotIn("note", rows["core"], "current derivation must not copy a hidden authored note back")
                    else:
                        actual = next(row for row in projected["ontology"]["domains"] if row["id"] == "core")
                        self.assertEqual(actual, model["domains"][0], "public/empty/unknown references retain the existing draft contract")
                    self.assertEqual(bp, before)

    def test_content_src_keeps_its_existing_meaning_and_recorded_private_lineage_cannot_be_diluted(self):
        for content in ([], ["G59-P5"], ["unknown-domain-reference"]):
            with self.subTest(content=content):
                model, bp = self.fixture("src", ["G59-P5"])
                model["domains"][0].update(src=["private28"], content_src=content)
                projected = bpbuild.customer_version(bp, bpbuild.Report())
                actual = next(row for row in projected["ontology"]["domains"] if row["id"] == "core")
                self.assertEqual(actual, model["domains"][0], "content_src, when present, is the separate content ancestry")
        for field in ("src", "content_src"):
            with self.subTest(recorded_lineage=field):
                model, bp = self.fixture("src", ["G59-P5"])
                row = model["domains"][0]
                row["note"] = self.marker
                row["content_origins"] = [{field: ["G59-P5", "private28"]}]
                before = copy.deepcopy(bp)
                projected = bpbuild.customer_version(bp, bpbuild.Report())
                self.assertNotIn(self.marker, json.dumps(projected))
                self.assertEqual(bp, before)
                with tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    source, ontology = root / "bp.json", root / "model.json"
                    source.write_text(json.dumps(bp), encoding="utf-8")
                    ontology.write_text(json.dumps(model), encoding="utf-8")
                    originals = source.read_bytes(), ontology.read_bytes()
                    code, text, error = self.call(build.main, ["--ontology", ontology, "--blueprint", source,
                                                              "--audience", "customer", "--out-dir", root / "process"])
                    self.assertEqual(code, 0, text + error)
                    for file in (root / "process").iterdir():
                        self.assertNotIn(self.marker, file.read_text(encoding="utf-8"), file.name)
                    code, text, error = self.call(bpbuild.main, ["--data", source, "--audience", "customer",
                                                                "--out", root / "bp.html", "--save-normalized", root / "customer.json",
                                                                "--no-product-icons"])
                    self.assertEqual(code, 0, text + error)
                    for name in ("bp.html", "customer.json"):
                        self.assertNotIn(self.marker, (root / name).read_text(encoding="utf-8"), name)
                    self.assertEqual((source.read_bytes(), ontology.read_bytes()), originals)

    def test_nested_note_and_namespace_entity_ancestry_remain_private(self):
        for kind in ("nested-note", "namespace", "entity", "entity-namespace", "entity-source"):
            with self.subTest(kind=kind):
                model, bp = self.fixture("src", ["G59-P5"])
                row = model["domains"][0]
                if kind == "nested-note":
                    row["note"] = {"text": self.marker, "src": ["G59-P5"],
                                   "content_src": ["G59-P5", "private28"]}
                else:
                    row["note"] = self.marker
                    if kind == "namespace":
                        row["namespace"] = "core"
                        model["namespaces"][0].update(owner=self.marker, src=["G59-P5", "private28"])
                    else:
                        row["entities"] = ["Asset"]
                        if kind == "entity":
                            model["entity_types"][0].update(description=self.marker, src=["G59-P5", "private28"])
                        elif kind == "entity-namespace":
                            model["namespaces"][0].update(owner=self.marker, content_src=["private28", "G59-P5"])
                        else:
                            model["sources"][0].update(content_src=["G59-P5", "private28"], owner=self.marker)
                before = copy.deepcopy(bp)
                projected = bpbuild.customer_version(bp, bpbuild.Report())
                self.assertNotIn(self.marker, json.dumps(projected))
                self.assertEqual(bp, before)
                with tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    source, ontology = root / "bp.json", root / "model.json"
                    source.write_text(json.dumps(bp), encoding="utf-8")
                    ontology.write_text(json.dumps(model), encoding="utf-8")
                    originals = source.read_bytes(), ontology.read_bytes()
                    code, text, error = self.call(build.main, ["--ontology", ontology, "--blueprint", source,
                                                              "--audience", "customer", "--out-dir", root / "process"])
                    self.assertEqual(code, 0, text + error)
                    for file in (root / "process").iterdir():
                        self.assertNotIn(self.marker, file.read_text(encoding="utf-8"), file.name)
                    code, text, error = self.call(bpbuild.main, ["--data", source, "--audience", "customer",
                                                                "--out", root / "bp.html", "--save-normalized", root / "customer.json",
                                                                "--no-product-icons"])
                    self.assertEqual(code, 0, text + error)
                    for name in ("bp.html", "customer.json"):
                        self.assertNotIn(self.marker, (root / name).read_text(encoding="utf-8"), name)
                    self.assertEqual((source.read_bytes(), ontology.read_bytes()), originals)

    def test_mixed_domain_contributors_are_private_in_real_customer_exports(self):
        for field in ("src", "content_src"):
            for refs in (["private28", "G59-P5"], ["G59-P5", "private28"]):
                for normalized in (False, True):
                    with self.subTest(field=field, refs=refs, normalized=normalized), tempfile.TemporaryDirectory() as directory:
                        root = Path(directory)
                        model, bp = self.fixture(field, refs)
                        if normalized:
                            model = lib.normalize(model, bp)
                            bp["ontology"] = model
                        source, ontology = root / "bp.json", root / "model.json"
                        source.write_text(json.dumps(bp), encoding="utf-8")
                        ontology.write_text(json.dumps(model), encoding="utf-8")
                        originals = source.read_bytes(), ontology.read_bytes()
                        code, text, error = self.call(build.main, ["--ontology", ontology, "--blueprint", source,
                                                                  "--audience", "customer", "--out-dir", root / "process"])
                        self.assertEqual(code, 0, text + error)
                        for file in (root / "process").iterdir():
                            self.assertNotIn(self.marker, file.read_text(encoding="utf-8"), file.name)
                        code, text, error = self.call(bpbuild.main, ["--data", source, "--audience", "customer",
                                                                    "--out", root / "bp.html", "--save-normalized", root / "customer.json",
                                                                    "--no-product-icons"])
                        self.assertEqual(code, 0, text + error)
                        for name in ("bp.html", "customer.json"):
                            self.assertNotIn(self.marker, (root / name).read_text(encoding="utf-8"), name)
                        self.assertEqual((source.read_bytes(), ontology.read_bytes()), originals)


class ProcessGroundingOwnerReview(unittest.TestCase):
    call = staticmethod(ProcessGroundingRawBoundary.call)
    placeholders = (None, "", "   ", "TBD", " t.b.d. ", "TBC", "N/A", " n / a ", "N.A.", "na",
                    "Not applicable", "NOT-APPLICABLE", "none", "null", "unknown", "unassigned",
                    "Owner to confirm", " owner: TO   CONFIRM ", "OWNER—TO—CONFIRM",
                    "[Owner to be confirmed]", "SAP Data Owner (to be confirmed)", "Owner to be assigned",
                    "Owner pending", "Pending owner", "--")
    named_roles = ("SAP data owner", "  Chief Data Officer  ", "Accountable service owner",
                   "Owner of Confirmation Controls", "Pending Orders Process Owner",
                   "N/A data cleanup owner", "Responsable données – propriétaire SAP")

    @staticmethod
    def fixture(owner):
        model, bp = ProcessGroundingRawBoundary.fixture()
        model["sources"][0]["owner"] = owner
        model["entity_types"][0].pop("timeseries")
        for entity in model["entity_types"]:
            entity["binding"] = {"layer": "silver", "item": "lakehouse", "table": "recorded." + entity["id"]}
        model["data_products"] = [{"id": "DP-OWNER", "name": "Synthetic route product",
                                   "entities": ["Asset", "WorkOrder"], "owner": "Synthetic product owner",
                                   "purpose": "Synthetic process handover", "uses": [{"use": "analytics"}],
                                   "access": "Synthetic request process", "quality": "Synthetic profile completed"}]
        model["readiness"] = [{"id": "F-06", "item": "Recorded route decision", "status": "done",
                               "note": "Recorded owner assertion, not tenant or financial verification"}]
        return model, bp

    def assert_assessment(self, normalized, owner, confirmed):
        source = normalized["sources"][0]
        self.assertEqual(source["owner"], owner, "validation must not rewrite the recorded owner")
        self.assertEqual((source["path"], source["item"], source["status"]), ("mirroring", "mirrored database", "now"))
        self.assertEqual(source["route_assessment"]["state"], "owner_confirmed" if confirmed else "conditional")
        self.assertEqual(normalized["stats"]["bound"], 2 if confirmed else 0)
        self.assertEqual(normalized["stats"]["data_products_ready"], 1 if confirmed else 0)
        gaps = [] if confirmed else ["source route s-fs: conditional"]
        self.assertEqual(normalized["data_products"][0]["gaps"], gaps)
        self.assertEqual(normalized["current_readiness"]["F-06"], {"status": "done" if confirmed else "open", "gaps": gaps})
        self.assertEqual(normalized["readiness"][0]["status"], "done", "the old verdict remains recorded")
        self.assertEqual([entity["binding"]["table"] for entity in normalized["entity_types"]], ["recorded.Asset", "recorded.WorkOrder"])

    def test_absence_and_pending_owner_values_never_satisfy_named_owner(self):
        for owner in self.placeholders:
            with self.subTest(owner=owner):
                model, bp = self.fixture(owner)
                before = copy.deepcopy(model)
                rep = lib.Rep()
                first = lib.normalize(model, bp, rep)
                self.assertEqual(rep.errors, [])
                self.assert_assessment(first, owner, False)
                self.assertTrue(rep.warnings)
                self.assert_assessment(lib.normalize(first, bp), owner, False)
                projected = bpbuild.customer_version(dict(bp, ontology=first), bpbuild.Report())
                self.assert_assessment(projected["ontology"], owner, False)
                self.assertEqual(model, before)

    def test_named_roles_are_not_rejected_for_incidental_owner_or_pending_words(self):
        for owner in self.named_roles:
            with self.subTest(owner=owner):
                model, bp = self.fixture(owner)
                before = copy.deepcopy(model)
                rep = lib.Rep()
                first = lib.normalize(model, bp, rep)
                self.assertEqual((rep.errors, rep.warnings), ([], []))
                self.assert_assessment(first, owner, True)
                self.assert_assessment(lib.normalize(first, bp), owner, True)
                projected = bpbuild.customer_version(dict(bp, ontology=first), bpbuild.Report())
                self.assert_assessment(projected["ontology"], owner, True)
                for document in (lib.to_markdown(first, bp), lib.data_agent_kit(first), lib.data_products_md(first, bp)):
                    self.assertIn("owner-asserted design choice is not tenant verification", document)
                    self.assertIn("licence readiness", document)
                self.assertEqual(model, before)

    def test_real_process_clis_keep_placeholder_owners_conditional_without_overwriting_strict_outputs(self):
        for owner in ("N/A", " n / A ", "Owner to confirm", " OWNER: to   CONFIRM ", "", "TBD"):
            for audience in ("internal", "customer"):
                with self.subTest(owner=owner, audience=audience), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    model, bp = self.fixture(owner)
                    source, ontology = root / "bp.json", root / "model.json"
                    source.write_text(json.dumps(bp), encoding="utf-8")
                    ontology.write_text(json.dumps(model), encoding="utf-8")
                    originals = source.read_bytes(), ontology.read_bytes()
                    out = root / "process"
                    args = ["--ontology", ontology, "--blueprint", source, "--audience", audience, "--out-dir", out]
                    code, text, error = self.call(build.main, args)
                    self.assertEqual(code, 0, text + error)
                    self.assertEqual(len(list(out.iterdir())), 5)
                    normalized = json.loads((out / "ontology.normalized.json").read_text(encoding="utf-8"))
                    self.assert_assessment(normalized, owner, False)
                    self.assertTrue(json.loads(text)["warnings"])
                    before = {file.name: file.read_bytes() for file in out.iterdir()}
                    code, text, error = self.call(build.main, args + ["--strict"])
                    self.assertEqual(code, 1, text + error)
                    self.assertEqual(json.loads(text)["files"], {})
                    self.assertEqual({file.name: file.read_bytes() for file in out.iterdir()}, before)
                    bp["ontology"] = normalized
                    applied = root / "applied.json"
                    applied.write_text(json.dumps(bp), encoding="utf-8")
                    code, text, error = self.call(bpbuild.main, ["--data", applied, "--audience", audience,
                                                                "--save-normalized", root / "blueprint.json", "--no-product-icons"])
                    self.assertEqual(code, 0, text + error)
                    self.assert_assessment(json.loads((root / "blueprint.json").read_text(encoding="utf-8"))["ontology"], owner, False)
                    self.assertEqual((source.read_bytes(), ontology.read_bytes()), originals)


class ProcessGroundingDistribution(unittest.TestCase):
    def test_extracted_candidate_runs_corrected_process_without_finops(self):
        packager = load("tools/build_package.py", "g59_packager")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            code, output = quiet(packager.main, ["--dist", str(root / "dist")])
            self.assertEqual(code, 0, output)
            archive = next((root / "dist").glob("*.zip"))
            print(f"G59 extracted source version {json.loads(output)['version']}; package SHA256 "
                  f"{hashlib.sha256(archive.read_bytes()).hexdigest()}")
            package = root / "package"
            with zipfile.ZipFile(archive) as zipped:
                zipped.extractall(package)
            env = {key: value for key, value in os.environ.items() if key not in {"PYTHONPATH", "PYTHONHOME"}}

            def run(script, *args, expected=0):
                proc = subprocess.run([sys.executable, "-E", "-s", "-B", "-X", "utf8",
                                       str(package / script), *map(str, args)], cwd=root, env=env,
                                      capture_output=True, text=True, encoding="utf-8", timeout=120)
                self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
                return proc

            verified = json.loads(run("install/prepare_install.py", "--root", package).stdout)
            self.assertTrue(verified["verified"])
            self.assertFalse((package / "skills/frontier-finops").exists())
            blueprint = root / "bp.json"
            blueprint.write_text(json.dumps({"meta": {"customer": "Caldova Industrial AG", "short": "Caldova", "date": "2026-11-17"},
                                              "domains": [{"id": "D1", "name": "Finance", "systems": ["SAP ECC"]}]}),
                                 encoding="utf-8")
            original = blueprint.read_bytes()
            model = root / "ontology.json"
            run("skills/frontier-process/scripts/seed_ontology.py", "--blueprint", blueprint, "--out", model)
            seeded = json.loads(model.read_text(encoding="utf-8"))
            self.assertEqual((seeded["sources"][0]["path"], seeded["sources"][0]["item"],
                              seeded["sources"][0]["status"]), ("unresolved", None, "later"))
            assessment = seeded["sources"][0]["route_assessment"]
            self.assertEqual(set(assessment["prerequisites"]), set(ProcessGrounding.prerequisite_keys))
            self.assertTrue(all(row["status"] == "unknown" and row["src"] == []
                                for row in assessment["prerequisites"].values()))
            model_original = model.read_bytes()
            run("skills/frontier-process/scripts/build_ontology.py", "--ontology", model, "--blueprint", blueprint,
                "--out-dir", root / "output")
            normalized = json.loads((root / "output/ontology.normalized.json").read_text(encoding="utf-8"))
            self.assertEqual(normalized["sources"][0]["route_assessment"]["state"], "conditional")
            for term in ("OneLake catalog", "Fabric domain", "does not", "access", "DLP", "parity"):
                self.assertIn(term, normalized["current_guidance"]["governance"]["text"])
            self.assertEqual({file.name for file in (root / "output").iterdir()},
                             {"ontology.normalized.json", "ontology.ttl", "ontology.md", "data-agents.md", "data-products.md"})
            before = {file.name: file.read_bytes() for file in (root / "output").iterdir()}
            run("skills/frontier-process/scripts/build_ontology.py", "--ontology", model, "--blueprint", blueprint,
                "--out-dir", root / "output")
            self.assertEqual(before, {file.name: file.read_bytes() for file in (root / "output").iterdir()})
            refused = run("skills/frontier-process/scripts/build_ontology.py", "--ontology", model, "--blueprint", blueprint,
                          "--out-dir", root / "output", "--strict", expected=1)
            self.assertEqual(json.loads(refused.stdout)["files"], {})
            self.assertEqual(before, {file.name: file.read_bytes() for file in (root / "output").iterdir()})
            run("skills/frontier-process/scripts/build_ontology.py", "--ontology", model, "--blueprint", blueprint,
                "--out-dir", root / "strict-no-create", "--strict", expected=1)
            self.assertFalse((root / "strict-no-create").exists())
            run("skills/frontier-process/scripts/apply_ontology.py", "--ontology", root / "output/ontology.normalized.json",
                "--blueprint", blueprint, "--out", root / "applied.json")
            applied = json.loads((root / "applied.json").read_text(encoding="utf-8"))
            self.assertEqual(applied["ontology"]["current_guidance"], normalized["current_guidance"])
            self.assertEqual(applied["ontology"]["current_readiness"]["F-06"]["status"], "open")
            self.assertEqual(blueprint.read_bytes(), original)
            self.assertEqual(model.read_bytes(), model_original)
            run("skills/frontier-blueprint/scripts/build_blueprint.py", "--data", root / "applied.json",
                "--out", root / "fresh.html", "--save-normalized", root / "fresh.json", "--no-product-icons")
            fresh = json.loads((root / "fresh.json").read_text(encoding="utf-8"))
            self.assertEqual(fresh["ontology"]["current_guidance"], normalized["current_guidance"])
            # Execute the actual extracted Blueprint/wrapper/process scripts.
            raw, context = ProcessGroundingRawBoundary.fixture(True, "src-string")
            context["ontology"] = raw
            malformed_bp, malformed_onto = root / "raw-bp.json", root / "raw-ontology.json"
            malformed_bp.write_text(json.dumps(context), encoding="utf-8")
            malformed_onto.write_text(json.dumps(raw), encoding="utf-8")
            originals = malformed_bp.read_bytes(), malformed_onto.read_bytes()
            failed = run("skills/frontier-process/scripts/build_ontology.py", "--ontology", malformed_onto,
                         "--blueprint", malformed_bp, "--audience", "customer", "--out-dir", root / "bad-process", expected=1)
            self.assertEqual(json.loads(failed.stdout)["files"], {})
            for audience in ("internal", "customer"):
                run("skills/frontier-blueprint/scripts/build_blueprint.py", "--data", malformed_bp,
                    "--audience", audience, "--out", root / ("bad-" + audience) / "bp.html", expected=2)
            run("skills/frontier-blueprint/scripts/build_with_identity.py", "--data", malformed_bp,
                "--ontology", malformed_onto, "--out-dir", root / "bad-wrapper", "--audience", "customer",
                "--no-identity", expected=2)
            self.assertFalse(any((root / name).exists() for name in ("bad-process", "bad-internal", "bad-customer", "bad-wrapper")))
            self.assertEqual((malformed_bp.read_bytes(), malformed_onto.read_bytes()), originals)
            valid, context = ProcessGroundingRawBoundary.fixture()
            valid["sources"][0]["route_assessment"]["src"] = []
            valid["sources"][0]["route_assessment"]["prerequisites"]["fabric_capacity"]["src"] = []
            recorded_domain = {"id": "core", "fabric_domain": "Recorded estate", "governance_domain": "Data domain",
                               "owner": "Recorded owner", "note": "Recorded proposal"}
            valid["domains"] = [recorded_domain]
            context["ontology"] = valid
            empty_bp = root / "empty-refs.json"
            empty_bp.write_text(json.dumps(context), encoding="utf-8")
            run("skills/frontier-blueprint/scripts/build_blueprint.py", "--data", empty_bp, "--audience", "customer",
                "--save-normalized", root / "empty-output/bp.json", "--out", root / "empty-output/bp.html", "--no-product-icons")
            projected = json.loads((root / "empty-output/bp.json").read_text(encoding="utf-8"))["ontology"]
            self.assertEqual(projected["sources"][0]["route_assessment"]["src"], [])
            self.assertEqual(projected["sources"][0]["route_assessment"]["prerequisites"]["fabric_capacity"]["src"], [])
            self.assertEqual(projected["sources"][0]["route_assessment"]["state"], "conditional")
            self.assertEqual(next(row for row in projected["domains"] if row["id"] == "core"), recorded_domain)
            reserved = next(row for row in lib.load_canon()["sources"] if row["id"] == "G59-P1")
            valid["sources_doc"] = [dict(reserved, title="Synthetic conflicting private fact", internal=True)]
            malformed_onto.write_text(json.dumps(valid), encoding="utf-8")
            empty_bp.write_text(json.dumps(context), encoding="utf-8")
            failed = run("skills/frontier-process/scripts/build_ontology.py", "--ontology", malformed_onto,
                         "--blueprint", empty_bp, "--audience", "customer", "--out-dir", root / "collision-process", expected=1)
            self.assertEqual(json.loads(failed.stdout)["files"], {})
            run("skills/frontier-blueprint/scripts/build_blueprint.py", "--data", empty_bp, "--audience", "customer",
                "--out", root / "collision-blueprint/bp.html", expected=2)
            run("skills/frontier-blueprint/scripts/build_with_identity.py", "--data", empty_bp, "--ontology", malformed_onto,
                "--out-dir", root / "collision-wrapper", "--audience", "customer", "--no-identity", expected=2)
            self.assertFalse(any((root / name).exists() for name in ("collision-process", "collision-blueprint", "collision-wrapper")))
            for field in ("src", "content_src"):
                private_model, private_bp = ProcessGroundingDomainPrivacyReview.fixture(field, ["G59-P5", "private28"])
                private_bp_file, private_model_file = root / (field + "-bp.json"), root / (field + "-model.json")
                private_bp_file.write_text(json.dumps(private_bp), encoding="utf-8")
                private_model_file.write_text(json.dumps(private_model), encoding="utf-8")
                originals = private_bp_file.read_bytes(), private_model_file.read_bytes()
                run("skills/frontier-process/scripts/build_ontology.py", "--ontology", private_model_file,
                    "--blueprint", private_bp_file, "--audience", "customer", "--out-dir", root / (field + "-process"))
                for file in (root / (field + "-process")).iterdir():
                    self.assertNotIn(ProcessGroundingDomainPrivacyReview.marker, file.read_text(encoding="utf-8"))
                run("skills/frontier-blueprint/scripts/build_blueprint.py", "--data", private_bp_file, "--audience", "customer",
                    "--out", root / (field + "-bp.html"), "--save-normalized", root / (field + "-customer.json"), "--no-product-icons")
                for suffix in ("-bp.html", "-customer.json"):
                    self.assertNotIn(ProcessGroundingDomainPrivacyReview.marker, (root / (field + suffix)).read_text(encoding="utf-8"))
                self.assertEqual((private_bp_file.read_bytes(), private_model_file.read_bytes()), originals)
            for index, owner in enumerate(("N/A", "Owner to confirm")):
                owner_model, owner_bp = ProcessGroundingOwnerReview.fixture(owner)
                owner_source, owner_context = root / f"owner-{index}.json", root / f"owner-bp-{index}.json"
                owner_source.write_text(json.dumps(owner_model), encoding="utf-8")
                owner_context.write_text(json.dumps(owner_bp), encoding="utf-8")
                originals = owner_source.read_bytes(), owner_context.read_bytes()
                run("skills/frontier-process/scripts/build_ontology.py", "--ontology", owner_source,
                    "--blueprint", owner_context, "--audience", "customer", "--out-dir", root / f"owner-out-{index}")
                qualified = json.loads((root / f"owner-out-{index}/ontology.normalized.json").read_text(encoding="utf-8"))
                ProcessGroundingOwnerReview().assert_assessment(qualified, owner, False)
                self.assertEqual((owner_source.read_bytes(), owner_context.read_bytes()), originals)
            core = package / "skills/frontier-blueprint/examples/caldova-blueprint.json"
            value = package / "skills/frontier-value-case/examples/caldova-value.json"
            example = package / "skills/frontier-process/examples/caldova-ontology.json"
            core_originals = {path: path.read_bytes() for path in (core, value, example)}
            built = run("skills/frontier-blueprint/scripts/build_with_identity.py", "--data", core,
                        "--value", value, "--ontology", example, "--out-dir", root / "core-without-finops", "--no-identity")
            summary = json.loads(built.stdout[built.stdout.index("{"):])
            html = Path(summary["html"]).read_text(encoding="utf-8")
            island = re.search(r'<script[^>]+id="bp-data"[^>]*>(.*?)</script>', html, re.S)
            self.assertIsNotNone(island)
            ordinary = json.loads(island[1])
            self.assertTrue(ordinary["value_case"])
            self.assertEqual(ordinary["ontology"]["current_readiness"]["F-06"]["status"], "open")
            self.assertIsNone(summary["value_finops"]["finops"])
            for document in (ordinary, summary):
                for key in ('"finops_preview"', '"agent_finops"', '"financial_permission"', '"preview_ack"'):
                    self.assertNotIn(key, json.dumps(document))
            self.assertNotIn("finops", ordinary)
            self.assertNotIn("finops", summary)
            self.assertEqual(core_originals, {path: path.read_bytes() for path in core_originals})

            # Saved SAP/domain/evidence choices stay original, separately qualified.
            legacy = mini()
            legacy["sources"][0].update(name="SAP ECC", path="mirroring", item="mirrored database", status="now")
            legacy["entity_types"][0]["binding"] = {"layer": "silver", "item": "lakehouse", "table": "recorded.asset"}
            canon = json.loads((package / "skills/frontier-process/templates/fabric-iq-canon.json").read_bytes())
            citations = [row for row in canon["sources"] if row["id"] in ("S38", "S39")]
            self.assertEqual([row["id"] for row in citations], ["S38", "S39"])
            legacy["sources_doc"] = citations
            legacy["domains"] = [{"id": "core", "fabric_domain": "Legacy shared estate",
                                  "governance_domain": "Data domain", "note": "Recorded owner choice"}]
            legacy["readiness"] = [{"id": "F-06", "item": "Recorded route", "status": "done",
                                    "note": "Recorded workshop verdict", "src": ["S38"]}]
            legacy["verdicts"] = {"onto:Asset": {"status": "validated", "src": ["S39"]}}
            legacy_file, legacy_bp = root / "legacy.json", root / "legacy-bp.json"
            legacy_file.write_text(json.dumps(legacy), encoding="utf-8")
            context = {"meta": {"customer": "Caldova Industrial AG", "short": "Caldova", "date": "2026-11-17"},
                       "domains": [{"id": "D1", "name": "Service"}], "evidence": [
                {"id": "private63", "visibility": "internal", "title": "Synthetic private estate record"}]}
            legacy_bp.write_text(json.dumps(context), encoding="utf-8")
            legacy_originals = legacy_file.read_bytes(), legacy_bp.read_bytes()
            for audience in ("internal", "customer"):
                output_dir = root / ("legacy-" + audience)
                run("skills/frontier-process/scripts/build_ontology.py", "--ontology", legacy_file, "--blueprint", legacy_bp,
                    "--audience", audience, "--out-dir", output_dir)
                saved = json.loads((output_dir / "ontology.normalized.json").read_bytes())
                self.assertEqual(saved["sources"][0]["id"], "s-fs")
                for key in ("path", "item", "status"):
                    self.assertEqual(saved["sources"][0][key], legacy["sources"][0][key])
                self.assertEqual(saved["sources"][0]["route_assessment"]["state"], "conditional")
                self.assertEqual(saved["entity_types"][0]["binding"]["table"], "recorded.asset")
                self.assertEqual(saved["domains"][0], legacy["domains"][0])
                self.assertEqual(saved["sources_doc"][:2], citations)
                self.assertEqual(saved["readiness"], legacy["readiness"])
                self.assertEqual(saved["verdicts"], legacy["verdicts"])
                self.assertEqual(saved["current_readiness"]["F-06"]["status"], "open")
                self.assertIn("OneLake catalog", saved["current_guidance"]["governance"]["text"])
            self.assertEqual((legacy_file.read_bytes(), legacy_bp.read_bytes()), legacy_originals)

            # Capture ancestry with extracted feedback code, then retire its target.
            marker = "SYNTHETIC_G63_PRIVATE_ANCESTRY"
            private = copy.deepcopy(legacy)
            private["sources"][0]["route_assessment"] = {
                "state": "conditional", "candidate_path": "mirroring",
                "prerequisites": {key: {"status": "unknown", "note": marker, "src": ["private63"]}
                                  for key in ProcessGrounding.prerequisite_keys},
                "commercial_note": "unpriced / to confirm", "src": ["G59-P3", "G59-P7"]}
            private["data_products"] = [{"id": "DP-PRIVATE63", "name": "Synthetic private product", "entities": ["Asset"]}]
            private_input = root / "private-bp.json"
            private_input.write_text(json.dumps(dict(context, ontology=private)), encoding="utf-8")
            feedback = root / "private-feedback.json"
            feedback.write_text(json.dumps({"type": "frontier-blueprint-feedback", "exported": "2026-11-17T10:00:00Z",
                                           "validations": {"onto:DP-PRIVATE63": {"status": "validated", "note": marker}}}),
                                encoding="utf-8")
            private_originals = private_input.read_bytes(), feedback.read_bytes()
            merged = root / "private-merged.json"
            run("skills/frontier-blueprint/scripts/merge_feedback.py", "--blueprint", private_input,
                "--feedback", feedback, "--out", merged)
            retired = json.loads(merged.read_bytes())
            verdict = next(row for row in retired["ontology_feedback"] if row["id"] == "DP-PRIVATE63")
            self.assertIn({"pool": "sources", "id": "s-fs"}, [
                {"pool": row["pool"], "id": row["id"]} for row in verdict["target_ancestry"]])
            retired["ontology"]["data_products"] = []
            retired_file, retired_ontology = root / "retired-bp.json", root / "retired-ontology.json"
            retired_file.write_text(json.dumps(retired), encoding="utf-8")
            retired_ontology.write_text(json.dumps(retired["ontology"]), encoding="utf-8")
            retired_originals = retired_file.read_bytes(), retired_ontology.read_bytes()
            run("skills/frontier-process/scripts/build_ontology.py", "--ontology", retired_ontology, "--blueprint", retired_file,
                "--audience", "customer", "--out-dir", root / "private-customer")
            run("skills/frontier-blueprint/scripts/build_blueprint.py", "--data", retired_file, "--audience", "customer",
                "--out", root / "private-customer/bp.html", "--save-normalized", root / "private-customer/bp.json",
                "--no-product-icons")
            for path in (root / "private-customer").iterdir():
                self.assertNotIn(marker, path.read_text(encoding="utf-8"), path.name)
            projected = json.loads((root / "private-customer/bp.json").read_bytes())
            self.assertNotIn("DP-PRIVATE63", [row["id"] for row in projected.get("ontology_feedback", [])])
            self.assertIn("OneLake catalog", projected["ontology"]["current_guidance"]["governance"]["text"])
            self.assertEqual((private_input.read_bytes(), feedback.read_bytes()), private_originals)
            self.assertEqual((retired_file.read_bytes(), retired_ontology.read_bytes()), retired_originals)
            shutil.rmtree(package / "skills/frontier-process")
            missing = run("skills/frontier-blueprint/scripts/build_with_identity.py", "--data", core,
                          "--ontology", malformed_onto, "--out-dir", root / "missing-process",
                          "--no-identity", expected=2)
            self.assertIn("requires frontier-process", missing.stderr)
            self.assertFalse((root / "missing-process").exists())
            run("skills/frontier-blueprint/scripts/build_blueprint.py", "--data", core,
                "--out", root / "core-without-process.html")
            self.assertTrue((root / "core-without-process.html").is_file())


class SemanticModel(unittest.TestCase):
    def test_tmsl_tables_relationships_and_measures(self):
        model = {"name": "Service KPIs", "model": {"tables": [
            {"name": "WorkOrders", "columns": [{"name": "WorkOrderID", "dataType": "string"}, {"name": "Hours", "dataType": "decimal"}, {"name": "AssetID", "dataType": "string"}],
             "measures": [{"name": "First Time Fix %", "expression": "DIVIDE(...)"}]},
            {"name": "Machines", "columns": [{"name": "AssetID", "dataType": "string"}, {"name": "Installed", "dataType": "dateTime"}]},
            {"name": "Date", "columns": [{"name": "Date", "dataType": "dateTime"}]}],
            "relationships": [{"fromTable": "WorkOrders", "fromColumn": "AssetID", "toTable": "Machines", "toColumn": "AssetID"}]}}
        o = {"namespaces": [{"id": "core"}], "entity_types": [], "relationship_types": [], "metrics": [], "sources": []}
        rep = lib.Rep()
        added = seed.add_semantic_model(o, model, None, rep)
        self.assertEqual(added, {"entities": 2, "merged": 0, "relationships": 1, "metrics": 1})
        ids = [e["id"] for e in o["entity_types"]]
        self.assertEqual(ids, ["WorkOrders", "Machines"], "the date table is skipped")
        self.assertEqual(o["entity_types"][1]["key"], ["assetID"])
        self.assertEqual(o["metrics"][0]["measure"], "[First Time Fix %]")
        self.assertTrue(any("known issue" in w for w in rep.warnings))
        n = lib.normalize(o, None, lib.Rep())
        self.assertEqual(n["sources"][0]["item"], "semantic model")


class SemanticAncestry(unittest.TestCase):
    def model(self):
        return {
            "entity_types": [{"id": "Fact", "source": "shared-source"},
                             {"id": "Dimension", "source": "shared-source"}],
            "sources": [{"id": "shared-source"}],
            "semantic_models": [{"id": "SM-TEST", "facts": ["Fact"], "dimensions": ["Dimension", "Date"]}],
            "data_products": [{"id": "DP-TEST", "uses": [{"use": "analytics", "via": ["SM-TEST"]}]}],
        }

    def test_semantic_fact_dimension_anchors_retain_private_ancestry_and_retirement(self):
        for field, index in (("facts", 0), ("dimensions", 1)):
            with self.subTest(field=field):
                model = self.model()
                model["entity_types"][index]["visibility"] = "internal"
                before = copy.deepcopy(model)
                anchors = lib.feedback_ancestry(model, "DP-TEST")
                keys = [(row["pool"], row["id"]) for row in anchors]
                for key in (("entity_types", "Fact"), ("entity_types", "Dimension"), ("sources", "shared-source")):
                    self.assertIn(key, keys)
                self.assertEqual(keys, sorted(set(keys)), "shared acyclic joins remain unique and canonically ordered")
                self.assertNotIn(("unresolved", "Date"), keys)
                verdict = {"id": "DP-TEST", "target_ancestry": anchors}
                self.assertEqual(lib.feedback_privacy(model, verdict), (True, []))
                self.assertEqual(model, before)
                model["data_products"] = []
                self.assertEqual(lib.feedback_privacy(model, verdict), (True, []),
                                 "retiring only the target cannot erase its private dependency ancestry")

    def test_unknown_semantic_fact_dimension_are_unresolved_but_date_remains_builtin(self):
        for field in ("facts", "dimensions"):
            with self.subTest(field=field):
                model = self.model()
                model["semantic_models"][0][field] = ["MISSING-ENTITY"] + (["Date"] if field == "dimensions" else [])
                anchors = lib.feedback_ancestry(model, "DP-TEST")
                unresolved = [row["id"] for row in anchors if row.get("unresolved")]
                self.assertEqual(unresolved, ["MISSING-ENTITY"])
                restricted, gaps = lib.feedback_privacy(model, {"id": "DP-TEST", "target_ancestry": anchors})
                self.assertTrue(restricted)
                self.assertIn("unresolved:MISSING-ENTITY", gaps)


class StrictTypedReferences(unittest.TestCase):
    def fixture(self):
        model = mini()
        model["data_agents"][0].update(id="DA-01", sources=["s-fs"],
                                       consumers=[{"kind": "copilot_studio", "agents": ["BP-AGENT"]}])
        model["operations_agents"] = [{"id": "OA-01", "entities": ["Asset"], "rules": ["Synthetic rule"]}]
        model["semantic_models"] = [{"id": "SM-01", "facts": ["WorkOrder"], "dimensions": ["Asset", "Date"]}]
        model["data_products"] = [{"id": "DP-01", "entities": ["Asset"], "agents": ["DA-01"],
                                   "uses": [{"use": "analytics", "via": ["SM-01"]}]}]
        model["metrics"] = [{"id": "M-01", "name": "Synthetic metric", "entity": "WorkOrder"}]
        bp = {"domains": [{"id": "D1", "agents": [{"id": "BP-AGENT"}]}]}
        return model, bp

    def operation(self):
        operation = getattr(lib, "strict_reference_graph", None)
        self.assertTrue(callable(operation), "an opt-in schema-specific process reference helper is required")
        return operation

    def test_strict_graph_is_pure_typed_deterministic_and_keeps_date_builtin(self):
        model, bp = self.fixture()
        before = copy.deepcopy((model, bp))
        result = self.operation()(model, bp)
        graph = result["edges"]
        self.assertIn(("blueprint.agents", "BP-AGENT"), graph[("data_agents", "DA-01")])
        self.assertIn(("sources", "s-fs"), graph[("data_agents", "DA-01")])
        self.assertIn(("entity_types", "Asset"), graph[("semantic_models", "SM-01")])
        self.assertNotIn(("entity_types", "Date"), graph[("semantic_models", "SM-01")])
        self.assertIn(("semantic_models", "SM-01"), graph[("data_products", "DP-01")])
        self.assertEqual(result, self.operation()(model, bp))
        self.assertEqual((model, bp), before)

    def test_strict_graph_rejects_wrong_pools_and_original_invalid_consumers(self):
        mutations = (
            lambda m: m["data_agents"][0]["consumers"][0].update(agents=["Asset"]),
            lambda m: m["data_agents"][0]["consumers"][0].update(kind="INVALID", agents=["NO-AGENT"]),
            lambda m: m["data_agents"][0].update(entities=["s-fs"]),
            lambda m: m["data_agents"][0].update(sources=["Asset"]),
            lambda m: m["entity_types"][0].update(source="WorkOrder"),
            lambda m: m["entity_types"][0].update(namespace="Asset"),
            lambda m: m["entity_types"][0].update(base="s-fs"),
            lambda m: m["relationship_types"][0].update(to="s-fs"),
            lambda m: m["semantic_models"][0].update(dimensions=["s-fs", "Date"]),
            lambda m: m["metrics"][0].update(entity="s-fs"),
            lambda m: m["data_products"][0].update(agents=["SM-01"]),
            lambda m: m["data_products"][0]["uses"][0].update(via=["DA-01"]),
        )
        operation = self.operation()
        for mutate in mutations:
            model, bp = self.fixture()
            mutate(model)
            before = copy.deepcopy((model, bp))
            with self.subTest(mutation=mutate), self.assertRaises(ValueError):
                operation(model, bp)
            self.assertEqual((model, bp), before)

    def test_same_spelling_in_another_namespace_does_not_change_the_typed_edge(self):
        model, bp = self.fixture()
        bp["domains"][0]["agents"].append({"id": "Asset"})
        model["data_agents"][0]["consumers"][0]["agents"] = ["Asset"]
        model["data_agents"][0]["entities"] = ["WorkOrder"]
        model["semantic_models"].append({"id": "DA-01", "dimensions": ["Date"]})
        graph = self.operation()(model, bp)["edges"]
        self.assertIn(("blueprint.agents", "Asset"), graph[("data_agents", "DA-01")])
        self.assertNotIn(("entity_types", "Asset"), graph[("data_agents", "DA-01")])
        self.assertIn(("data_agents", "DA-01"), graph[("data_products", "DP-01")])
        self.assertNotIn(("semantic_models", "DA-01"), graph[("data_products", "DP-01")])

    def test_reached_blueprint_domain_node_keeps_parent_metadata_not_sibling_agents(self):
        model, bp = self.fixture()
        domain = bp["domains"][0]
        domain.update(sharingClassification="customer-specific", customer_scope="synthetic-owner-scope",
                      ownership={"source_id": "OWNER-EVIDENCE"},
                      data_agent={"id": "UNRELATED-DATA-AGENT", "internal": True})
        model["data_agents"][0]["journey"] = "D1"
        before = copy.deepcopy((model, bp))
        graph = self.operation()(model, bp)
        self.assertIn(("blueprint.domains", "D1"), graph["edges"][("data_agents", "DA-01")])
        header = graph["nodes"][("blueprint.domains", "D1")]
        self.assertEqual(header["ownership"], domain["ownership"])
        self.assertEqual(header["customer_scope"], "synthetic-owner-scope")
        for field in ("agents", "lead", "orchestrator", "data_agent"):
            self.assertNotIn(field, header, "a reached parent is not all its unrelated children")
        self.assertEqual((model, bp), before)


class Canon(unittest.TestCase):
    def test_sources_are_microsoft_learn(self):
        c = lib.load_canon()
        self.assertEqual(len(c["sources"]), 50)
        self.assertEqual(hashlib.sha256(json.dumps(c["sources"][:44], sort_keys=True).encode()).hexdigest(),
                         "62ffae3aa0002a57791ad75637046e72cf448a4f9477e65e872dd1fa37076628",
                         "S1-S44 content and order remain historical")
        self.assertEqual(c["checked"], "2026-11-11")
        self.assertEqual([s["id"] for s in c["sources"][44:]], ["G59-P1", "G59-P2", "G59-P3", "G59-P5", "G59-P6", "G59-P7"])
        self.assertTrue(all(s["checked"] == "2026-11-17" for s in c["sources"][44:]))
        self.assertTrue(all(s["url"].startswith("https://learn.microsoft.com/en-us/fabric/") for s in c["sources"][:17]), "Fabric IQ")
        self.assertTrue(all(s["url"].startswith(("https://learn.microsoft.com/en-us/", "https://github.com/MicrosoftDocs/"))
                            or (s["id"] == "G59-P2" and s["url"] ==
                                "https://techcommunity.microsoft.com/blog/microsoft-security-blog/a-next-step-in-the-evolution-of-the-microsoft-data-governance-strategy/4572227")
                            for s in c["sources"]),
                        "Microsoft Learn or Microsoft's documentation repository")
        ids = {s["id"] for s in c["sources"]}
        for block in ("readiness", "risks", "build_steps", "stack"):
            for x in c[block]:
                self.assertTrue(set(x.get("src", [])) <= ids, (block, x.get("id")))
        self.assertEqual(c["binding_sources"], ["eventhouse", "KQL database", "lakehouse", "mirrored database", "semantic model", "SQL database", "warehouse"])
        pats = lib.load_patterns()
        names = {}
        for e in pats["core"] + [e for p in pats["patterns"] for e in p["entities"]]:
            for p in e["properties"] + e.get("timeseries", []):
                self.assertEqual(names.setdefault(p["name"], p["type"]), p["type"], f"property {p['name']} has one type")


class DataAgentQuestions(unittest.TestCase):
    def test_duplicate_example_questions_merge(self):
        o = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        da = next(a for a in o["data_agents"] if a["id"] == "DA-03")
        self.assertEqual(len(da["questions"]), 6)
        q = copy.deepcopy(da["questions"][2])
        self.assertIn("query", q)
        da["questions"].insert(0, {"q": q["q"]})
        da["questions"].append({"q": "  " + q["q"].upper() + " "})
        rep = lib.Rep()
        n = lib.normalize(o, None, rep)
        qs = next(a for a in n["data_agents"] if a["id"] == "DA-03")["questions"]
        self.assertEqual(len(qs), 6)
        self.assertEqual((qs[0]["query"], qs[0]["language"]), (q["query"], q["language"]), "the query of a duplicate is kept")
        self.assertEqual(sum("duplicate example question merged" in w for w in rep.warnings), 2)


class CommonDataModel(unittest.TestCase):
    """1.9: each entity type rests on a Microsoft standard entity; silver bindings, domains, semantic models, data products."""

    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as t:
            cls.bp = json.loads(normalized_blueprint(Path(t)).read_text(encoding="utf-8"))
        cls.rep = lib.Rep()
        cls.o = lib.normalize(json.loads(EXAMPLE.read_text(encoding="utf-8")), cls.bp, cls.rep)
        cls.E = {e["id"]: e for e in cls.o["entity_types"]}

    def test_the_map_covers_every_pattern_entity_type(self):
        cmap = lib.load_cdm()
        pats = lib.load_patterns()
        canon_ids = {s["id"] for s in lib.load_canon()["sources"]}
        ents = list(pats["core"]) + [e for p in pats["patterns"] + [pats["fallback"]] for e in p["entities"]]
        for e in ents:
            m = cmap["entities"].get(e["id"])
            self.assertIsNotNone(m, e["id"])
            self.assertIn(m["standard"], lib.STANDARDS)
            self.assertIn(m["match"], lib.MATCH)
            self.assertIn(m["role"], lib.ROLES)
            props = {p["name"] for p in e.get("properties", [])}
            self.assertTrue(set(m["attributes"]) <= props, (e["id"], set(m["attributes"]) - props))
            self.assertTrue(set(m["src"]) <= canon_ids, (e["id"], m["src"]))
            if m["standard"] != "custom":
                self.assertTrue(m["table"] and m["entity"], e["id"])

    def test_every_canon_reference_resolves(self):
        canon = lib.load_canon()
        ids = {s["id"] for s in canon["sources"]}
        used = set()
        for k in ("readiness", "risks", "build_steps", "stack"):
            for x in canon[k]:
                used |= set(x.get("src", []))
        for x in canon["data_architecture"]["layers"]:
            used |= set(x["src"])
        used |= set(canon["data_architecture"]["domains"]["src"]) | set(canon["data_product_standard"]["src"])
        self.assertTrue(used <= ids, used - ids)
        self.assertTrue(all(s["url"].startswith("https://") for s in canon["sources"]))

    def test_standard_entities_and_silver_bindings(self):
        self.assertEqual(self.rep.errors, [])
        cust, wo, alarm, asset = (self.E[x] for x in ("Customer", "WorkOrder", "AlarmEvent", "Asset"))
        self.assertEqual((cust["standard"]["standard"], cust["standard"]["entity"], cust["standard"]["table"]), ("cdm", "Account", "account"))
        self.assertEqual(cust["standard"]["attributes"]["customerId"], "accountnumber")
        self.assertEqual((wo["standard"]["standard"], wo["standard"]["table"], wo["standard"]["role"]), ("dataverse", "msdyn_workorder", "fact"))
        self.assertEqual(cust["binding"]["table"], "core_silver.customer")
        self.assertEqual(alarm["binding"], {"layer": "silver", "item": "eventhouse", "table": "service_events.alarm_event", "origin": "default"})
        self.assertEqual(asset["binding"]["timeseries_table"], "service_events.asset_telemetry", "time series in the eventhouse of the live journey")
        st = self.o["stats"]
        self.assertEqual((st["standard"], st["custom"], st["to_verify"], st["mapped_properties"]), (24, 3, 6, 61))
        self.assertEqual(self.E["ServiceReport"]["standard"]["match"], "custom")

    def test_current_sap_bindings_are_unresolved_not_recorded_estate(self):
        authored = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        for entity in authored["entity_types"]:
            if entity.get("source") in ("src-sap-s-4hana", "src-sap-ariba"):
                self.assertEqual(entity["binding"], {"layer": "silver", "item": None, "table": None, "origin": "default"},
                                 entity["id"])
                self.assertEqual(self.E[entity["id"]]["binding"], entity["binding"])
                self.assertEqual({key: self.E[entity["id"]]["standard"][key] for key in entity["standard"]},
                                 entity["standard"])
        self.assertIn("OneLake catalog", self.o["current_guidance"]["governance"]["text"])

    def test_domains_and_semantic_models(self):
        doms = {d["id"]: d for d in self.o["domains"]}
        self.assertEqual(doms["core"]["governance_domain"], "Fabric domain (shared business objects)")
        self.assertEqual(doms["service"]["governance_domain"], "Fabric domain (journey)")
        self.assertEqual((doms["service"]["silver"], doms["service"]["gold"], doms["service"]["events"]), ("service_silver", "service_gold", "service_events"))
        sm = {m["journey"]: m for m in self.o["semantic_models"]}
        self.assertEqual(sm["D3"]["facts"], ["ServiceRequest", "WorkOrder", "ServiceReport", "AlarmEvent"])
        self.assertIn("Asset", sm["D3"]["dimensions"])
        self.assertEqual(sm["D3"]["dimensions"][-1], "Date")
        self.assertEqual(sm["D4"]["name"], "Finance close (Power BI)", "an existing semantic model keeps its name")
        self.assertEqual(sm["D3"]["mode"], "Direct Lake on OneLake")

    def test_data_products_follow_the_publication_standard(self):
        dps = {d["name"]: d for d in self.o["data_products"]}
        self.assertEqual(self.o["stats"]["data_products"], 18)
        self.assertEqual(self.o["stats"]["knowledge_products"], 1)
        self.assertEqual(self.o["stats"]["data_products_ready"], 2)
        self.assertEqual(dps["Knowledge articles"]["kind"], "knowledge")
        c360 = dps["Customer 360"]
        self.assertEqual((c360["owner"], c360["gaps"], c360["sensitivity"]), ("Chief Commercial Officer", [], "confidential"))
        tele = dps["Installed base & telemetry"]
        act = [u for u in tele["uses"] if u["use"] == "actions"]
        self.assertEqual(act, [{"use": "actions", "via": ["OA-01"], "review": True}], "agent actions need a review")
        self.assertFalse(any(u["use"] == "actions" for u in dps["Installed base"]["uses"]), "only the journey's own operations agent")
        self.assertEqual(dps["Work orders"]["gaps"], ["access", "quality"])
        self.assertIn("entity types to model", dps["Spend cube"]["gaps"])
        for name, source in (("Supplier 360", "src-sap-s-4hana"), ("Contracts & prices", "src-sap-ariba"),
                             ("General ledger", "src-sap-s-4hana")):
            self.assertIn(f"source route {source}: conditional", dps[name]["gaps"])
            self.assertIn("Conditional proposal", dps[name]["purpose"])

    def test_nineteen_unique_rows_are_eighteen_products_and_one_knowledge_source(self):
        received = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        expected = [(p["id"], p["name"], p["kind"]) for p in received["data_products"]]
        without_products = copy.deepcopy(received)
        without_products.pop("data_products")
        for model in (received, lib.normalize(received), lib.normalize(without_products)):
            rows = model["data_products"]
            self.assertEqual(len(rows), 19)
            self.assertEqual(len({p["id"] for p in rows}), 19)
            self.assertEqual(len({p["name"] for p in rows}), 19)
            self.assertEqual([(p["id"], p["name"], p["kind"]) for p in rows], expected)
            self.assertEqual([(p["id"], p["name"]) for p in rows if p["kind"] == "knowledge"], [("DP-13", "Knowledge articles")])
            self.assertEqual(sum(p["kind"] == "data product" for p in rows), 18)

    def test_turtle_names_the_standard_entity_and_columns(self):
        ttl = lib.to_turtle(self.o)
        self.assertIn("Common Data Model: Account (Dataverse table account).", ttl)
        self.assertIn('rdfs:comment "Standard column: accountnumber."', ttl)
        self.assertIn('skos:altLabel "Alarm", "Telemetry event", "IoT Alert" .', ttl)
        self.assertEqual(ttl.count(" a owl:Class"), 27)

    def test_documents_and_kit(self):
        md = lib.to_markdown(self.o, self.bp)
        dp = lib.data_products_md(self.o, self.bp)
        kit = lib.data_agent_kit(self.o)
        self.assertIn("| Customer | cdm | Account | account | exact | dimension | 5 of 5 | yes |", md)
        self.assertIn("| Service report | custom | Service report | custom table | custom | fact | 0 of 5 | custom |", md)
        self.assertIn("## DP-11 · Installed base & telemetry", dp)
        self.assertIn("Agent actions need an additional review", dp)
        self.assertIn("`service_silver.work_order`: Work order · Dataverse, Dynamics 365 Field Service: Work Order (msdyn_workorder)", kit)
        self.assertIn("The tables follow the Common Data Model: Customer is Account", lib.default_instructions(self.o["data_agents"][0], self.o, self.E))

    def test_authored_standards_are_checked(self):
        o = copy.deepcopy(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        e = next(x for x in o["entity_types"] if x["id"] == "Lead")
        e["standard"] = {"standard": "sap", "entity": "VBAK", "attributes": {"nope": "x"}}
        e["binding"] = {"layer": "platinum", "item": "lakehouse", "table": "commercial_silver.lead"}
        rep = lib.Rep()
        n = lib.normalize(o, None, rep)
        lead = next(x for x in n["entity_types"] if x["id"] == "Lead")
        self.assertEqual((lead["standard"]["standard"], lead["binding"]["layer"]), ("custom", "silver"))
        self.assertTrue(any("standard 'sap'" in w for w in rep.warnings))
        self.assertTrue(any("unknown property 'nope'" in w for w in rep.warnings))
        self.assertTrue(any("layer 'platinum'" in w for w in rep.warnings))

    def test_data_product_verdicts_merge(self):
        o = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        o.pop("data_products", None)
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            (t / "o.json").write_text(json.dumps(o), encoding="utf-8")
            fb = {"type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                  "validations": {"onto:DP-11": {"status": "validated", "note": "Owner confirmed"}}}
            (t / "fb.json").write_text(json.dumps(fb), encoding="utf-8")
            code, out = quiet(merge.main, ["--ontology", str(t / "o.json"), "--feedback", str(t / "fb.json"), "--out", str(t / "o2.json")])
            o2 = json.loads((t / "o2.json").read_text(encoding="utf-8"))
        self.assertEqual(code, 0, out)
        dp = next(d for d in o2["data_products"] if d["id"] == "DP-11")
        self.assertEqual((dp["name"], dp["status"]), ("Installed base & telemetry", "validated"))
        self.assertNotIn("gaps", dp)


class BuildSafety(unittest.TestCase):
    def test_strict_warning_never_writes_or_overwrites(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            model = tmp / "model.json"
            warning_model = mini()
            warning_model["entity_types"][0].pop("source")
            model.write_text(json.dumps(warning_model), encoding="utf-8")
            output = tmp / "output"
            code, text = quiet(build.main, ["--ontology", str(model), "--out-dir", str(output), "--strict"])
            self.assertEqual(code, 1, text)
            self.assertFalse(output.exists(), "failed strict build must not create an output directory")
            output.mkdir()
            names = ("ontology.normalized.json", "ontology.ttl", "ontology.md", "data-agents.md", "data-products.md")
            for name in names:
                (output / name).write_bytes(b"previous good output\n")
            code, text = quiet(build.main, ["--ontology", str(model), "--out-dir", str(output), "--strict"])
            self.assertEqual(code, 1, text)
            self.assertEqual(json.loads(text)["files"], {})
            for name in names:
                self.assertEqual((output / name).read_bytes(), b"previous good output\n")

    def test_error_never_creates_output(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            model = mini()
            model["entity_types"][0]["key"] = ["temperature"]
            path = tmp / "bad.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            code, text = quiet(build.main, ["--ontology", str(path), "--out-dir", str(tmp / "output")])
            self.assertEqual(code, 1, text)
            self.assertFalse((tmp / "output").exists())

    def test_repeated_build_is_byte_identical(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            args = ["--ontology", str(EXAMPLE), "--out-dir", str(tmp / "output")]
            code, text = quiet(build.main, args)
            self.assertEqual(code, 0, text)
            before = {p.name: p.read_bytes() for p in (tmp / "output").iterdir()}
            code, text = quiet(build.main, args)
            self.assertEqual(code, 0, text)
            self.assertEqual(before, {p.name: p.read_bytes() for p in (tmp / "output").iterdir()})
            self.assertTrue(all(b"\r\n" not in content for content in before.values()))


class ValidationEdges(unittest.TestCase):
    def test_invalid_root_metadata_and_mapping_shape_report_errors(self):
        cases = [[], {"meta": []}]
        malformed = mini()
        malformed["entity_types"][0]["standard"] = {"standard": "cdm", "attributes": []}
        cases.append(malformed)
        not_verified = mini()
        not_verified["entity_types"][0]["standard"] = {
            "standard": "cdm", "checked": "false", "attributes": {}}
        cases.append(not_verified)
        for model in cases:
            with self.subTest(model=model):
                rep = lib.Rep()
                lib.normalize(model, None, rep)
                self.assertTrue(rep.errors)

    def test_rdf_identifiers_do_not_collide(self):
        model = mini()
        model["entity_types"].append({
            "id": "Asset_assetId", "key": ["id"], "properties": [{"name": "id", "type": "string"}], "source": "s-fs"})
        rep = lib.Rep()
        lib.normalize(model, None, rep)
        self.assertTrue(any("RDF identifier" in error for error in rep.errors))

    def test_invalid_types_keys_relationships_and_sources_are_errors(self):
        cases = [
            ("unsupported static type", lambda o: o["entity_types"][0]["properties"][1].update(type="binary")),
            ("unsupported time-series type", lambda o: o["entity_types"][0]["timeseries"][0].update(type="binary")),
            ("duplicate key", lambda o: o["entity_types"][0].update(key=["assetId", "assetId"])),
            ("invalid relationship name", lambda o: o["relationship_types"][0].update(name="2invalid")),
            ("invalid cardinality", lambda o: o["relationship_types"][0].update(cardinality="many")),
            ("unknown secondary source", lambda o: o["entity_types"][0].update(secondary=["missing"])),
            ("unknown data agent source", lambda o: o["data_agents"][0].update(sources=["missing"])),
            ("unknown data agent entity", lambda o: o["data_agents"][0].update(entities=["missing"])),
            ("unknown inheritance", lambda o: o["entity_types"][0].update(base="missing")),
            ("inheritance cycle", lambda o: (o["entity_types"][0].update(base="WorkOrder"), o["entity_types"][1].update(base="Asset"))),
            ("unknown primary source", lambda o: o["entity_types"][0].update(source="missing")),
        ]
        for name, change in cases:
            with self.subTest(name=name):
                model = mini()
                change(model)
                rep = lib.Rep()
                lib.normalize(model, None, rep)
                self.assertTrue(rep.errors, f"{name} must not silently normalize to a publishable model")

    def test_five_sources_valid_six_sources_rejected(self):
        model = mini()
        for number in range(4):
            model["sources"].append({"id": f"extra{number}", "path": "shortcut"})
        model["data_agents"][0]["sources"] = ["ontology", "s-fs", "extra0", "extra1", "extra2"]
        rep = lib.Rep()
        lib.normalize(model, None, rep)
        self.assertEqual(rep.errors, [])
        model["data_agents"][0]["sources"].append("extra3")
        rep = lib.Rep()
        lib.normalize(model, None, rep)
        self.assertTrue(any("has 6 sources" in e for e in rep.errors))

    def test_unchecked_mapping_remains_to_verify(self):
        model = mini()
        model["entity_types"][1]["standard"] = {
            "standard": "dataverse", "entity": "Work Order", "table": "msdyn_workorder",
            "match": "exact", "checked": False, "attributes": {"workOrderId": "msdyn_workorderid"},
        }
        normalized = lib.normalize(model)
        entity = next(e for e in normalized["entity_types"] if e["id"] == "WorkOrder")
        self.assertIs(entity["standard"]["checked"], False)
        self.assertIn("to verify", lib.to_markdown(normalized))


class FeedbackEdges(unittest.TestCase):
    def test_duplicate_question_preserves_verified_query_and_provenance(self):
        model = mini()
        model["data_agents"][0]["questions"] = [
            {"q": "Open orders?", "query": "unverified query", "language": "SQL", "verified": False},
            {"q": " OPEN orders? ", "query": "verified query", "language": "GQL", "verified": True, "src": ["query-evidence"]},
        ]
        rep = lib.Rep()
        result = lib.normalize(model, None, rep)["data_agents"][0]["questions"]
        self.assertEqual(len(result), 1)
        self.assertEqual((result[0]["query"], result[0]["language"], result[0]["verified"]), ("verified query", "GQL", True))
        self.assertEqual(result[0]["src"], ["query-evidence"])
        self.assertTrue(any("duplicate example question merged" in warning for warning in rep.warnings))

    def test_derived_ids_and_repeated_feedback_are_stable(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            model = tmp / "model.json"
            model.write_text(json.dumps(mini()), encoding="utf-8")
            feedback = tmp / "feedback.json"
            feedback.write_text(json.dumps({
                "type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                "validations": {
                    "onto:DA-01": {"status": "validated", "note": "Confirmed"},
                    "onto:WorkOrder_concerns_Asset": {"status": "adjusted", "note": "Review cardinality"},
                    "onto:Nope": {"status": "validated"},
                    "onto:DP-999": {"status": "validated"},
                },
            }), encoding="utf-8")
            output = tmp / "merged.json"
            code, text = quiet(merge.main, ["--ontology", str(model), "--feedback", str(feedback), "--out", str(output)])
            self.assertEqual(code, 0, text)
            summary = json.loads(text)
            self.assertEqual(summary["changed"], 2)
            self.assertEqual(summary["unknown"], ["onto:Nope", "onto:DP-999"])
            first = output.read_bytes()
            code, text = quiet(merge.main, ["--ontology", str(output), "--feedback", str(feedback), "--out", str(output)])
            self.assertEqual(code, 0, text)
            self.assertEqual(json.loads(text)["changed"], 0)
            self.assertEqual(output.read_bytes(), first)


class CustomerPrivacy(unittest.TestCase):
    MARKER = "SYNTHETIC_ONTOLOGY_PRIVATE_28"

    def model(self):
        model = mini()
        model["entity_types"][0]["description"] = self.MARKER + " entity"
        model["entity_types"][0]["properties"][0]["description"] = self.MARKER + " property"
        model["entity_types"][0]["binding"] = {
            "table": self.MARKER + "_table", "layer": "silver", "item": "lakehouse"}
        model["data_agents"][0]["instructions"] = self.MARKER + " instructions"
        model["data_agents"][0]["products"] = [{"name": self.MARKER + " product", "entities": ["Asset"]}]
        model["rules"] = [{"id": "RU-private", "text": self.MARKER + " rule"}]
        model["metrics"] = [{"name": self.MARKER + " metric", "entity": "Asset"}]
        model["operations_agents"] = [{
            "id": "OA-private", "name": self.MARKER + " operations", "entities": ["Asset"],
            "rules": [self.MARKER], "actions": [{"name": self.MARKER + " action"}]}]
        model["risks"] = [{"id": "R-ONT-private", "title": self.MARKER + " risk", "mitigation": self.MARKER}]
        model["readiness"] = [{"id": "ONT-private", "item": self.MARKER + " readiness", "why": self.MARKER}]
        return model

    def blueprint(self):
        bp = json.loads(BLUEPRINT.read_text(encoding="utf-8"))
        bp.setdefault("evidence", []).append({
            "id": "private28", "visibility": "internal", "type": "assessment",
            "title": "Synthetic private assessment", "date": "2026-11-11",
        })
        return bp

    def customer_build(self, bp, tmp):
        path = tmp / "input.json"
        path.write_text(json.dumps(bp), encoding="utf-8")
        code, text = quiet(bpbuild.main, [
            "--data", str(path), "--audience", "customer", "--out", str(tmp / "customer.html"),
            "--save-normalized", str(tmp / "customer.json"), "--no-product-icons"])
        self.assertEqual(code, 0, text)
        for name in ("customer.json", "customer.html"):
            self.assertFalse(self.MARKER in (tmp / name).read_text(encoding="utf-8"), f"private ontology content leaked into {name}")
        return json.loads((tmp / "customer.json").read_text(encoding="utf-8"))

    def test_root_privacy_before_readiness_projection(self):
        for restriction in ({"internal": True}, {"visibility": "internal"}, {"src": ["private28"]}):
            with self.subTest(restriction=restriction), tempfile.TemporaryDirectory() as directory:
                bp = self.blueprint()
                model = self.model()
                model.update(restriction)
                bp = apply_.apply(bp, model, lib.Rep())
                self.customer_build(bp, Path(directory))

    def test_internal_build_feedback_source_correction_customer_rebuild(self):
        bpmerge = load("plugin/skills/frontier-blueprint/scripts/merge_feedback.py", "on_bpmerge_privacy")
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            bp = apply_.apply(self.blueprint(), self.model(), lib.Rep())
            source = tmp / "source.json"
            source.write_text(json.dumps(bp), encoding="utf-8")
            normalized = tmp / "internal.json"
            code, text = quiet(bpbuild.main, ["--data", str(source), "--save-normalized", str(normalized), "--no-product-icons"])
            self.assertEqual(code, 0, text)
            feedback = tmp / "feedback.json"
            feedback.write_text(json.dumps({
                "type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                "validations": {"onto:Asset": {"status": "validated", "note": self.MARKER + " workshop"}},
            }), encoding="utf-8")
            merged = tmp / "merged.json"
            code, text = quiet(bpmerge.main, ["--blueprint", str(normalized), "--feedback", str(feedback), "--out", str(merged)])
            self.assertEqual(code, 0, text)
            bp = json.loads(merged.read_text(encoding="utf-8"))
            model_path = tmp / "ontology-source.json"
            model_path.write_text(json.dumps(self.model()), encoding="utf-8")
            corrected = tmp / "ontology-merged.json"
            code, text = quiet(merge.main, ["--ontology", str(model_path), "--feedback", str(feedback), "--out", str(corrected)])
            self.assertEqual(code, 0, text)
            model = json.loads(corrected.read_text(encoding="utf-8"))
            asset = next(e for e in model["entity_types"] if e["id"] == "Asset")
            self.assertEqual(asset["status"], "validated")
            self.assertTrue(asset["workshop_notes"])
            model["src"] = ["private28"]
            bp = apply_.apply(bp, model, lib.Rep())
            self.customer_build(bp, tmp)

    def test_private_nested_binding_instructions_and_product_are_not_cached(self):
        with tempfile.TemporaryDirectory() as directory:
            model = mini()
            model["entity_types"][0]["binding"] = {
                "table": self.MARKER, "layer": "silver", "item": "lakehouse", "visibility": "internal"}
            model["entity_types"][0]["properties"][1]["description"] = self.MARKER
            model["entity_types"][0]["properties"][1]["src"] = ["private28"]
            model["data_agents"][0]["instructions"] = self.MARKER
            model["data_agents"][0]["src"] = ["private28"]
            model["data_agents"][0]["products"] = [{"name": self.MARKER, "entities": ["Asset"]}]
            bp = apply_.apply(self.blueprint(), model, lib.Rep())
            self.customer_build(bp, Path(directory))

    def test_customer_ontology_exports_do_not_publish_internal_content(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            model = self.model()
            model["visibility"] = "internal"
            path = tmp / "model.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            code, text = quiet(build.main, [
                "--ontology", str(path), "--out-dir", str(tmp / "output"), "--audience", "customer"])
            self.assertEqual(code, 1, text)
            self.assertFalse((tmp / "output").exists())


class ProcessWrapper(unittest.TestCase):
    def test_seed_retains_private_journey_provenance_for_customer_exports(self):
        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "on_seed_customer_wrapper")
        for restriction, classified in (("journey", True), ("data agent", False), ("data agent", True)):
            with self.subTest(restriction=restriction, classified=classified), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                bp = CustomerPrivacy().blueprint()
                domain = bp["domains"][0]
                domain["src"] = ["E01"]
                if restriction == "journey":
                    domain["visibility"] = "internal"
                    domain["name"] = CustomerPrivacy.MARKER + " private journey"
                else:
                    domain["data_agent"]["visibility"] = "internal"
                    if classified:
                        # This authored plan quotes an E02-restricted actor.
                        # Classify the whole plan, never rewrite its H1 prose.
                        domain["horizon_plan"]["visibility"] = "internal"
                domain["data_agent"]["name"] = CustomerPrivacy.MARKER + " private data agent"
                source = tmp / "blueprint.json"
                source.write_text(json.dumps(bp), encoding="utf-8")
                originals = {p: p.read_bytes() for p in (BLUEPRINT, source)}
                model = tmp / "seed.json"
                code, text = quiet(seed.main, ["--blueprint", str(source), "--out", str(model)])
                self.assertEqual(code, 0, text)
                originals[model] = model.read_bytes()
                out = tmp / "exports"
                code, text, error = ProcessGroundingRawBoundary.call(wrapper.main, [
                    "--data", source, "--ontology", model, "--out-dir", out, "--audience", "customer", "--no-identity"])
                for path, content in originals.items():
                    self.assertEqual(path.read_bytes(), content)
                if not classified:
                    self.assertEqual(code, 2, text + error)
                    self.assertEqual(text, "")
                    self.assertEqual(error, "ERROR: Customer build failed; no success receipt; inspect target\n")
                    self.assertFalse(out.exists())
                    continue
                self.assertEqual(code, 0, text + error)
                tokens = (CustomerPrivacy.MARKER, "Account Research Agent", "D1-A02")
                leaks = [str(path.relative_to(out)) for path in out.rglob("*")
                         if path.is_file() and path.suffix in (".json", ".ttl", ".md", ".html")
                         and any(token in path.read_text(encoding="utf-8") for token in tokens)]
                self.assertEqual(leaks, [])
                ontology = json.loads((out / "ontology/ontology.normalized.json").read_text(encoding="utf-8"))
                self.assertIn("WorkOrder", {e["id"] for e in ontology["entity_types"]})
                self.assertEqual(len(list((out / "ontology").glob("*.md"))), 3)

    def test_customer_wrapper_sanitizes_every_process_export_before_writing(self):
        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "on_customer_wrapper")
        sentinel = CustomerPrivacy.MARKER
        for explicit in (True, False):
            with self.subTest(explicit=explicit), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                bp = CustomerPrivacy().blueprint()
                bp["meta"]["audience"] = "customer"
                bp["domains"][0]["internal"] = True
                bp["domains"][0]["name"] = sentinel + " private journey"
                bp["ontology_feedback"] = [{"id": "WorkOrder", "note": sentinel + " old workshop", "src": ["private28"]}]
                source = tmp / "blueprint.json"
                source.write_text(json.dumps(bp), encoding="utf-8")
                model = mini()
                model["entity_types"][0]["journeys"] = ["D1"]
                model["data_agents"][0]["journey"] = "D1"
                model["data_agents"][0]["products"] = [{"name": "Public data product", "entities": ["Asset"]}]
                model["entity_types"][0]["binding"] = {
                    "table": sentinel + "_binding", "layer": "silver", "item": "lakehouse", "visibility": "internal"}
                model["data_agents"][0]["questions"] = [{"q": sentinel + " question", "internal": True}]
                model["rules"] = [{"text": sentinel + " rule", "visibility": "internal"}]
                model["metrics"] = [{"name": sentinel + " metric", "entity": "Asset", "src": ["private28"]}]
                model["readiness"] = [{"id": "ONT-safe", "item": "Public readiness"}]
                model_path = tmp / "model.json"
                model_path.write_text(json.dumps(model), encoding="utf-8")
                out = tmp / "exports"
                args = ["--data", str(source), "--ontology", str(model_path), "--out-dir", str(out),
                        "--no-identity", "--save-normalized", str(out / "customer.json")]
                if explicit:
                    args += ["--audience", "customer"]
                code, text = quiet(wrapper.main, args)
                self.assertEqual(code, 0, text)
                leaks = [str(path.relative_to(out)) for path in out.rglob("*")
                         if path.is_file() and path.suffix in (".json", ".ttl", ".md", ".html")
                         and sentinel in path.read_text(encoding="utf-8")]
                self.assertEqual(leaks, [], f"private content leaked into {leaks}")
                self.assertEqual(len(list((out / "ontology").glob("*.md"))), 3)

    def test_process_only_wrapper_builds_without_finops(self):
        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "on_wrapper")
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            code, text = quiet(wrapper.main, [
                "--data", str(BLUEPRINT), "--ontology", str(EXAMPLE), "--out-dir", str(tmp),
                "--no-identity", "--save-normalized", str(tmp / "bp.json")])
            self.assertEqual(code, 0, text)
            result = json.loads(text)
            self.assertEqual(result["ontology"]["status"], "ok")
            self.assertNotIn("value_finops", result)
            self.assertFalse((tmp / "value-finops").exists())
            bp = json.loads((tmp / "bp.json").read_text(encoding="utf-8"))
            self.assertEqual(len(bp["ontology"]["entity_types"]), 27)


class BlueprintOntologyFeedback(unittest.TestCase):
    def test_known_unknown_invalid_and_repeated_ontology_feedback(self):
        bpmerge = load("plugin/skills/frontier-blueprint/scripts/merge_feedback.py", "on_bpmerge_edges")
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            bp = apply_.apply(json.loads(BLUEPRINT.read_text(encoding="utf-8")), mini(), lib.Rep())
            source = tmp / "source.json"
            source.write_text(json.dumps(bp), encoding="utf-8")
            feedback = tmp / "feedback.json"
            feedback.write_text(json.dumps({
                "type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                "validations": {
                    "onto:Asset": {"status": "validated", "note": "Synthetic confirmation"},
                    "onto:Nope": {"status": "validated"},
                    "onto:DP-999": {"status": "validated"},
                    "onto:DA-01": {"status": "not a verdict"},
                },
            }), encoding="utf-8")
            output = tmp / "merged.json"
            code, text = quiet(bpmerge.main, ["--blueprint", str(source), "--feedback", str(feedback), "--out", str(output), "--no-bump"])
            self.assertEqual(code, 0, text)
            result = json.loads(text)
            self.assertEqual(result["ontology_feedback"], 1)
            self.assertEqual(result["unknown"], ["onto:Nope", "onto:DP-999"])
            self.assertTrue(result["invalid"])
            first = json.loads(output.read_text(encoding="utf-8"))
            code, text = quiet(bpmerge.main, ["--blueprint", str(output), "--feedback", str(feedback), "--out", str(output), "--no-bump"])
            self.assertEqual(code, 0, text)
            second = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(first["ontology_feedback"], second["ontology_feedback"])
            self.assertEqual(first["evidence"], second["evidence"])


class ProcessSelftest(unittest.TestCase):
    def test_ontology_canon_urls_are_not_reported_as_unrendered_content(self):
        bp = json.loads(BLUEPRINT.read_text(encoding="utf-8"))
        bp["ontology"] = {"sources_doc": [{
            "id": "FI-01", "title": "Fabric ontology overview",
            "url": "https://learn.microsoft.com/en-us/fabric/iq/ontology/overview"}]}
        rep = bpbuild.Report()
        bpbuild.normalise(bp, rep)
        self.assertFalse(any("$.ontology.sources_doc" in warning and "contains a URL" in warning for warning in rep.warnings))

    def test_ontology_risk_requires_current_lineage_integration(self):
        risks = load("plugin/skills/frontier-blueprint/scripts/risks.py", "on_risks_dependency")
        bp = apply_.apply(CustomerPrivacy().blueprint(), CustomerPrivacy().model(), lib.Rep())
        rows = [r for r in risks.fill_risks(bp)["items"] if r.get("origin") == "ontology"]
        self.assertEqual(len(rows), 1, "bounded ontology risk derivation is a proven integration dependency")

    def test_new_selftest_checks_execute_process_behavior(self):
        selftest = load("tools/selftest.py", "on_selftest")
        results = []

        def check(name, condition, detail=""):
            results.append((name, condition, detail))

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            selftest.process_checks(root, BLUEPRINT, check)
            packager = load("tools/build_package.py", "on_selftest_packager")
            code, text = quiet(packager.main, ["--dist", str(root / "dist")])
            self.assertEqual(code, 0, text)
            package = root / "package"
            with zipfile.ZipFile(next((root / "dist").glob("*.zip"))) as archive:
                archive.extractall(package)
            verified = selftest.installed_run(package / "install/prepare_install.py", ["--root", str(package)], root)
            self.assertEqual(verified.returncode, 0, verified.stdout + verified.stderr)
            self.assertTrue(json.loads(verified.stdout)["verified"])
            selftest.installed_core_check(package, root, check)
        expected = {
            "process SAP seeds retain five unknown prerequisites",
            "process current governance separates grouping from access",
            "process conditional SAP products remain unpublishable",
            "process inputs remain byte-identical",
            "installed process seeds unknown SAP prerequisites",
            "installed process current guidance and five artifacts",
            "installed process strict warnings preserve outputs and inputs",
            "installed core has no financial output or consent",
            "installed core current conditional SAP guidance survives",
        }
        self.assertLessEqual(expected, {name for name, _, _ in results})
        self.assertTrue(all(condition for _, condition, _ in results), results)

    def test_seed_date_comes_from_fixed_input_not_wall_clock(self):
        bp = json.loads(BLUEPRINT.read_text(encoding="utf-8"))
        bp["meta"]["date"] = "2026-11-01"
        result = seed.seed(bp, lib.load_patterns(), lib.load_canon())
        self.assertEqual(result["meta"]["date"], "2026-11-01")


class OntologyRiskLineage(unittest.TestCase):
    RID = "R-ONT-28"
    MARKER = "SYNTHETIC_ONTOLOGY_RISK_PRIVATE_28"

    def fixture(self):
        bp = json.loads(BLUEPRINT.read_text(encoding="utf-8"))
        # Neutral privacy fixture: isolate ontology provenance from the bundled
        # engagement's unrelated internal evidence. No source example is edited.
        for evidence in bp["evidence"]:
            evidence["visibility"] = "customer"
        bp["evidence"] += [
            {"id": "public28", "visibility": "customer", "title": "Synthetic public evidence"},
            {"id": "replacement28", "visibility": "customer", "title": "Synthetic corrected evidence"},
            {"id": "private28", "visibility": "internal", "title": "Synthetic private evidence"},
        ]
        onto = mini()
        onto["src"] = ["public28"]
        onto["risks"] = [{
            "id": self.RID, "title": self.MARKER + " risk", "mitigation": self.MARKER + " mitigation",
            "owner": "Synthetic data owner", "likelihood": 3, "impact": 4,
            "entities": ["Asset"], "sources": ["s-fs"], "src": ["public28"],
        }]
        return apply_.apply(bp, onto, lib.Rep())

    def internal_build(self, bp, tmp):
        source = tmp / "risk-source.json"
        source.write_text(json.dumps(bp), encoding="utf-8")
        output = tmp / "risk-internal.json"
        code, text = quiet(bpbuild.main, ["--data", str(source), "--save-normalized", str(output), "--no-product-icons"])
        self.assertEqual(code, 0, text)
        return json.loads(output.read_text(encoding="utf-8"))

    def promote(self, bp, tmp):
        bpmerge = load("plugin/skills/frontier-blueprint/scripts/merge_feedback.py", "on_ontology_risk_merge")
        source = tmp / "risk-promote-source.json"
        source.write_text(json.dumps(bp), encoding="utf-8")
        row = next(r for r in bp["risks"]["items"] if r["id"] == self.RID)
        feedback = tmp / "risk-feedback.json"
        feedback.write_text(json.dumps({
            "type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
            "validations": {
                f"risk:{self.RID}": {"status": "accepted", "note": self.MARKER + " workshop", "source_key": row["source_key"]},
                "risk:R-ONT-unknown": {"status": "accepted"},
            },
        }), encoding="utf-8")
        output = tmp / "risk-promoted.json"
        code, text = quiet(bpmerge.main, ["--blueprint", str(source), "--feedback", str(feedback), "--out", str(output)])
        self.assertEqual(code, 0, text)
        self.assertEqual(json.loads(text)["unknown"], ["risk:R-ONT-unknown"])
        return json.loads(output.read_text(encoding="utf-8"))

    def assert_customer_outputs(self, bp, tmp):
        source = tmp / "risk-customer-source.json"
        source.write_text(json.dumps(bp), encoding="utf-8")
        output = tmp / "customer"
        output.mkdir(exist_ok=True)
        normalized = output / "customer.json"
        code, text = quiet(bpbuild.main, ["--data", str(source), "--audience", "customer", "--no-product-icons",
                                          "--out", str(output / "customer.html"), "--save-normalized", str(normalized)])
        self.assertEqual(code, 0, text)
        scaffold = load("plugin/skills/frontier-solution-design/scripts/scaffold_design_docs.py", "on_ontology_risk_scaffold")
        code, text = quiet(scaffold.main, ["--blueprint", str(normalized), "--out-dir", str(output / "scaffold")])
        self.assertEqual(code, 0, text)
        ontology = tmp / "risk-ontology.json"
        ontology.write_text(json.dumps(bp["ontology"]), encoding="utf-8")
        code, text = quiet(build.main, ["--ontology", str(ontology), "--blueprint", str(source),
                                       "--out-dir", str(output / "ontology"), "--audience", "customer"])
        if lib.private_content(bp["ontology"], bp):
            self.assertEqual(code, 1, text)
            self.assertFalse((output / "ontology").exists())
        else:
            self.assertEqual(code, 0, text)
        leaks = [str(p.relative_to(output)) for p in output.rglob("*")
                 if p.is_file() and self.MARKER in p.read_text(encoding="utf-8")]
        self.assertEqual(leaks, [])

    def test_direct_customer_ontology_risk_entity_and_source_privacy(self):
        for restriction in ("entity flag", "entity visibility", "entity citation", "source flag", "source visibility", "binding visibility"):
            with self.subTest(restriction=restriction), tempfile.TemporaryDirectory() as directory:
                bp = self.fixture()
                entity = bp["ontology"]["entity_types"][0]
                source = bp["ontology"]["sources"][0]
                if restriction == "entity flag":
                    entity["internal"] = True
                elif restriction == "entity visibility":
                    entity["visibility"] = "internal"
                elif restriction == "entity citation":
                    entity["src"] = ["private28"]
                elif restriction == "source flag":
                    source["internal"] = True
                elif restriction == "source visibility":
                    source["visibility"] = "internal"
                else:
                    entity["binding"]["visibility"] = "internal"
                self.assert_customer_outputs(bp, Path(directory))

    def test_promoted_risk_current_citation_correction_is_preserved(self):
        risks = load("plugin/skills/frontier-blueprint/scripts/risks.py", "on_ontology_risk_citations")
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            bp = self.promote(self.internal_build(self.fixture(), tmp), tmp)
            before = next(r for r in bp["risks"]["items"] if r["id"] == self.RID)
            key = before["source_key"]
            bp["ontology"]["risks"][0]["src"] = ["replacement28"]
            bp = self.internal_build(bp, tmp)
            row = next(r for r in bp["risks"]["items"] if r["id"] == self.RID)
            self.assertEqual((row["source_key"], row["status"], row["content_src"]), (key, "accepted", ["replacement28"]))
            self.assertTrue(any(s.startswith("W") for s in row["src"]))
            self.assertEqual(len([r for r in risks.fill_risks(bp)["items"] if r["id"] == self.RID]), 1)
            bp["ontology"]["risks"][0]["src"] = ["private28"]
            self.assert_customer_outputs(bp, tmp)

    def test_promoted_retired_risk_obeys_current_ontology_ancestry(self):
        for restriction in ("root flag", "root visibility", "root citation", "entity flag", "entity citation", "source visibility"):
            with self.subTest(restriction=restriction), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                bp = self.promote(self.internal_build(self.fixture(), tmp), tmp)
                bp["ontology"]["risks"][0]["title"] = "A corrected public title, not the old workshop risk"
                if restriction == "root flag":
                    bp["ontology"]["internal"] = True
                elif restriction == "root visibility":
                    bp["ontology"]["visibility"] = "internal"
                elif restriction == "root citation":
                    bp["ontology"]["src"] = ["private28"]
                elif restriction == "entity flag":
                    bp["ontology"]["entity_types"][0]["internal"] = True
                elif restriction == "entity citation":
                    bp["ontology"]["entity_types"][0]["src"] = ["private28"]
                else:
                    bp["ontology"]["sources"][0]["visibility"] = "internal"
                self.assert_customer_outputs(bp, tmp)

    def test_legacy_ontology_risk_ids_stay_bound_after_retirement(self):
        risks = load("plugin/skills/frontier-blueprint/scripts/risks.py", "on_ontology_risk_ids")
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            bp = self.promote(self.internal_build(self.fixture(), tmp), tmp)
            owned = next(r for r in bp["risks"]["items"] if r["id"] == self.RID)
            original_key = owned.pop("source_key")
            owned.pop("ref")
            bp["risks"].pop("source_ids")
            bp["ontology"]["risks"][0]["title"] = "Corrected ontology risk"
            reg = risks.fill_risks(bp)
            owned = next(r for r in reg["items"] if r["id"] == self.RID)
            self.assertEqual(owned["source_key"], original_key)
            self.assertEqual(reg["source_ids"][original_key], self.RID)
            new = next(r for r in reg["items"] if r.get("origin") == "ontology" and r["id"] != self.RID)
            self.assertNotEqual(new["source_key"], original_key)
            before = [(r["id"], r.get("source_key")) for r in reg["items"]]
            self.assertEqual(before, [(r["id"], r.get("source_key")) for r in risks.fill_risks(bp)["items"]])

    def test_derived_reference_snapshot_is_not_mutated_with_the_source(self):
        risks = load("plugin/skills/frontier-blueprint/scripts/risks.py", "on_ontology_risk_snapshot")
        bp = self.fixture()
        row = next(r for r in risks.fill_risks(bp)["items"] if r["id"] == self.RID)
        bp["ontology"]["risks"][0]["entities"].clear()
        self.assertEqual(row["entities"], ["Asset"], "a retained row must retain its original entity ancestry")

    def test_retired_private_verdict_does_not_restrict_a_new_public_source(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            bp = self.fixture()
            bp["ontology"]["risks"][0]["src"] = ["private28"]
            bp = self.promote(self.internal_build(bp, tmp), tmp)
            current = bp["ontology"]["risks"][0]
            current["title"] = "Replacement public risk"
            current["mitigation"] = "Public replacement mitigation"
            current["src"] = ["replacement28"]
            current.pop("internal", None)
            bp = self.internal_build(bp, tmp)
            self.assert_customer_outputs(bp, tmp)
            customer = json.loads((tmp / "customer/customer.json").read_text(encoding="utf-8"))
            replacement = next(r for r in customer["risks"]["items"] if r["title"] == "Replacement public risk")
            self.assertNotEqual(replacement["id"], self.RID)
            self.assertEqual(replacement["status"], "open", "the old accepted verdict must not move to the new source")


class ReviewD1Regressions(unittest.TestCase):
    MARKER = "D1REVIEWPRIVATE"

    def public_blueprint(self):
        bp = json.loads(BLUEPRINT.read_text(encoding="utf-8"))
        def public(value):
            if isinstance(value, dict):
                value.pop("internal", None)
                value.pop("content_src", None)
                if "visibility" in value:
                    value["visibility"] = "customer"
                for child in value.values():
                    public(child)
            elif isinstance(value, list):
                for child in value:
                    public(child)
        public(bp)
        bp["feedback_loop"]["quadrants"] = []
        bp["evidence"].append({"id": "review-private", "visibility": "internal", "title": "Synthetic private origin"})
        return bp

    def assert_no_export_marker(self, root):
        leaks = [str(path.relative_to(root)) for path in root.rglob("*") if path.is_file()
                 and self.MARKER in path.read_text(encoding="utf-8").upper()]
        self.assertEqual(leaks, [])

    def child_fixture(self, kind, restriction):
        bp = self.public_blueprint()
        domain = bp["domains"][0]
        domain["src"] = ["E01"]
        privacy = {"src": ["E01"]}
        if restriction == "flag":
            privacy["internal"] = True
        elif restriction == "visibility":
            privacy["visibility"] = "internal"
        elif restriction == "citation":
            privacy["src"] = ["review-private"]
        elif restriction == "content citation":
            privacy["content_src"] = ["review-private"]
        if kind == "data agent":
            child = domain["data_agent"]
            child["name"] = self.MARKER + " data agent"
            child["products"][0] = self.MARKER + " data product"
            child.update(privacy)
        elif kind == "KPI":
            child = {"kpi": "Win rate " + self.MARKER, "definition": self.MARKER + " definition",
                     "baseline": "10%", "target": "20%", **privacy}
            domain["kpis"] = [child]
        elif kind == "seam":
            child = {"text": "The " + self.MARKER + " approves every quote", **privacy}
            domain["approval_seam"] = child
            domain["systems"].append("IoT Platform")
        else:
            child = {"text": "Live alarm modelled as " + self.MARKER + "Signal", "iq": ["fabric"], **privacy}
            bp["feedback_loop"]["quadrants"] = [{"pillar": "engage_customers", "journeys": ["D1"], "signals": [child], "src": ["E01"]}]
        return bp

    def test_each_private_seed_child_survives_roundtrip_without_customer_leaks(self):
        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "review_child_wrapper")
        for kind in ("data agent", "KPI", "seam", "signal"):
            for restriction in ("flag", "visibility", "citation", "content citation"):
                with self.subTest(kind=kind, restriction=restriction), tempfile.TemporaryDirectory() as directory:
                    tmp = Path(directory)
                    bp = self.child_fixture(kind, restriction)
                    source = tmp / "blueprint.json"
                    source.write_text(json.dumps(bp), encoding="utf-8")
                    seeded = tmp / "seed.json"
                    code, text = quiet(seed.main, ["--blueprint", str(source), "--out", str(seeded)])
                    self.assertEqual(code, 0, text)
                    self.assertIn(self.MARKER, seeded.read_text(encoding="utf-8").upper(), "fixture must exercise actual derived child content")
                    feedback = tmp / "feedback.json"
                    feedback.write_text(json.dumps({"type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                        "validations": {"onto:DA-01": {"status": "validated", "note": "Synthetic workshop confirmation"}}}), encoding="utf-8")
                    merged = tmp / "merged.json"
                    code, text = quiet(merge.main, ["--ontology", str(seeded), "--feedback", str(feedback), "--out", str(merged)])
                    self.assertEqual(code, 0, text)
                    output = tmp / "customer"
                    code, text = quiet(wrapper.main, ["--data", str(source), "--ontology", str(merged), "--audience", "customer",
                                                      "--out-dir", str(output), "--no-identity", "--save-normalized", str(output / "blueprint.json")])
                    self.assertEqual(code, 0, text)
                    self.assert_no_export_marker(output)

    def test_retired_feedback_target_rebinds_former_entity_and_source_privacy(self):
        bpmerge = load("plugin/skills/frontier-blueprint/scripts/merge_feedback.py", "review_retired_feedback")
        for restriction in ("entity", "source", "all ancestry removed", "legacy no snapshot"):
            with self.subTest(restriction=restriction), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                bp = apply_.apply(self.public_blueprint(), mini(), lib.Rep())
                source = tmp / "blueprint.json"
                source.write_text(json.dumps(bp), encoding="utf-8")
                feedback = tmp / "feedback.json"
                feedback.write_text(json.dumps({"type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                    "validations": {"onto:DA-01": {"status": "validated", "note": self.MARKER + " verdict"}}}), encoding="utf-8")
                merged = tmp / "merged.json"
                code, text = quiet(bpmerge.main, ["--blueprint", str(source), "--feedback", str(feedback), "--out", str(merged)])
                self.assertEqual(code, 0, text)
                bp = json.loads(merged.read_text(encoding="utf-8"))
                bp["ontology"]["data_agents"] = []
                if restriction == "entity":
                    bp["ontology"]["entity_types"][0]["visibility"] = "internal"
                elif restriction == "source":
                    bp["ontology"]["sources"][0]["visibility"] = "internal"
                elif restriction == "all ancestry removed":
                    bp["ontology"]["entity_types"] = []
                    bp["ontology"]["sources"] = []
                    bp["ontology"]["relationship_types"] = []
                else:
                    bp["ontology_feedback"][0].pop("target_ancestry", None)
                    bp["ontology"]["entity_types"][0]["internal"] = True
                rep = bpbuild.Report()
                customer = bpbuild.customer_version(bp, rep)
                self.assertFalse(self.MARKER in json.dumps(customer).upper(), "retired ontology feedback leaked")
                if restriction in ("all ancestry removed", "legacy no snapshot"):
                    self.assertTrue(any("ancestry" in warning and "DA-01" in warning for warning in rep.warnings), rep.warnings)

    def test_public_seed_children_are_retained_in_customer_exports(self):
        wrapper = load("plugin/skills/frontier-blueprint/scripts/build_with_identity.py", "review_public_child_wrapper")
        for kind in ("data agent", "KPI", "seam", "signal"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                source = tmp / "blueprint.json"
                source.write_text(json.dumps(self.child_fixture(kind, "public")), encoding="utf-8")
                model = tmp / "seed.json"
                code, text = quiet(seed.main, ["--blueprint", str(source), "--out", str(model)])
                self.assertEqual(code, 0, text)
                output = tmp / "output"
                code, text = quiet(wrapper.main, ["--data", str(source), "--ontology", str(model), "--audience", "customer",
                                                  "--out-dir", str(output), "--no-identity"])
                self.assertEqual(code, 0, text)
                self.assertTrue(any(self.MARKER in p.read_text(encoding="utf-8").upper() for p in output.rglob("*") if p.is_file()))

    def test_public_retired_feedback_and_replay_keep_one_original_snapshot(self):
        bpmerge = load("plugin/skills/frontier-blueprint/scripts/merge_feedback.py", "review_public_snapshot")
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            bp = apply_.apply(self.public_blueprint(), mini(), lib.Rep())
            source = tmp / "bp.json"
            source.write_text(json.dumps(bp), encoding="utf-8")
            feedback = tmp / "feedback.json"
            feedback.write_text(json.dumps({"type": "frontier-blueprint-feedback", "exported": "2026-11-12T10:00:00Z",
                "validations": {"onto:DA-01": {"status": "validated", "note": "Public workshop observation"}}}), encoding="utf-8")
            merged = tmp / "merged.json"
            code, text = quiet(bpmerge.main, ["--blueprint", str(source), "--feedback", str(feedback), "--out", str(merged)])
            self.assertEqual(code, 0, text)
            bp = json.loads(merged.read_text(encoding="utf-8"))
            snapshot = copy.deepcopy(bp["ontology_feedback"][0]["target_ancestry"])
            self.assertFalse(bp["ontology_feedback"][0].get("internal"))
            bp["ontology"]["entity_types"][0]["src"] = ["E03"]
            source.write_text(json.dumps(bp), encoding="utf-8")
            code, text = quiet(bpmerge.main, ["--blueprint", str(source), "--feedback", str(feedback), "--out", str(merged)])
            self.assertEqual(code, 0, text)
            bp = json.loads(merged.read_text(encoding="utf-8"))
            self.assertEqual(len(bp["ontology_feedback"]), 1)
            self.assertEqual(bp["ontology_feedback"][0]["target_ancestry"], snapshot)
            bp["ontology"]["data_agents"] = []
            rep = bpbuild.Report()
            customer = bpbuild.customer_version(bp, rep)
            self.assertIn("Public workshop observation", json.dumps(customer))
            self.assertFalse(any("ancestry unresolved" in warning for warning in rep.warnings), rep.warnings)

    def test_model_verdict_inherits_private_child_dependencies(self):
        bp = apply_.apply(self.public_blueprint(), mini(), lib.Rep())
        bp["ontology"]["entity_types"][0]["visibility"] = "internal"
        verdict = {"id": "model", "note": self.MARKER + " model workshop", "src": ["E01"],
                   "target_ancestry": lib.feedback_ancestry(bp["ontology"], "model", bp)}
        bp["ontology_feedback"] = [verdict]
        customer = bpbuild.customer_version(bp, bpbuild.Report())
        self.assertFalse(self.MARKER in json.dumps(customer).upper(), "model verdict cannot quote a private child as public")

    def test_malformed_checked_mapping_cannot_validate_or_write(self):
        for defect in ("missing entity", "missing table", "unknown source", "empty sources"):
            with self.subTest(defect=defect), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                model = mini()
                standard = copy.deepcopy(lib.load_cdm()["entities"]["Asset"])
                standard["checked"] = True
                if defect == "missing entity":
                    standard.pop("entity")
                elif defect == "missing table":
                    standard.pop("table")
                elif defect == "unknown source":
                    standard["src"] = ["NOT-A-SOURCE"]
                else:
                    standard["src"] = []
                model["entity_types"][0]["standard"] = standard
                rep = lib.Rep()
                normalized = lib.normalize(model, None, rep)
                self.assertTrue(rep.errors, defect)
                self.assertIs(normalized["entity_types"][0]["standard"]["checked"], False)
                path = tmp / "model.json"
                path.write_text(json.dumps(model), encoding="utf-8")
                code, text = quiet(build.main, ["--ontology", str(path), "--strict", "--out-dir", str(tmp / "output")])
                self.assertEqual(code, 1, text)
                self.assertFalse((tmp / "output").exists())

    def product_model(self, use="grounding", via=None):
        model = mini()
        model["data_products"] = [{"id": "DP-review", "name": "Public product", "entities": ["Asset"],
            "owner": "Synthetic owner", "purpose": "Synthetic purpose", "access": "Reviewed request", "quality": "Assessed",
            "uses": [{"use": use, "via": via or ["MISSING-AGENT"]}]}]
        return model

    def test_product_publication_rejects_unknown_and_wrong_pool_agents(self):
        for use, via in (("grounding", ["MISSING-AGENT"]), ("actions", ["DA-01"])):
            with self.subTest(use=use), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                model = self.product_model(use, via)
                rep = lib.Rep()
                normalized = lib.normalize(model, None, rep)
                self.assertEqual(normalized["stats"]["data_products_ready"], 0)
                self.assertTrue(normalized["data_products"][0]["gaps"])
                self.assertTrue(any(via[0] in message for message in rep.errors + rep.warnings))
                path = tmp / "model.json"
                path.write_text(json.dumps(model), encoding="utf-8")
                code, text = quiet(build.main, ["--ontology", str(path), "--strict", "--out-dir", str(tmp / "output")])
                self.assertEqual(code, 1, text)
                self.assertFalse((tmp / "output").exists())

    def test_product_via_private_agent_is_removed_before_customer_projection(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            model = self.product_model(via=["DA-01"])
            model["data_products"][0]["name"] = self.MARKER + " product"
            model["data_agents"][0]["visibility"] = "internal"
            path = tmp / "model.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            code, text = quiet(build.main, ["--ontology", str(path), "--audience", "customer", "--out-dir", str(tmp / "output")])
            self.assertEqual(code, 0, text)
            self.assert_no_export_marker(tmp / "output")
            normalized = json.loads((tmp / "output/ontology.normalized.json").read_text(encoding="utf-8"))
            self.assertFalse(any("DA-01" in json.dumps(p.get("uses")) for p in normalized["data_products"]))

    def test_product_binding_types_fail_without_rendering_or_writes(self):
        for field in ("via", "producer"):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                model = self.product_model(via=["DA-01"])
                if field == "via":
                    model["data_products"][0]["uses"][0]["via"] = [{"id": "DA-01"}]
                else:
                    model["data_products"][0]["agents"] = [{"id": "DA-01"}]
                rep = lib.Rep()
                lib.normalize(model, None, rep)
                self.assertTrue(rep.errors, "malformed binding types are model errors, not publication warnings")
                path = tmp / "model.json"
                path.write_text(json.dumps(model), encoding="utf-8")
                code, text = quiet(build.main, ["--ontology", str(path), "--out-dir", str(tmp / "output")])
                self.assertEqual(code, 1, text)
                self.assertFalse((tmp / "output").exists())

    def test_product_use_pools_accept_valid_bindings_and_preserve_unknown_gaps(self):
        for use, target in (("grounding", "DA-01"), ("actions", "OA-01"), ("analytics", "SM-01")):
            with self.subTest(use=use):
                model = self.product_model(use, [target])
                model["operations_agents"] = [{"id": "OA-01", "name": "Public operations", "entities": ["Asset"], "rules": ["Public rule"]}]
                model["semantic_models"] = [{"id": "SM-01", "name": "Public model", "facts": ["WorkOrder"], "dimensions": ["Asset", "Date"]}]
                rep = lib.Rep()
                normalized = lib.normalize(model, None, rep)
                self.assertEqual(rep.errors, [])
                self.assertEqual(normalized["stats"]["data_products_ready"], 1)
                self.assertEqual(normalized["data_products"][0]["gaps"], [])
        model = self.product_model()
        normalized = lib.normalize(model)
        self.assertEqual(normalized["data_products"][0]["uses"][0]["via"], ["MISSING-AGENT"])
        self.assertTrue(any("MISSING-AGENT" in gap for gap in normalized["data_products"][0]["gaps"]))

    def test_semantic_model_tie_is_identical_across_hash_seed_processes(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            model = mini()
            model["entity_types"][1]["journeys"] = ["D1"]
            model["metrics"] = [{"name": "Metric A", "journey": "D1", "semantic_model": "Alpha", "measure": "[A]"},
                                {"name": "Metric B", "journey": "D1", "semantic_model": "Beta", "measure": "[B]"}]
            path = tmp / "model.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            results = []
            for hash_seed in ("1", "2", "3", "4"):
                output = tmp / ("output-" + hash_seed)
                process = subprocess.run([sys.executable, str(ROOT / SK / "scripts/build_ontology.py"), "--ontology", str(path), "--out-dir", str(output)],
                    capture_output=True, text=True, check=False, env=dict(os.environ, PYTHONHASHSEED=hash_seed))
                self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
                results.append({p.name: p.read_bytes() for p in output.iterdir()})
            for result in results:
                self.assertTrue(result == results[0], "artifacts differ between fresh hash-seed processes")
                self.assertEqual(json.loads(result["ontology.normalized.json"])["semantic_models"][0]["name"], "Alpha")

    def test_failed_seed_does_not_overwrite_good_or_create_new_output(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            bp = tmp / "blueprint.json"
            bp.write_text(json.dumps(self.public_blueprint()), encoding="utf-8")
            patterns = lib.load_patterns()
            patterns["patterns"][0]["entities"].append({"id": "2Invalid", "name": "Invalid synthetic entity",
                                                        "key": ["id"], "properties": [{"name": "id", "type": "string"}]})
            custom = tmp / "patterns.json"
            custom.write_text(json.dumps(patterns), encoding="utf-8")
            good = tmp / "good.json"
            good.write_bytes(b"previous valid seed\n")
            code, text = quiet(seed.main, ["--blueprint", str(bp), "--patterns", str(custom), "--out", str(good)])
            self.assertEqual(code, 1, text)
            self.assertEqual(good.read_bytes(), b"previous valid seed\n")
            fresh = tmp / "new-output.json"
            code, text = quiet(seed.main, ["--blueprint", str(bp), "--patterns", str(custom), "--out", str(fresh)])
            self.assertEqual(code, 1, text)
            self.assertFalse(fresh.exists())
            missing_parent = tmp / "missing-parent" / "seed.json"
            code, text = quiet(seed.main, ["--blueprint", str(bp), "--patterns", str(custom), "--out", str(missing_parent)])
            self.assertEqual(code, 1, text)
            self.assertFalse(missing_parent.parent.exists())


if __name__ == "__main__":
    unittest.main()
