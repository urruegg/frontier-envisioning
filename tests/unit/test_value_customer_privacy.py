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
import zipfile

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

    def assert_effective_evidence_question_withheld(self, source, parents=(), *, source_removed=True):
        private_question = {
            "id": "Q-EFFECTIVE-PRIVATE", "q": "VCP_EFFECTIVE_PRIVATE_QUESTION",
            "visibility": "customer", "src": ["E-CHILD"],
        }
        questions = [
            *copy.deepcopy(self.ctx["open_questions"][:2]), private_question,
            {"id": "Q-PUBLIC-DERIVED", "q": "Confirm the public service baseline?",
             "visibility": "customer", "evidence": "E-PUBLIC-DERIVED"},
        ]
        bp = {
            "schema": "frontier-blueprint/1.0",
            "meta": {"customer": "Caldova Industrial AG", "audience": "internal"},
            "evidence": [
                copy.deepcopy(self.ctx["sources"][0]),
                {"id": "E-INTERNAL", "title": "VCP_EFFECTIVE_PRIVATE_SOURCE",
                 "visibility": "internal", "source": "VCP_PRIVATE_STORAGE"},
                {"id": "E-CHILD", "title": "Caldova workshop summary", "visibility": "customer", **source},
                *copy.deepcopy(parents),
                {"id": "E-PUBLIC-DERIVED", "title": "Caldova public workshop summary",
                 "visibility": "customer", "content_src": "E-PUBLIC"},
            ],
            "open_questions": copy.deepcopy(questions),
            "domains": [{"id": "D1", "name": "Service", "discovery": {"Data": copy.deepcopy(questions)},
                         "orchestrator": {"id": "D1-LEAD", "name": "Service Lead", "autonomy": "Assist"}}],
        }
        original = copy.deepcopy(bp)
        original_bytes = json.dumps(bp).encode("utf-8")
        rep = self.bb.Report()
        internal = self.bb.normalise(copy.deepcopy(bp), rep)
        internal_before = copy.deepcopy(internal)
        for values in (internal["open_questions"], internal["domains"][0]["discovery"]["Data"]):
            self.assertEqual(values, questions)
        template = self.bb.DEFAULT_TEMPLATE.read_text(encoding="utf-8")
        self.assertIn(private_question["q"], self.bb.render(internal, template))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            input_path = write(root / "blueprint.json", bp)
            input_bytes = input_path.read_bytes()
            for entrypoint in ("projection", "cli"):
                with self.subTest(entrypoint=entrypoint):
                    if entrypoint == "projection":
                        customer = self.bb.customer_version(internal, rep)
                        html = self.bb.render(customer, template)
                        report = vars(rep)
                    else:
                        normalized, output, report_path = (root / name for name in (
                            "customer.json", "customer.html", "report.json",
                        ))
                        code, stdout, err = call(self.bb, [
                            "--data", input_path, "--audience", "customer", "--no-product-icons",
                            "--save-normalized", normalized, "--out", output, "--report", report_path,
                        ])
                        self.assertEqual(code, 0, stdout + err)
                        customer = json.loads(normalized.read_text(encoding="utf-8"))
                        html = output.read_text(encoding="utf-8")
                        report = json.loads(report_path.read_text(encoding="utf-8"))
                        self.assertEqual(report["errors"], [])
                        for token in ("E-CHILD", "E-INTERNAL", "Q-EFFECTIVE-PRIVATE", "VCP_"):
                            self.assertNotIn(token, stdout + err)
                    for values in (customer["open_questions"], customer["domains"][0]["discovery"]["Data"]):
                        self.assertNotIn(private_question, values)
                        self.assertNotIn("E-CHILD", json.dumps(values))
                    for text in (json.dumps(customer), html):
                        self.assertNotIn(private_question["q"], text)
                        self.assertNotIn(private_question["id"], text)
                        if source_removed:
                            self.assertNotIn("E-CHILD", text)
                        self.assertIn("Confirm service volume?", text)
                        self.assertIn("Who owns the baseline?", text)
                        self.assertIn("Confirm the public service baseline?", text)
                    self.assertIn("sharing review", json.dumps(report).lower())
                    for token in ("E-CHILD", "E-INTERNAL", "Q-EFFECTIVE-PRIVATE", "VCP_", "VCP_PRIVATE_STORAGE"):
                        self.assertNotIn(token, json.dumps(report))
                    self.assertEqual(input_path.read_bytes(), input_bytes)
        self.assertEqual(internal, internal_before)
        self.assertEqual(bp, original)
        self.assertEqual(json.dumps(bp).encode("utf-8"), original_bytes)

    def test_direct_customer_question_withholds_flagged_customer_evidence(self):
        self.assert_effective_evidence_question_withheld({"internal": True})

    def test_direct_customer_question_withholds_inherited_private_evidence(self):
        cases = [
            ({"content_src": ["E-INTERNAL"]}, (), True),
            ({"src": "E-INTERNAL"}, (), True),
            ({"content_src": ["E-PARENT"]}, (
                {"id": "E-PARENT", "title": "Caldova prior summary", "visibility": "customer",
                 "content_src": ["E-INTERNAL"]},
            ), False),
            ({"content_src": ["E-PUBLIC", "E-INTERNAL"]}, (), False),
            ({"evidence": [{"source": "E-INTERNAL"}]}, (), False),
            ({"content_src": ["E-UNKNOWN"]}, (), False),
        ]
        for source, parents, source_removed in cases:
            with self.subTest(source=source):
                self.assert_effective_evidence_question_withheld(source, parents, source_removed=source_removed)


class CustomerPublication(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.wrapper = script(BLUE, "build_with_identity")
        self.bp = json.loads((BLUE / "examples/caldova-blueprint.json").read_text(encoding="utf-8"))
        self.bp["meta"]["audience"] = "internal"
        self.bp["meta"]["internal_terms"] = ["VCP_PRIVATE_SENTINEL"]
        # This canonical plan names excluded D1-A02. Classify the known-private
        # block in the TEMPORARY positive input, not in the canonical example.
        # A separate test requires refusal of the unmarked canonical input.
        self.bp["domains"][0]["horizon_plan"]["internal"] = True
        self.bp["evidence"].append({
            "id": "E-VCP-PRIVATE", "visibility": "internal", "type": "note",
            "title": "VCP_PRIVATE_SENTINEL",
        })
        self.bp["domains"][0]["agents"].append({
            "id": "A-VCP-PRIVATE", "name": "VCP_PRIVATE_SENTINEL", "internal": True,
            "technology": "Copilot Studio", "src": ["E-VCP-PRIVATE"],
        })
        self.bp["domains"][0]["discovery"] = {"Data": [
            {"id": "Q-VCP-PRIVATE", "q": "VCP_PRIVATE_SENTINEL", "visibility": "internal"},
            {"id": "Q-VCP-PUBLIC", "q": "Confirm the Caldova baseline?", "visibility": "customer"},
        ]}
        self.source = write(self.root / "blueprint.json", self.bp)
        self.before = self.source.read_bytes()
        self.tokens = ("VCP_PRIVATE_SENTINEL", "E-VCP-PRIVATE", "A-VCP-PRIVATE", "Q-VCP-PRIVATE")

    def args(self, out, *extra):
        return [
            "--data", self.source, "--out-dir", out, "--audience", "customer", "--no-png",
            "--save-normalized", self.root / (out.name + "-normalized.json"),
            "--report", self.root / (out.name + "-report.json"), *extra,
        ]

    def assert_no_tokens(self, text):
        for token in self.tokens:
            self.assertNotIn(token.casefold(), text.casefold())

    def assert_safe(self, out, *, identity=True):
        for path in out.rglob("*"):
            self.assert_no_tokens(path.relative_to(out).as_posix())
            if path.is_file():
                self.assert_no_tokens(path.read_bytes().decode("utf-8", errors="ignore"))
        normalized = self.root / (out.name + "-normalized.json")
        report = self.root / (out.name + "-report.json")
        for path in (normalized, report):
            self.assert_no_tokens(path.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(normalized.read_text(encoding="utf-8"))["meta"]["audience"], "customer")
        self.assertEqual(self.source.read_bytes(), self.before)
        if not identity:
            self.assertFalse((out / "identity").exists())
            return
        configs = list((out / "identity").glob("*/config/agent-identity.json"))
        self.assertEqual(len(configs), 1)
        cfg = json.loads(configs[0].read_text(encoding="utf-8"))
        self.assertEqual(cfg["audience"], "customer")
        self.assertEqual(cfg["customer"]["name"], self.bp["meta"]["customer"])
        self.assertEqual(cfg["source"]["blueprint"], self.bp["meta"]["id"])
        self.assertEqual(cfg["source"]["audience"], "customer")
        self.assertNotIn("A-VCP-PRIVATE", {a["id"] for a in cfg["agents"]})
        archives = list((out / "identity").glob("*.zip"))
        self.assertEqual(len(archives), 1)
        with zipfile.ZipFile(archives[0]) as archive:
            self.assertIsNone(archive.testzip())
            kit_configs = [n for n in archive.namelist() if n.endswith("/config/agent-identity.json")]
            self.assertEqual(len(kit_configs), 1)
            self.assertEqual(json.loads(archive.read(kit_configs[0])), cfg)
            for name in archive.namelist():
                self.assert_no_tokens(name + archive.read(name).decode("utf-8", errors="ignore"))
        bpis = list((out / "identity").glob("*-blueprint-identity.json"))
        self.assertEqual(len(bpis), 1)
        bpi = json.loads(bpis[0].read_text(encoding="utf-8"))
        self.assertEqual(bpi["meta"]["audience"], "customer")
        self.assertEqual(bpi["identity"]["package"], archives[0].name)

    def assert_refused(self, out, result):
        code, stdout, stderr = result
        self.assertEqual(code, 2, (stdout, stderr))
        self.assertEqual(stdout, "", "failure must issue no success receipt")
        self.assert_no_tokens(stderr)
        self.assertFalse(out.exists())
        for suffix in ("-normalized.json", "-report.json"):
            self.assertFalse((self.root / (out.name + suffix)).exists())
        self.assertEqual(self.source.read_bytes(), self.before)

    def explicit_inputs(self):
        cfg = json.loads((IDENTITY / "examples/caldova-agent-identity.json").read_text(encoding="utf-8"))
        palette = json.loads((IDENTITY / "examples/caldova-palette.json").read_text(encoding="utf-8"))
        return cfg, palette

    def test_real_seed_and_apply_project_customer_before_derivation_and_repeat(self):
        observed = []
        real_run = self.wrapper.run

        def observe(child, *args):
            if child.name in ("seed_identity.py", "apply_identity.py"):
                path = Path(args[args.index("--blueprint") + 1])
                doc = json.loads(path.read_text(encoding="utf-8"))
                observed.append((child.name, doc))
            return real_run(child, *args)

        archives = []
        with mock.patch.object(self.wrapper, "run", side_effect=observe):
            for name in ("first", "second"):
                out = self.root / name
                code, stdout, stderr = call(self.wrapper, self.args(out))
                self.assertEqual(code, 0, (stdout, stderr))
                for component, document in observed[-2:]:
                    with self.subTest(component=component):
                        self.assertEqual(document["meta"]["audience"], "customer")
                        self.assert_no_tokens(json.dumps(document))
                summary = json.loads(stdout)
                self.assertEqual(summary.get("audience"), "customer")
                self.assert_no_tokens(stdout)
                self.assertNotIn(self.tmp.name, json.dumps(summary["identity"]))
                self.assertNotIn("seed_report", summary)
                self.assert_safe(out)
                self.assertFalse((out / "value-finops").exists())
                archives.append(next((out / "identity").glob("*.zip")).read_bytes())
        self.assertEqual([name for name, _ in observed],
                         ["seed_identity.py", "apply_identity.py"] * 2)
        for name, document in observed:
            with self.subTest(component=name):
                self.assertEqual(document["meta"]["audience"], "customer")
                self.assert_no_tokens(json.dumps(document))
        self.assertEqual(archives[0], archives[1])

    def test_explicit_actual_config_palette_brand_are_projected_without_source_mutation(self):
        cfg, palette = self.explicit_inputs()
        private = copy.deepcopy(cfg["agents"][0])
        private.update(id="A-VCP-PRIVATE", internal=True, stem="VCP_PRIVATE_SENTINEL")
        cfg["agents"].append(private)
        cfg["internal_notes"] = palette["internal_notes"] = "VCP_PRIVATE_SENTINEL"
        brand = {"schema": "frontier-brand/1.0", "customer": "Caldova Industrial AG",
                 "short": "Caldova", "internal_notes": "VCP_PRIVATE_SENTINEL"}
        sources = [write(self.root / name, doc) for name, doc in (
            ("identity.json", cfg), ("palette.json", palette), ("brand.json", brand),
        )]
        before = {p: p.read_bytes() for p in sources}
        out = self.root / "explicit"
        result = call(self.wrapper, self.args(
            out, "--identity-config", sources[0], "--palette", sources[1], "--brand", sources[2],
        ))
        self.assertEqual(result[0], 0, result[1:])
        self.assert_safe(out)
        for path, content in before.items():
            self.assertEqual(path.read_bytes(), content)

    def test_requested_identity_failure_is_not_no_identity_success(self):
        out = self.root / "failed-identity"
        with mock.patch.object(self.wrapper, "build_identity",
                               side_effect=self.wrapper.IdentityError("VCP_PRIVATE_SENTINEL")):
            self.assert_refused(out, call(self.wrapper, self.args(out)))
        out = self.root / "explicit-no-identity"
        code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
        self.assertEqual(code, 0, (stdout, stderr))
        self.assertIsNone(json.loads(stdout)["identity"])
        self.assert_safe(out, identity=False)

    def test_conflicting_target_and_failed_projection_refuse_before_identity(self):
        out = self.root / "occupied"
        out.mkdir()
        unrelated = out / "unrelated.txt"
        unrelated.write_bytes(b"unrelated original bytes")
        with mock.patch.object(self.wrapper, "build_identity") as identity:
            code, stdout, stderr = call(self.wrapper, self.args(out))
        self.assertEqual(code, 2, (stdout, stderr))
        self.assertEqual(stdout, "")
        identity.assert_not_called()
        self.assertEqual(list(out.iterdir()), [unrelated])
        self.assertEqual(unrelated.read_bytes(), b"unrelated original bytes")
        bad = copy.deepcopy(self.bp)
        bad["meta"]["subtitle"] = "VCP_PRIVATE_SENTINEL"
        write(self.source, bad)
        self.before = self.source.read_bytes()
        out = self.root / "bad-projection"
        with mock.patch.object(self.wrapper, "build_identity") as identity:
            self.assert_refused(out, call(self.wrapper, self.args(out)))
        identity.assert_not_called()

    def test_root_restricted_unresolved_and_malformed_identity_inputs_and_theme_refuse(self):
        cfg, palette = self.explicit_inputs()
        for index, patch in enumerate((
            {"src": ["E-VCP-PRIVATE"]}, {"src": ["E-UNKNOWN"]},
            {"src": ["E01", "E-VCP-PRIVATE"]}, {"visibility": "internal"},
            {"visibility": "public"}, {"src": [3]}, {"evidence": [{"source": True}]},
        )):
            for component in ("config", "palette"):
                with self.subTest(component=component, patch=patch):
                    doc, pal = copy.deepcopy(cfg), copy.deepcopy(palette)
                    (doc if component == "config" else pal).update(patch)
                    config = write(self.root / "explicit.json", doc)
                    colors = write(self.root / "palette.json", pal)
                    out = self.root / f"refused-{component}-{index}"
                    self.assert_refused(out, call(self.wrapper, self.args(
                        out, "--identity-config", config, "--palette", colors,
                    )))
        theme = self.root / "corrupt.thmx"
        theme.write_bytes(b"not an Office ZIP")
        out = self.root / "corrupt-theme"
        self.assert_refused(out, call(self.wrapper, self.args(out, "--theme", theme)))

    def test_real_customer_value_keeps_null_cost_basis_and_invalid_value_refuses(self):
        value = {
            "schema": "frontier-value/1.0", "currency": "CHF", "horizon_years": 1,
            "discount_rate": 0, "assumptions": [],
            "use_cases": [{
                "id": self.bp["domains"][0]["use_cases"][0]["id"], "name": "Caldova benefit",
                "agents": [], "levers": [{"id": "L1", "formula": "100", "category": "cash"}],
            }],
        }
        source = write(self.root / "value.json", value)
        before = source.read_bytes()
        out = self.root / "value"
        code, stdout, stderr = call(self.wrapper, self.args(out, "--value", source, "--no-identity"))
        self.assertEqual(code, 0, (stdout, stderr))
        self.assert_safe(out, identity=False)
        self.assertEqual(source.read_bytes(), before)
        normalized = json.loads((self.root / "value-normalized.json").read_text(encoding="utf-8"))
        totals = normalized["value_case"]["totals"]
        self.assertIsNone(totals["npv"])
        self.assertEqual(totals["cost_basis"]["status"], "unavailable")
        self.assertFalse((out / "value-finops/value.json").exists())
        self.assertEqual(list((out / "value-finops").iterdir()),
                         [out / "value-finops/blueprint-value-finops.json"])
        self.assertIsNone(json.loads(
            (out / "value-finops/blueprint-value-finops.json").read_text(encoding="utf-8"),
        )["value_case"]["totals"]["npv"])
        write(source, dict(value, horizon_years="invalid"))
        invalid = source.read_bytes()
        out = self.root / "invalid-value"
        self.assert_refused(out, call(self.wrapper, self.args(out, "--value", source, "--no-identity")))
        self.assertEqual(source.read_bytes(), invalid)

    def test_complete_actual_identity_reference_and_shape_policy(self):
        cfg, palette = self.explicit_inputs()
        for index, patch in enumerate((
            {"customer": {"name": "Caldova mismatched", "short": "Caldova"}},
            {"source": {"blueprint": "unresolved-blueprint"}},
            {"schema": "unsupported/1.0"}, {"agents": [{"id": "A-UNKNOWN"}]},
            {"agents": [3]},
        )):
            with self.subTest(patch=patch):
                config = write(self.root / "config.json", dict(cfg, **patch))
                colors = write(self.root / "colors.json", palette)
                out = self.root / f"bad-binding-{index}"
                self.assert_refused(out, call(self.wrapper, self.args(
                    out, "--identity-config", config, "--palette", colors,
                )))
        # Citation shorthand is part of the existing API, not a new format.
        cfg["src"] = "E01"
        cfg["content_src"] = "E01"
        config = write(self.root / "config.json", cfg)
        colors = write(self.root / "colors.json", palette)
        out = self.root / "safe-shorthand"
        code, stdout, stderr = call(self.wrapper, self.args(
            out, "--identity-config", config, "--palette", colors,
        ))
        self.assertEqual(code, 0, (stdout, stderr))
        self.assert_safe(out)

    def test_tampered_private_kit_or_zip_cannot_be_certified(self):
        real_identity = self.wrapper.build_identity
        for kind in ("tree", "zip", "policy"):
            with self.subTest(kind=kind):
                def tamper(*args, **kwargs):
                    result = real_identity(*args, **kwargs)
                    identity = args[4]["identity"]
                    if kind == "tree":
                        (Path(identity["kit"]) / "restricted.txt").write_text(
                            "VCP_PRIVATE_SENTINEL", encoding="utf-8",
                        )
                    elif kind == "zip":
                        with zipfile.ZipFile(identity["zip"], "a") as archive:
                            archive.writestr("restricted.txt", "VCP_PRIVATE_SENTINEL")
                    else:
                        # Not a sentinel: labelled private content must fail the
                        # primary policy check even in a CRC-valid, matching ZIP.
                        config = Path(identity["kit"]) / "config/agent-identity.json"
                        doc = json.loads(config.read_text(encoding="utf-8"))
                        doc["internal_notes"] = "Caldova staff-only projection marker"
                        content = (json.dumps(doc) + "\n").encode("utf-8")
                        config.write_bytes(content)
                        with zipfile.ZipFile(identity["zip"]) as archive:
                            members = [(info, archive.read(info)) for info in archive.infolist()]
                        with zipfile.ZipFile(identity["zip"], "w") as archive:
                            for info, data in members:
                                archive.writestr(info, content if info.filename.endswith(
                                    "/config/agent-identity.json") else data)
                    return result

                out = self.root / f"tampered-{kind}"
                with mock.patch.object(self.wrapper, "build_identity", side_effect=tamper):
                    self.assert_refused(out, call(self.wrapper, self.args(out)))

    def test_malformed_identity_metadata_returns_a_bounded_refusal(self):
        cfg, palette = self.explicit_inputs()
        for field in ("customer", "source"):
            with self.subTest(field=field):
                config = write(self.root / "metadata.json", dict(cfg, **{field: []}))
                colors = write(self.root / "metadata-palette.json", palette)
                out = self.root / ("malformed-" + field)
                try:
                    result = call(self.wrapper, self.args(
                        out, "--identity-config", config, "--palette", colors,
                    ))
                except Exception as error:
                    self.fail("Malformed metadata must return refusal, not " + type(error).__name__)
                self.assert_refused(out, result)

    def test_publication_io_failure_never_deletes_or_certifies_partial_targets(self):
        if sys.platform == "linux":
            self._posix_fault_matrix(("first-write", "other-writer"))
            return
        real_open, real_unlink = Path.open, Path.unlink
        for kind in ("first-write", "other-writer"):
            with self.subTest(kind=kind):
                out = self.root / f"io-{kind}"
                html = out / "Caldova - Frontier Company Blueprint.html"
                normalized = self.root / (out.name + "-normalized.json")

                def fail_open(path, mode="r", *args, **kwargs):
                    if mode == "xb":
                        if kind == "first-write" and path == html:
                            raise OSError("VCP_PRIVATE_SENTINEL")
                        if kind == "other-writer" and path == normalized:
                            real_unlink(html)  # Another writer, NOT publisher cleanup.
                            with real_open(html, "wb") as stream:
                                stream.write(b"unrelated replacement bytes")
                            raise OSError("VCP_PRIVATE_SENTINEL")
                    return real_open(path, mode, *args, **kwargs)

                with mock.patch.object(Path, "open", fail_open), \
                        mock.patch.object(Path, "unlink", side_effect=OSError("denied")) as unlink, \
                        mock.patch.object(Path, "rmdir", side_effect=OSError("denied")) as rmdir:
                    code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
                self.assertEqual(code, 2, (stdout, stderr))
                self.assertEqual(stdout, "")
                self.assertIn("publication incomplete; cleanup incomplete", stderr.lower())
                self.assert_no_tokens(stderr)
                unlink.assert_not_called()
                rmdir.assert_not_called()
                self.assertTrue(out.exists())
                self.assertFalse(normalized.exists())
                self.assertFalse((self.root / (out.name + "-report.json")).exists())
                if kind == "other-writer":
                    self.assertEqual(html.read_bytes(), b"unrelated replacement bytes")
                # An uncertified target must not be silently reused.
                code, stdout, _ = call(self.wrapper, self.args(out, "--no-identity"))
                self.assertEqual(code, 2)
                self.assertEqual(stdout, "")
                self.assertEqual(self.source.read_bytes(), self.before)

    def test_real_office_theme_is_extracted_privately_and_parse_failure_is_explicit(self):
        slots = {
            "dk1": "1F2A33", "lt1": "FFFFFF", "dk2": "0B3954", "lt2": "E8EEF2",
            "accent1": "0F6CBD", "accent2": "00827F", "accent3": "107C41",
            "accent4": "C0541A", "accent5": "6B4FA0", "accent6": "F2B544",
            "hlink": "0F6CBD", "folHlink": "6B4FA0",
        }
        xml = (
            '<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Caldova">'
            '<a:themeElements><a:clrScheme name="Caldova">'
            + "".join(f'<a:{key}><a:srgbClr val="{color}"/></a:{key}>' for key, color in slots.items())
            + '</a:clrScheme><a:fontScheme name="Caldova">'
            '<a:majorFont><a:latin typeface="Aptos"/></a:majorFont>'
            '<a:minorFont><a:latin typeface="Aptos"/></a:minorFont>'
            '</a:fontScheme></a:themeElements></a:theme>'
        )
        theme = self.root / "Caldova.thmx"
        with zipfile.ZipFile(theme, "w") as archive:
            archive.writestr("theme/theme/theme1.xml", xml)
        before = theme.read_bytes()
        observed = []
        real_run = self.wrapper.run

        def observe(child, *args):
            if child.name == "read_office_theme.py":
                observed.append(args)
            return real_run(child, *args)

        out = self.root / "theme"
        with mock.patch.object(self.wrapper, "run", side_effect=observe):
            code, stdout, stderr = call(self.wrapper, self.args(out, "--theme", theme))
        self.assertEqual(code, 0, (stdout, stderr))
        self.assert_safe(out)
        self.assertEqual(theme.read_bytes(), before)
        self.assertEqual(len(observed), 1)
        args = observed[0]
        self.assertIn("--customer", args)
        self.assertEqual(args[args.index("--customer") + 1], self.bp["meta"]["customer"])
        self.assertFalse(Path(args[args.index("--out") + 1]).is_relative_to(out))
        with zipfile.ZipFile(theme, "w") as archive:
            archive.writestr("theme/theme/theme1.xml", "<malformed")
        invalid = theme.read_bytes()
        out = self.root / "malformed-theme"
        self.assert_refused(out, call(self.wrapper, self.args(out, "--theme", theme)))
        self.assertEqual(theme.read_bytes(), invalid)

    def test_customer_history_withholds_whole_restricted_entries_and_keeps_safe_history(self):
        cfg, palette = self.explicit_inputs()
        # A retained actor's colliding name is not a restricted binding.
        public_agent = self.bp["domains"][0]["agents"][0]
        excluded = next(a for a in self.bp["domains"][0]["agents"] if a["id"] == "D1-A02")
        excluded["name"] = public_agent["name"]
        write(self.source, self.bp)
        self.before = self.source.read_bytes()
        safe = {
            "version": "0.9.0", "date": "2026-09-30",
            "items": ["Retained actor " + public_agent["name"] + "; proposed D1-A020 remains unresolved."],
        }
        unknown = {"version": "0.8.0", "date": "2026-08-30",
                   "items": ["Caldova workshop record for A-UNKNOWN, kept verbatim."]}
        # One restricted item withholds the WHOLE entry, not just that item.
        restricted_name = {
            "version": "0.7.0", "date": "2026-07-30",
            "items": ["Caldova private actor VCP_PRIVATE_SENTINEL", "Do not retain half this entry."],
        }
        cfg["changelog"].extend([safe, unknown, restricted_name])
        config = write(self.root / "history-config.json", cfg)
        colors = write(self.root / "history-colors.json", palette)
        before = {p: p.read_bytes() for p in (config, colors)}
        out = self.root / "history"
        code, stdout, stderr = call(self.wrapper, self.args(
            out, "--identity-config", config, "--palette", colors,
        ))
        self.assertEqual(code, 0, (stdout, stderr))
        self.assert_safe(out)
        kit_config = next((out / "identity").glob("*/config/agent-identity.json"))
        customer = json.loads(kit_config.read_text(encoding="utf-8"))
        self.assertEqual(customer["changelog"], [safe, unknown])
        history = (kit_config.parents[1] / "CHANGELOG.md").read_text(encoding="utf-8")
        for entry in (safe, unknown):
            self.assertIn(entry["version"], history)
            self.assertIn(entry["date"], history)
            for item in entry["items"]:
                self.assertIn(item, history)
        self.assertNotIn("Do not retain half this entry.", history)
        self.assertNotIn("2026-10-30", history)
        self.assertIn("Customer history is projected; original retained internally", stdout)
        self.assert_no_tokens(stdout)
        for path, content in before.items():
            self.assertEqual(path.read_bytes(), content)

    def test_explicit_empty_customer_history_must_not_generate_a_replacement_event(self):
        cfg, _ = self.explicit_inputs()
        cfg["audience"] = "customer"
        cfg["changelog"] = []
        original = copy.deepcopy(cfg)
        kit_scripts = IDENTITY / "kit/scripts"
        with mock.patch.object(sys, "path", [str(kit_scripts), *sys.path]):
            docs = load("plugin/skills/frontier-agent-identity/kit/scripts/identity_docs.py",
                        "vcp_history_docs")
            history = docs.changelog_md(cfg)
        self.assertEqual(cfg, original)
        self.assertNotIn("First version.", history, "empty projected history is not a new audit event")
        self.assertNotIn("## 1.0.0", history)
        self.assertIn("Customer history is projected; original retained internally", history)

    def test_history_generator_retains_internal_fallback_and_customer_events_verbatim(self):
        cfg, _ = self.explicit_inputs()
        kit_scripts = IDENTITY / "kit/scripts"
        with mock.patch.object(sys, "path", [str(kit_scripts), *sys.path]):
            docs = load("plugin/skills/frontier-agent-identity/kit/scripts/identity_docs.py",
                        "vcp_history_control_docs")
        for audience in (None, "internal"):
            with self.subTest(audience=audience):
                document = dict(cfg, changelog=[])
                if audience:
                    document["audience"] = audience
                self.assertEqual(docs.changelog_md(document),
                                 "# Changelog\n\n## 1.0.0 - 2026-10-30\n\n- First version.\n")
        safe = {"version": "0.9.0", "date": "2026-09-30",
                "items": ["Caldova accepted this exact wording.", "No rewritten history."]}
        document = dict(cfg, audience="customer", changelog=[safe])
        original = copy.deepcopy(document)
        self.assertEqual(docs.changelog_md(document),
                         "# Changelog\n\nCustomer history is projected; original retained internally\n\n"
                         "## 0.9.0 - 2026-09-30\n\n- Caldova accepted this exact wording.\n"
                         "- No rewritten history.\n")
        self.assertEqual(document, original)

    def test_malformed_customer_history_shape_refuses_before_derivation(self):
        cfg, _ = self.explicit_inputs()
        cfg["agents"] = []  # Isolate history shape from the fixture's private agent citations.
        lib = self.wrapper.blueprint_library()
        for history in (
            None, {}, ["Caldova text"], [{"version": "1.0.0", "date": "2026-10-30", "items": "text"}],
            [{"version": True, "date": "2026-10-30", "items": []}],
            [{"version": "1.0.0", "items": []}],
            [{"version": "1.0.0", "date": "2026-10-30", "items": [3]}],
        ):
            with self.subTest(history=history):
                document = dict(cfg, changelog=history)
                before = copy.deepcopy(document)
                with self.assertRaises(ValueError):
                    self.wrapper.customer_identity_input(lib, self.bp, document)
                self.assertEqual(document, before)

    def test_restricted_actor_prose_is_refused_without_internal_term_masking(self):
        private = next(a for a in self.bp["domains"][0]["agents"] if a["id"] == "D1-A02")
        private["name"] = "Caldova Restricted Adviser"
        public_case = {
            "id": "UC-VCP-PUBLIC", "name": "Caldova public case", "horizon": "H1",
            "value": 3, "feasibility": 5, "agents": ["D1-A01"],
            "problem": "Synthetic customer case", "src": ["E01"],
        }
        self.bp["domains"][0]["use_cases"].append(public_case)
        for index, prose in enumerate(("Discuss CALDOVA RESTRICTED ADVISER", "Discuss d1-a02")):
            with self.subTest(prose=prose):
                public_case["name"] = prose
                write(self.source, self.bp)
                self.before = self.source.read_bytes()
                out = self.root / f"restricted-prose-{index}"
                self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))
        # An exact retained-name collision and unrelated/prefix-extended IDs
        # are not proof of a restricted reference.
        self.bp["domains"][0]["agents"][0]["name"] = private["name"]
        public_case["name"] = (
            "Discuss Caldova Restricted Adviser with A-UNKNOWN and D1-A02-EXT"
        )
        write(self.source, self.bp)
        self.before = self.source.read_bytes()
        out = self.root / "safe-reference-collision"
        code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
        self.assertEqual(code, 0, (stdout, stderr))
        self.assert_safe(out, identity=False)

    def test_unmarked_canonical_restricted_plan_prose_is_refused(self):
        canonical = json.loads((BLUE / "examples/caldova-blueprint.json").read_text(encoding="utf-8"))
        self.assertIn("Account Research Agent", canonical["domains"][0]["horizon_plan"]["H1"])
        write(self.source, canonical)
        self.before = self.source.read_bytes()
        out = self.root / "unmarked-canonical"
        self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))

    def test_private_staging_path_spellings_refuse_before_first_public_mkdir(self):
        real_run, real_mkdir = self.wrapper.run, Path.mkdir
        for spelling in ("native", "json", "opposite-case", "unicode-json"):
            with self.subTest(spelling=spelling):
                out = self.root / ("path-" + spelling)
                public_mkdirs = []
                observed = []

                def contaminate(child, *args):
                    result = real_run(child, *args)
                    if child.name == "build_blueprint.py" and "--out" in args:
                        seed = Path(args[args.index("--data") + 1])
                        self.assertEqual(seed.name, "identity-seed.json")
                        self.assertTrue(seed.is_file())
                        observed.append(seed)
                        text = str(seed)
                        if spelling == "json":
                            text = json.dumps(text)
                        elif spelling == "opposite-case":
                            text = text.replace("\\", "/").swapcase()
                        elif spelling == "unicode-json":
                            text = '"' + "".join(f"\\u{ord(char):04x}" for char in text) + '"'
                        html = Path(args[args.index("--out") + 1])
                        with html.open("a", encoding="utf-8", newline="\n") as stream:
                            stream.write("\n<!-- diagnostic " + text + " -->\n")
                    return result

                def mkdir(path, *args, **kwargs):
                    if path == out:
                        public_mkdirs.append(path)
                    return real_mkdir(path, *args, **kwargs)

                with mock.patch.object(self.wrapper, "run", side_effect=contaminate), \
                        mock.patch.object(Path, "mkdir", mkdir), \
                        mock.patch.object(self.wrapper.CustomerPosixPublication, "prepare",
                                          side_effect=AssertionError("uncertified publication")):
                    result = call(self.wrapper, self.args(out, "--no-identity"))
                self.assertTrue(observed, "the real builder must produce the contaminated candidate")
                self.assertEqual(public_mkdirs, [], "private paths must fail before destination creation")
                self.assert_refused(out, result)

    def test_private_staging_paths_in_real_zip_and_receipt_refuse(self):
        real_identity, real_mkdir = self.wrapper.build_identity, Path.mkdir
        for location in ("zip", "receipt"):
            with self.subTest(location=location):
                out = self.root / ("private-path-" + location)
                public_mkdirs = []

                def contaminate(*args, **kwargs):
                    result = real_identity(*args, **kwargs)
                    seed = kwargs["seed_data"]
                    self.assertTrue(seed.is_file())
                    identity = args[4]["identity"]
                    if location == "receipt":
                        identity["tests"] = json.dumps(str(seed).replace("\\", "/").swapcase())
                    else:
                        readme = Path(identity["kit"]) / "README.md"
                        with readme.open("a", encoding="utf-8", newline="\n") as stream:
                            stream.write("\nDiagnostic " + json.dumps(str(seed)) + "\n")
                        content = readme.read_bytes()
                        with zipfile.ZipFile(identity["zip"]) as archive:
                            members = [(info, archive.read(info)) for info in archive.infolist()]
                        with zipfile.ZipFile(identity["zip"], "w") as archive:
                            for info, data in members:
                                archive.writestr(info, content if info.filename == (
                                    Path(identity["kit"]).name + "/README.md") else data)
                    return result

                def mkdir(path, *args, **kwargs):
                    if path == out:
                        public_mkdirs.append(path)
                    return real_mkdir(path, *args, **kwargs)

                with mock.patch.object(self.wrapper, "build_identity", side_effect=contaminate), \
                        mock.patch.object(Path, "mkdir", mkdir), \
                        mock.patch.object(self.wrapper.CustomerPosixPublication, "prepare",
                                          side_effect=AssertionError("uncertified publication")):
                    result = call(self.wrapper, self.args(out))
                self.assertEqual(public_mkdirs, [], "ZIP/receipt path leaks must fail before publishing")
                self.assert_refused(out, result)

    def directory_link(self, link, target):
        import os
        import subprocess

        if sys.platform == "win32":
            def quote(path):
                return "'" + str(path).replace("'", "''") + "'"

            result = subprocess.run(
                ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                 "New-Item -ItemType Junction -Path " + quote(link) + " -Target " + quote(target)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(link.lstat().st_file_attributes & 0x400)
            self.addCleanup(lambda: os.rmdir(link) if os.path.lexists(link) else None)
        else:
            os.symlink(target, link, target_is_directory=True)
            self.addCleanup(lambda: link.unlink() if link.is_symlink() else None)

    def external_state(self, root):
        return {path.relative_to(root).as_posix(): path.read_bytes() if path.is_file() else None
                for path in root.rglob("*")}

    def test_linked_destination_ancestors_refuse_before_generation(self):
        for location in ("out", "normalized"):
            with self.subTest(location=location):
                external = self.root / ("external-initial-" + location)
                external.mkdir()
                (external / "foreign.txt").write_bytes(b"unrelated external bytes")
                before = self.external_state(external)
                link = self.root / ("initial-link-" + location)
                self.directory_link(link, external)
                out = link / "published" if location == "out" else self.root / "linked-normalized-out"
                args = self.args(out, "--no-identity")
                if location == "normalized":
                    args[args.index("--save-normalized") + 1] = link / "normalized.json"
                result = call(self.wrapper, args)
                self.assertEqual(self.external_state(external), before, "no writes through a link ancestor")
                self.assert_refused(out, result)

    def test_substituted_destination_ancestors_refuse_at_publication_boundaries(self):
        if sys.platform == "linux":
            self._posix_fault_matrix(("ancestor-before", "ancestor-after"))
            return
        real_publish, real_mkdir = self.wrapper.publish_customer, Path.mkdir
        for boundary in ("before-mkdir", "before-open"):
            with self.subTest(boundary=boundary):
                external = self.root / ("external-swap-" + boundary)
                external.mkdir()
                (external / "foreign.txt").write_bytes(b"unrelated replacement target")
                before = self.external_state(external)
                parent = self.root / ("public-parent-" + boundary)
                parent.mkdir()
                backup = self.root / ("owned-parent-" + boundary)
                out = parent / ("published-" + boundary)
                replaced = []

                def replace():
                    if not replaced:
                        try:
                            parent.rename(backup)  # Other writer, never publisher cleanup.
                        except PermissionError:
                            replaced.append("denied")
                            return
                        self.directory_link(parent, external)
                        replaced.append("replaced")

                def publish(*args, **kwargs):
                    lib = args[1]
                    real_paths = lib.agent_finops_output_paths

                    def paths(*path_args, **path_kwargs):
                        result = real_paths(*path_args, **path_kwargs)
                        if boundary == "before-mkdir":
                            replace()
                        return result

                    with mock.patch.object(lib, "agent_finops_output_paths", side_effect=paths):
                        return real_publish(*args, **kwargs)

                def mkdir(path, *args, **kwargs):
                    result = real_mkdir(path, *args, **kwargs)
                    if path == out and boundary == "before-open":
                        replace()
                    return result

                with mock.patch.object(self.wrapper, "publish_customer", side_effect=publish), \
                        mock.patch.object(Path, "mkdir", mkdir):
                    code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
                self.assertTrue(replaced, "inject the actual publication-boundary substitution")
                self.assertEqual(self.external_state(external), before, "no external side effects")
                self.assert_no_tokens(stderr)
                if replaced == ["denied"]:
                    self.assertEqual(code, 0, (stdout, stderr))
                    self.assertEqual(json.loads(stdout)["audience"], "customer")
                    self.assertTrue(list(out.glob("*.html")))
                else:
                    self.assertEqual(code, 2, (stdout, stderr))
                    self.assertEqual(stdout, "")
                if boundary == "before-open" and replaced != ["denied"]:
                    self.assertTrue((backup / out.name).is_dir())
                    self.assertIn("publication incomplete; cleanup incomplete", stderr.lower())
                self.assertEqual(self.source.read_bytes(), self.before)

    def test_malformed_customer_blueprint_metadata_is_a_safe_cli_refusal(self):
        bad = copy.deepcopy(self.bp)
        bad["meta"] = ["VCP_PRIVATE_SENTINEL"]
        write(self.source, bad)
        self.before = self.source.read_bytes()
        out = self.root / "malformed-bp-meta"
        try:
            result = call(self.wrapper, self.args(out, "--no-identity"))
        except Exception as error:
            self.fail("Malformed customer blueprint metadata must refuse, not " + type(error).__name__)
        self.assert_refused(out, result)

    def test_last_check_to_file_open_swap_cannot_publish_into_foreign_directory(self):
        if sys.platform == "linux":
            self._posix_fault_matrix(("ancestor-before", "normalized", "report"))
            return
        import os

        real_open, real_os_open = Path.open, os.open
        for location in ("html", "normalized", "report"):
            with self.subTest(location=location):
                external = self.root / ("foreign-late-" + location)
                external.mkdir()
                (external / "foreign.txt").write_bytes(b"preserve foreign existing file")
                before = self.external_state(external)
                parent = self.root / ("late-parent-" + location)
                parent.mkdir()
                out = parent / ("published-" + location)
                args = self.args(out, "--no-identity")
                leaf = out / "Caldova - Frontier Company Blueprint.html"
                attack_target = out
                if location != "html":
                    leaf = parent / (location + ".json")
                    args[args.index("--save-normalized" if location == "normalized" else "--report") + 1] = leaf
                    attack_target = parent
                backup = self.root / ("late-owned-" + location)
                attack = []

                def replace():
                    try:
                        attack_target.rename(backup)
                    except PermissionError:
                        attack.append("denied")
                        return
                    self.directory_link(attack_target, external)
                    attack.append("replaced")

                def opened(path, mode="r", *a, **kw):
                    if path == leaf and mode == "xb" and not attack:
                        replace()  # EXACTLY after the final check, before the unchanged open.
                    return real_open(path, mode, *a, **kw)

                def fd_open(path, flags, *a, **kw):
                    if (sys.platform != "win32" and path == leaf.name and flags & os.O_CREAT
                            and kw.get("dir_fd") is not None and not attack):
                        replace()
                    return real_os_open(path, flags, *a, **kw)

                supported = set(os.supports_dir_fd) | {fd_open}
                with mock.patch.object(Path, "open", opened), mock.patch.object(os, "open", fd_open), \
                        mock.patch.object(os, "supports_dir_fd", supported):
                    code, stdout, stderr = call(self.wrapper, args)
                self.assertTrue(attack, "exercise the real final-check-to-open boundary")
                self.assertEqual(self.external_state(external), before, "never write into foreign directory")
                self.assertEqual(self.source.read_bytes(), self.before)
                if attack == ["denied"]:
                    self.assertEqual(code, 0, (stdout, stderr))
                    self.assertEqual(json.loads(stdout)["audience"], "customer")
                    self.assertTrue(leaf.is_file())
                else:
                    self.assertEqual(code, 2, (stdout, stderr))
                    self.assertEqual(stdout, "", "changed namespace must issue no success receipt")
                # Every directory pin must be released when the call returns.
                if attack_target.exists() and not attack_target.is_symlink() and attack == ["denied"]:
                    released = self.root / ("released-" + location)
                    attack_target.rename(released)
                    released.rename(attack_target)

    def test_native_pin_and_cleanup_failures_never_issue_a_success_receipt(self):
        import ctypes
        import os
        from types import SimpleNamespace

        for failure in ("pin", "information", "close"):
            with self.subTest(failure=failure):
                out = self.root / ("native-failure-" + failure)
                if sys.platform == "win32":
                    from ctypes import wintypes

                    dll = ctypes.WinDLL("kernel32", use_last_error=True)
                    create = dll.CreateFileW
                    create.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                                       wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
                    create.restype = wintypes.HANDLE
                    information = dll.GetFileInformationByHandleEx
                    information.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD]
                    information.restype = wintypes.BOOL
                    close = dll.CloseHandle
                    close.argtypes = [wintypes.HANDLE]
                    close.restype = wintypes.BOOL
                    handles, closed, attempted = [], [], []

                    def create_pin(*args):
                        attempted.append(args[0])
                        if failure == "pin":
                            ctypes.set_last_error(5)
                            return ctypes.c_void_p(-1).value
                        handle = create(*args)
                        if handle != ctypes.c_void_p(-1).value:
                            handles.append(handle)
                        return handle

                    def info(*args):
                        if failure == "information":
                            ctypes.set_last_error(50)
                            return 0
                        return information(*args)

                    def close_pin(handle):
                        result = close(handle)
                        if result:
                            closed.append(handle)
                        if failure == "close" and result:
                            ctypes.set_last_error(5)
                            return 0  # Actual handle closed, but cleanup reported failure.
                        return result

                    proxy = SimpleNamespace(CreateFileW=create_pin, GetFileInformationByHandleEx=info,
                                            CloseHandle=close_pin)
                    with mock.patch.object(ctypes, "WinDLL", return_value=proxy):
                        code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
                    self.assertTrue(attempted, "the native directory protection must actually run")
                    self.assertEqual(set(handles), set(closed), "close every real native handle on failure")
                else:
                    real_open, real_fstat, real_close = os.open, os.fstat, os.close
                    handles, closed = [], []

                    def open_pin(path, flags, *args, **kwargs):
                        if flags & os.O_DIRECTORY and failure == "pin":
                            raise OSError("directory pin refused")
                        fd = real_open(path, flags, *args, **kwargs)
                        if flags & os.O_DIRECTORY:
                            handles.append(fd)
                        return fd

                    def info(fd):
                        if failure == "information" and fd in handles:
                            raise OSError("directory information refused")
                        return real_fstat(fd)

                    def close_pin(fd):
                        result = real_close(fd)
                        if fd in handles:
                            closed.append(fd)
                            if failure == "close":
                                raise OSError("directory cleanup reported failure")
                        return result

                    supported = set(os.supports_dir_fd) | {open_pin}
                    with mock.patch.object(os, "open", open_pin), mock.patch.object(os, "fstat", info), \
                            mock.patch.object(os, "close", close_pin), \
                            mock.patch.object(os, "supports_dir_fd", supported):
                        code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
                    self.assertEqual(set(handles), set(closed))
                self.assertEqual(code, 2, (stdout, stderr))
                self.assertEqual(stdout, "", "pin/cleanup failure must issue no success receipt")
                self.assert_no_tokens(stderr)
                self.assertEqual(self.source.read_bytes(), self.before)
                # A leaked pin on any ancestor would prevent this Windows rename.
                renamed = self.root.with_name(self.root.name + "-pin-release")
                self.root.rename(renamed)
                renamed.rename(self.root)

    def test_directory_creation_boundary_reparse_is_refused_without_foreign_writes(self):
        if sys.platform == "linux":
            self._posix_fault_matrix(("ancestor-after",))
            return
        real_mkdir = Path.mkdir
        external = self.root / "foreign-during-directory-create"
        external.mkdir()
        (external / "foreign.txt").write_bytes(b"unchanged foreign directory")
        before = self.external_state(external)
        out = self.root / "new-root-during-create"
        backup = self.root / "owned-root-during-create"
        attack = []

        def create(path, *args, **kwargs):
            result = real_mkdir(path, *args, **kwargs)
            if path == out and not attack:
                try:
                    out.rename(backup)
                except PermissionError:
                    attack.append("denied")
                else:
                    self.directory_link(out, external)
                    attack.append("replaced")
            return result

        with mock.patch.object(Path, "mkdir", create):
            code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
        self.assertTrue(attack)
        self.assertEqual(self.external_state(external), before)
        self.assertEqual(self.source.read_bytes(), self.before)
        if attack == ["denied"]:
            self.assertEqual(code, 0, (stdout, stderr))
            self.assertTrue(list(out.glob("*.html")))
        else:
            self.assertEqual(code, 2, (stdout, stderr))
            self.assertEqual(stdout, "")
            self.assertTrue(backup.is_dir())

    @unittest.skipUnless(sys.platform == "win32", "Windows directory sharing contract")
    def test_live_windows_directory_pin_denies_write_and_delete_access(self):
        import ctypes
        from ctypes import wintypes

        dll = ctypes.WinDLL("kernel32", use_last_error=True)
        create = dll.CreateFileW
        create.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                           wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
        create.restype = wintypes.HANDLE
        close = dll.CloseHandle
        close.argtypes = [wintypes.HANDLE]
        close.restype = wintypes.BOOL
        real_open = Path.open
        out = self.root / "native-sharing"
        html = out / "Caldova - Frontier Company Blueprint.html"
        results = []

        def opened(path, mode="r", *args, **kwargs):
            if path == html and mode == "xb":
                for access in (0x00010000, 0x40000000):  # DELETE, GENERIC_WRITE
                    handle = create(str(out), access, 7, None, 3, 0x02000000 | 0x00200000, None)
                    denied = handle == ctypes.c_void_p(-1).value
                    results.append(denied)
                    if not denied:
                        self.assertTrue(close(handle))
            return real_open(path, mode, *args, **kwargs)

        with mock.patch.object(Path, "open", opened):
            code, stdout, stderr = call(self.wrapper, self.args(out, "--no-identity"))
        self.assertEqual(code, 0, (stdout, stderr))
        self.assertEqual(results, [True, True], "live directory pin must block both delete and write handles")
        self.assert_safe(out, identity=False)

    def test_posix_creation_adoption_model_never_writes_foreign_directory(self):
        import os
        import stat
        from types import SimpleNamespace

        out = (self.root / "model-export").absolute()
        p = self.wrapper.CustomerDirectoryProtection.__new__(self.wrapper.CustomerDirectoryProtection)
        p.windows, p.files = False, {}
        p.directories = {path: (i, (1, i)) for i, path in enumerate(reversed(out.parents), 100)}

        def info(ino, directory=True):
            return SimpleNamespace(st_dev=1, st_ino=ino,
                                   st_mode=stat.S_IFDIR if directory else stat.S_IFREG)

        infos = {fd: info(fd) for fd, _ in p.directories.values()}
        entries = {}
        for path, (fd, _) in p.directories.items():
            parent = None if path.parent == path else p.directories[path.parent][0]
            entries[parent, str(path) if parent is None else path.name] = infos[fd]
        foreign_writes = []
        directory_flag = getattr(os, "O_DIRECTORY", 1 << 24)

        def opened(name, flags, *args, dir_fd=None, **kwargs):
            if flags & directory_flag:
                if (dir_fd, name) not in entries:
                    raise FileNotFoundError()
                infos[50] = entries[dir_fd, name]
                return 50
            foreign_writes.append(name)
            infos[51] = entries[dir_fd, name] = info(4, False)
            return 51

        def made(name, *args, dir_fd=None, **kwargs):
            entries[dir_fd, name] = info(13)
            entries[dir_fd, name] = info(3)

        class Stream(io.BytesIO):
            def fileno(self):
                return 51

        with mock.patch.multiple(os, O_DIRECTORY=directory_flag,
                                 O_NOFOLLOW=getattr(os, "O_NOFOLLOW", 1 << 25), create=True), \
                mock.patch.object(os, "open", opened), mock.patch.object(os, "mkdir", made), \
                mock.patch.object(os, "fstat", side_effect=lambda fd: infos[fd]), \
                mock.patch.object(os, "stat",
                                  side_effect=lambda name, dir_fd=None, **kw: entries[dir_fd, name]), \
                mock.patch.object(os, "fdopen", return_value=Stream()), mock.patch.object(os, "close"):
            try:
                p.directory(out, create=True, new=True)
                p.write(out / "Caldova.html", b"certified Caldova")
                p.verify()
            except OSError as error:
                self.assertEqual(str(error), "POSIX public directories require prepared atomic publication")
                self.assertNotIn(out, p.directories)
                self.assertEqual(p.files, {})
        self.assertEqual(foreign_writes, [], "MODEL: never adopt inode 3 as owned")

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_public_mkdir_substitution_native(self):
        import os

        out, foreign = self.root / "native-old-root", self.root / "native-foreign"
        foreign.mkdir()
        (foreign / "foreign.txt").write_bytes(b"preserve Caldova foreign bytes")
        before, swapped = self.external_state(foreign), []
        real_mkdir = os.mkdir

        def made(name, *args, **kwargs):
            result = real_mkdir(name, *args, **kwargs)
            if name == out.name and kwargs.get("dir_fd") is not None:
                out.rename(self.root / "native-old-owned")
                foreign.rename(out)
                swapped.append(True)
            return result

        supported = set(os.supports_dir_fd) | {made}
        with self.wrapper.CustomerDirectoryProtection() as p, \
                mock.patch.object(os, "mkdir", made), \
                mock.patch.object(os, "supports_dir_fd", supported):
            try:
                p.directory(out, create=True, new=True)
                p.write(out / "Caldova.html", b"certified Caldova")
                p.verify()
            except OSError as error:
                self.assertEqual(str(error), "POSIX public directories require prepared atomic publication")
                self.assertFalse(swapped)
                self.assertFalse(out.exists())
            else:
                self.assertEqual(swapped, [True], "current native helper must reach substitution")
        self.assertEqual(self.external_state(out if swapped else foreign), before)

    def _posix_job(self, protection, out, plan):
        private = self.root / (out.name + "-trusted-private")
        private.mkdir(mode=0o700)
        return self.wrapper.CustomerPosixPublication(protection, private, plan, out, lambda: None)

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_atomic_conflict_and_held_identity_substitution(self):
        import errno

        for point in ("before", "after"):
            with self.subTest(point=point):
                out = (self.root / ("atomic-" + point)).absolute()
                owned = self.root / ("owned-after-" + point)
                fired = []
                with self.wrapper.CustomerDirectoryProtection() as protection:
                    job = self._posix_job(protection, out, [(out / "Caldova.html", b"certified Caldova")])
                    job.prepare()
                    held = protection.directories[job.branches[out]][1]
                    real_move = job._move

                    def move(source_fd, source, target_fd, target):
                        if target == out.name and point == "before":
                            out.mkdir()
                            (out / "foreign.txt").write_bytes(b"preserve Caldova foreign bytes")
                            fired.append(point)
                        result = real_move(source_fd, source, target_fd, target)
                        if target == out.name and point == "after":
                            out.rename(owned)
                            out.mkdir()
                            (out / "foreign.txt").write_bytes(b"preserve Caldova foreign bytes")
                            fired.append(point)
                        return result

                    with mock.patch.object(job, "_move", side_effect=move), self.assertRaises(OSError) as error:
                        job.publish()
                    self.assertEqual(fired, [point])
                    if point == "before":
                        self.assertEqual(error.exception.errno, errno.EEXIST)
                    else:
                        info = owned.stat()
                        self.assertEqual((info.st_dev, info.st_ino), held)
                        self.assertEqual(protection.directories[out][1], held,
                                         "retain original private identity, never an adopted snapshot")
                self.assertEqual(self.external_state(out),
                                 {"foreign.txt": b"preserve Caldova foreign bytes"})

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_missing_ancestors_group_and_standalone_bytes(self):
        missing = (self.root / "missing").absolute()
        out = missing / "deep/out"
        normalized, report = missing / "normalized.json", self.root / "report.json"
        plan = [(out / "Caldova.html", b"certified Caldova HTML"),
                (normalized, b'{"audience":"customer"}\n'), (report, b'{"status":"ok"}\n')]
        with self.wrapper.CustomerDirectoryProtection() as protection:
            job = self._posix_job(protection, out, plan)
            job.prepare()
            self.assertEqual(set(job.branches), {missing})
            held = protection.directories[job.branches[missing]][1]
            real_write = protection.write

            def write(path, content):
                self.assertFalse(Path(path).is_relative_to(missing),
                                 "never write into an already-published branch")
                return real_write(path, content)

            with mock.patch.object(protection, "write", side_effect=write):
                job.publish()
                protection.verify()
            self.assertEqual(protection.directories[missing][1], held)
        for path, content in plan:
            self.assertEqual(path.read_bytes(), content)

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_cross_filesystem_native_refuses_before_publication(self):
        import os

        configured = os.environ.get("FRONTIER_TEST_CROSSFS_ROOT")
        fixture = Path(configured) if configured else Path("/dev/shm")
        if (not fixture.is_dir()
                or fixture.stat().st_dev == Path(tempfile.gettempdir()).stat().st_dev):
            self.skipTest("NOT RUN: no distinct native cross-filesystem fixture; gate pending")
        with tempfile.TemporaryDirectory(dir=fixture) as directory:
            out = Path(directory) / "Caldova-cross-filesystem"
            self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_missing_symbol_and_native_probe_errors_refuse(self):
        import ctypes
        import errno
        from types import SimpleNamespace

        out = self.root / "no-native-symbol"
        with mock.patch.object(ctypes, "CDLL", return_value=SimpleNamespace()):
            self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))
        for number in (errno.ENOSYS, errno.EOPNOTSUPP, errno.EINVAL, errno.EACCES):
            with self.subTest(number=number):
                out = self.root / ("native-probe-" + str(number))
                with mock.patch.object(self.wrapper.CustomerPosixPublication, "_probe",
                                       side_effect=OSError(number, "VCP_PRIVATE_SENTINEL")):
                    self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_mount_identity_and_untrusted_private_mode_refuse(self):
        for kind in ("mount", "private-mode"):
            with self.subTest(kind=kind):
                out = self.root / ("native-" + kind)
                with self.wrapper.CustomerDirectoryProtection() as protection:
                    if kind == "private-mode":
                        private = self.root / "untrusted-private"
                        private.mkdir()
                        private.chmod(0o777)
                        with self.assertRaises(OSError):
                            self.wrapper.CustomerPosixPublication(
                                protection, private, [(out / "Caldova.html", b"safe Caldova")],
                                out, lambda: None,
                            )
                    else:
                        job = self._posix_job(
                            protection, out, [(out / "Caldova.html", b"certified Caldova")],
                        )
                        with mock.patch.object(job, "_filesystem", side_effect=[(1, 1), (1, 2)]), \
                                self.assertRaises(OSError):
                            job.prepare()
                    self.assertFalse(out.exists())

    def _posix_fault_matrix(self, kinds):
        import os

        for kind in kinds:
            with self.subTest(posix_fault=kind):
                parent = self.root / ("fault-parent-" + kind)
                parent.mkdir()
                out, foreign = parent / "Caldova-export", self.root / ("foreign-" + kind)
                foreign.mkdir()
                (foreign / "foreign.txt").write_bytes(b"preserve foreign bytes")
                before = self.external_state(foreign)
                args = self.args(out, "--no-identity")
                for flag, name in (("--save-normalized", "normalized.json"), ("--report", "report.json")):
                    args[args.index(flag) + 1] = parent / name
                real_move = self.wrapper.CustomerPosixPublication._move
                real_write = self.wrapper.CustomerDirectoryProtection.write
                real_close = self.wrapper.CustomerDirectoryProtection._close
                real_unlink, real_open = Path.unlink, os.open
                fired, writing = [], []

                def swap():
                    parent.rename(self.root / ("owned-parent-" + kind))
                    self.directory_link(parent, foreign)
                    fired.append(kind)

                def move(job, source_fd, source, target_fd, target):
                    if target == out.name and kind == "ancestor-before":
                        swap()
                    result = real_move(job, source_fd, source, target_fd, target)
                    if target == out.name and kind == "ancestor-after":
                        swap()
                    return result

                def write(protection, path, content):
                    writing[:] = [Path(path)]
                    try:
                        return real_write(protection, path, content)
                    finally:
                        writing.clear()

                def opened(name, flags, *open_args, **kwargs):
                    if not (writing and flags & os.O_CREAT and kwargs.get("dir_fd") is not None):
                        return real_open(name, flags, *open_args, **kwargs)
                    path = writing[0]
                    if kind == "first-write" and path.name.endswith(".html") and not fired:
                        fired.append(kind)
                        raise OSError("VCP_PRIVATE_SENTINEL")
                    if kind in ("normalized", "report") and path == parent / (kind + ".json") and not fired:
                        swap()
                    if kind == "other-writer" and path == parent / "normalized.json":
                        html = out / "Caldova - Frontier Company Blueprint.html"
                        real_unlink(html)
                        html.write_bytes(b"unrelated replacement bytes")
                        fired.append(kind)
                        raise OSError("VCP_PRIVATE_SENTINEL")
                    return real_open(name, flags, *open_args, **kwargs)

                def close(protection, fd):
                    result = real_close(protection, fd)
                    if kind == "close" and not fired:
                        fired.append(kind)
                        raise OSError("VCP_PRIVATE_SENTINEL")
                    return result

                supported = set(os.supports_dir_fd) | {opened}
                with mock.patch.object(os, "open", opened), \
                        mock.patch.object(os, "supports_dir_fd", supported), \
                        mock.patch.object(self.wrapper.CustomerPosixPublication, "_move", move), \
                        mock.patch.object(self.wrapper.CustomerDirectoryProtection, "write", write), \
                        mock.patch.object(self.wrapper.CustomerDirectoryProtection, "_close", close), \
                        mock.patch.object(Path, "unlink", side_effect=AssertionError("public cleanup")) as unlink, \
                        mock.patch.object(Path, "rmdir", side_effect=AssertionError("public cleanup")) as rmdir:
                    code, stdout, stderr = call(self.wrapper, args)
                self.assertTrue(fired, "the real POSIX publication boundary must run")
                self.assertEqual(code, 2, (stdout, stderr))
                self.assertEqual(stdout, "")
                self.assert_no_tokens(stderr)
                self.assertEqual(self.source.read_bytes(), self.before)
                self.assertEqual(self.external_state(foreign), before)
                unlink.assert_not_called()
                rmdir.assert_not_called()
                if kind == "first-write":
                    self.assertFalse(out.exists())
                    self.assertFalse((parent / "normalized.json").exists())
                    self.assertFalse((parent / "report.json").exists())
                elif kind == "other-writer":
                    self.assertEqual((out / "Caldova - Frontier Company Blueprint.html").read_bytes(),
                                     b"unrelated replacement bytes")
                    self.assertFalse((parent / "normalized.json").exists())
                elif kind.startswith("ancestor") or kind in ("normalized", "report"):
                    safe = self.root / ("owned-parent-" + kind) / out.name
                    self.assertTrue(list(safe.glob("*.html")))
                else:
                    self.assertTrue(list(out.glob("*.html")))

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_safe_partial_publication_and_cleanup_failure(self):
        self._posix_fault_matrix(("other-writer", "close"))
