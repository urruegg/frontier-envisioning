# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Scoped customer question tests; identity tests are added by the next slice."""
import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import zipfile  # noqa: F401 -- shared module reserved for C2 identity tests

from tests.unit._util import ROOT, load

SKILLS = ROOT / "plugin/skills"
BLUE = SKILLS / "frontier-blueprint"
IDENTITY = SKILLS / "frontier-agent-identity"


def script(skill, name):
    with mock.patch.object(sys, "path", [str(skill / "scripts"), *sys.path]):
        return load(f"plugin/skills/{skill.name}/scripts/{name}.py", f"vcp_{name}")


def write(path, value):
    path.write_text(json.dumps(value) + "\n", encoding="utf-8", newline="\n")
    return path


def call(module, args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = module.main([str(x) for x in args])
    return code, out.getvalue(), err.getvalue()


class CustomerQuestions(unittest.TestCase):
    def setUp(self):
        self.cp = script(SKILLS / "frontier-context-discovery", "context_pack")
        self.bb = script(BLUE, "build_blueprint")
        self.seed = script(BLUE, "seed_blueprint")
        self.ctx = {
            "schema": "frontier-context/1.0",
            "customer": {"name": "Caldova Industrial AG", "short": "Caldova"},
            "sources": [
                {"id": "E-PUBLIC", "type": "workshop", "title": "Caldova workshop",
                 "visibility": "customer"},
                {"id": "E-PRIVATE", "type": "note", "title": "VCP_PRIVATE_SOURCE",
                 "visibility": "internal"},
            ],
            "facts": [],
            "journeys": [{"name": "Service"}],
            "open_questions": [
                {"id": "Q-SAFE", "q": "Confirm service volume?", "visibility": "customer",
                 "src": ["E-PUBLIC"]},
                {"id": "Q-UNCITED", "q": "Who owns the baseline?", "visibility": "customer"},
                {"id": "Q-PRIVATE", "q": "VCP_PRIVATE_QUESTION", "visibility": "internal"},
                {"id": "Q-UNLABELLED", "q": "VCP_UNLABELLED_QUESTION"},
                {"id": "Q-MIXED", "q": "VCP_MIXED_QUESTION", "visibility": "customer",
                 "evidence": [{"source": "E-PUBLIC"}, {"source": "E-PRIVATE"}]},
                {"id": "Q-UNKNOWN", "q": "VCP_UNKNOWN_QUESTION", "visibility": "customer",
                 "src": ["E-UNRESOLVED"]},
                {"id": "Q-FLAGGED", "q": "VCP_FLAGGED_QUESTION", "visibility": "customer",
                 "internal": True},
                {"id": "Q-CONTENT", "q": "VCP_CONTENT_QUESTION", "visibility": "customer",
                 "src": ["E-PUBLIC"], "content_src": ["E-PRIVATE"]},
            ],
        }

    def assert_customer_questions(self, text):
        self.assertIn("Confirm service volume?", text)
        self.assertIn("Who owns the baseline?", text)
        for token in (
            "VCP_PRIVATE", "VCP_UNLABELLED", "VCP_MIXED", "VCP_UNKNOWN",
            "VCP_FLAGGED", "VCP_CONTENT", "Q-PRIVATE", "Q-UNLABELLED",
            "Q-MIXED", "Q-UNKNOWN", "Q-FLAGGED", "Q-CONTENT", "E-PRIVATE", "E-UNRESOLVED",
        ):
            self.assertNotIn(token, text)

    def test_internal_retention_customer_filter_and_anonymous_review_gap(self):
        original = copy.deepcopy(self.ctx)
        internal = self.cp.render(self.ctx, "internal")
        for q in self.ctx["open_questions"]:
            self.assertIn(q["q"], internal)
        customer = self.cp.render(self.ctx, "customer")
        self.assert_customer_questions(customer)
        self.assertIn("sharing review", customer.lower())
        self.assertIn("Open questions", customer)
        facts = customer.split("## Facts by category", 1)[1].split("## Open questions", 1)[0]
        self.assertNotIn("Who owns the baseline?", facts)
        self.assertEqual(self.ctx, original)
        report = self.cp.validate(copy.deepcopy(self.ctx))
        self.assertEqual(report["status"], "ok")
        self.assertIn("sharing review", json.dumps(report["gaps"]).lower())
        for field, value in (
            ("src", "E-PUBLIC"), ("content_src", "E-PUBLIC"),
            ("evidence", ["E-PUBLIC"]), ("evidence", "E-PUBLIC"),
            ("evidence", {"source": "E-PUBLIC"}),
        ):
            with self.subTest(field=field, value=value):
                ctx = copy.deepcopy(self.ctx)
                ctx["open_questions"] = [
                    {"q": "Confirm service volume?", "visibility": "customer", field: value},
                    {"q": "Who owns the baseline?", "visibility": "customer"},
                ]
                self.assertEqual(self.cp.validate(ctx)["status"], "ok")
                self.assert_customer_questions(self.cp.render(ctx, "customer"))

    def test_malformed_questions_fail_validation_and_render_without_write(self):
        cases = [
            "text", None, 3, [], {"q": "Question", "visibility": True},
            {"q": "Question", "visibility": "public"}, {"q": 3, "visibility": "customer"},
            {"q": "Question", "src": [3], "visibility": "customer"},
            {"q": "Question", "internal": 1}, {"q": " "},
            {"q": "Question", "content_src": False}, {"q": "Question", "evidence": [3]},
            {"q": "Question", "evidence": [{"source": True}]},
        ]
        containers = [None, {}, "text", 3]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "evidence.md"
            blueprint = root / "blueprint.json"
            target.write_text("previous safe output", encoding="utf-8")
            blueprint.write_text("previous safe blueprint", encoding="utf-8")
            for values in [[bad] for bad in cases] + containers:
                with self.subTest(values=values):
                    ctx = dict(self.ctx, open_questions=values)
                    self.assertEqual(self.cp.validate(ctx)["status"], "error")
                    source = write(root / "context.json", ctx)
                    for audience in ("customer", "internal"):
                        code, _, err = call(
                            self.cp, ["render", source, "--out", target, "--audience", audience],
                        )
                        self.assertEqual(code, 2, err)
                        self.assertEqual(target.read_text(encoding="utf-8"), "previous safe output")
                    code, _, err = call(self.seed, ["--context", source, "--out", blueprint])
                    self.assertEqual(code, 2, err)
                    self.assertEqual(blueprint.read_text(encoding="utf-8"), "previous safe blueprint")

    def test_seed_keeps_privacy_and_direct_blueprint_projection_agrees(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = write(root / "context.json", self.ctx)
            target = root / "blueprint.json"
            code, _, err = call(self.seed, ["--context", source, "--out", target])
            self.assertEqual(code, 0, err)
            bp = json.loads(target.read_text(encoding="utf-8"))
            questions = [q for d in bp["domains"] for qs in d.get("discovery", {}).values() for q in qs]
            safe = next(q for q in questions if q["q"] == "Confirm service volume?")
            for key, value in (("visibility", "customer"), ("src", ["E-PUBLIC"])):
                with self.subTest(seed_field=key):
                    self.assertIn(key, safe)
                    self.assertEqual(safe[key], value)
            for original in self.ctx["open_questions"]:
                seeded = next(q for q in questions if q["q"] == original["q"])
                for key in ("id", "visibility", "internal", "src", "evidence", "content_src"):
                    if key in original:
                        with self.subTest(question=original["id"], seed_field=key):
                            self.assertIn(key, seeded)
                            self.assertEqual(seeded[key], original[key])
            self.assert_customer_questions(json.dumps(self.bb.customer_version(bp, self.bb.Report())))
            for bad in ({"q": "bad", "visibility": 1}, {"q": []}, {"q": "bad", "src": [True]}):
                with self.subTest(bad=bad):
                    bp["domains"][0]["discovery"] = {"Data": [bad]}
                    with self.assertRaises(ValueError):
                        self.bb.customer_version(bp, self.bb.Report())
                    with self.assertRaises(ValueError):
                        self.bb.normalise(copy.deepcopy(bp), self.bb.Report())
            for field, value in (
                ("src", "E-PUBLIC"), ("content_src", "E-PUBLIC"),
                ("evidence", ["E-PUBLIC"]), ("evidence", "E-PUBLIC"),
                ("evidence", {"source": "E-PUBLIC"}),
            ):
                with self.subTest(field=field, value=value):
                    bp["domains"][0]["discovery"] = {"Data": [
                        {"q": "Confirm service volume?", "visibility": "customer", field: value},
                        {"q": "Who owns the baseline?", "visibility": "customer"},
                    ]}
                    self.assert_customer_questions(json.dumps(
                        self.bb.customer_version(bp, self.bb.Report()),
                    ))

    def test_blueprint_internal_shorthand_survives_but_customer_requires_label(self):
        bp = {
            "schema": "frontier-blueprint/1.0",
            "meta": {"customer": "Caldova Industrial AG", "audience": "internal"},
            "evidence": [],
            "domains": [{"id": "D1", "name": "Service",
                         "discovery": {"Data": ["Confirm the Caldova baseline?"]}}],
            "parameters": {"q": "Caldova search parameter", "visibility": "customer"},
        }
        internal = self.bb.normalise(copy.deepcopy(bp), self.bb.Report())
        question = internal["domains"][0]["discovery"]["Data"][0]
        self.assertEqual(question["q"], "Confirm the Caldova baseline?")
        self.assertNotIn("visibility", question)
        self.assertEqual(question["id"], "D1-Q01")
        for source in (bp, internal):
            with self.subTest(normalized=source is internal):
                customer = self.bb.customer_version(copy.deepcopy(source), self.bb.Report())
                self.assertEqual(customer["domains"][0]["discovery"]["Data"], [])
                self.assertEqual(customer["parameters"], bp["parameters"])
                self.assertNotIn("Confirm the Caldova baseline?", json.dumps(customer))
        self.assertEqual(bp["domains"][0]["discovery"]["Data"], ["Confirm the Caldova baseline?"])
        bp["open_questions"] = copy.deepcopy(self.ctx["open_questions"])
        bp["evidence"] = copy.deepcopy(self.ctx["sources"])
        self.assert_customer_questions(json.dumps(self.bb.customer_version(bp, self.bb.Report())))
        for value in (None, {}, "text", [{"q": []}], [{"q": "bad", "visibility": True}]):
            with self.subTest(open_questions=value):
                bp["open_questions"] = value
                with self.assertRaises(ValueError):
                    self.bb.customer_version(bp, self.bb.Report())
                with self.assertRaises(ValueError):
                    self.bb.normalise(copy.deepcopy(bp), self.bb.Report())
        bp.pop("open_questions")
        for text in ("", " "):
            with self.subTest(shorthand=text):
                bp["domains"][0]["discovery"] = {"Data": [text]}
                with self.assertRaises(ValueError):
                    self.bb.customer_version(bp, self.bb.Report())
        bp["domains"][0]["discovery"] = []
        with self.assertRaises(ValueError):
            self.bb.customer_version(bp, self.bb.Report())

    def test_customer_projection_diagnostics_do_not_echo_private_evidence_ids(self):
        bp = {
            "schema": "frontier-blueprint/1.0",
            "meta": {"customer": "Caldova Industrial AG"},
            "evidence": self.ctx["sources"],
            "domains": [{"id": "D1", "name": "Service",
                         "discovery": {"Data": self.ctx["open_questions"]}}],
        }
        rep = self.bb.Report()
        self.bb.customer_version(bp, rep)
        for token in ("E-PRIVATE", "Q-PRIVATE"):
            with self.subTest(removed_token=token):
                self.assertNotIn(token, json.dumps(rep.removed))
        bp["VCP_PRIVATE_PATH"] = {"internal_notes": "VCP_PRIVATE_NOTES"}
        bp["meta"]["internal_terms"] = ["VCP_RESTRICTED_TERM"]
        bp["mission"] = {"statement": "VCP_RESTRICTED_TERM"}
        rep = self.bb.Report()
        self.bb.customer_version(bp, rep)
        self.assertTrue(rep.errors, "restricted-term refusal must remain")
        for token in ("VCP_PRIVATE", "VCP_RESTRICTED_TERM", "E-PRIVATE", "Q-PRIVATE"):
            with self.subTest(report_token=token):
                self.assertNotIn(token, json.dumps(vars(rep)))
