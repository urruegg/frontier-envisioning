# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Real UX model CLIs, reserved outputs and installed sibling privacy projection."""
import contextlib
import copy
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from tests.unit._util import ROOT, load
from tests.unit.test_user_experience import SURFACES, UX_SCRIPTS, customer_fixtures


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


class _UserExperienceCLITests:
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.bp, self.model = customer_fixtures()
        self.blueprint = self.root / "source.json"
        self.authored = self.root / "authored.json"
        save(self.blueprint, self.bp)
        save(self.authored, self.model)

    def cli(self, name):
        path = ROOT / UX_SCRIPTS / (name + "_user_experience.py")
        self.assertTrue(path.is_file(), f"Task 2 {name} CLI is not implemented")
        with mock.patch.object(sys, "path", [str(path.parent), *sys.path]):
            return load(str(path))

    def call(self, cli, args, *, ok):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = cli.main(list(map(str, args)))
        self.assertEqual(code == 0, ok, stdout.getvalue() + stderr.getvalue())
        summary = json.loads(stdout.getvalue())
        self.assertEqual(summary["status"] != "error", ok)
        if not ok:
            self.assertTrue(stderr.getvalue())
        return summary, stdout.getvalue() + stderr.getvalue()

    def apply_args(self, out, audience="customer"):
        return ["--blueprint", self.blueprint, "--model", self.authored,
                "--out-dir", out, "--audience", audience]

    def inventory(self, directory):
        return {p.name: p.read_bytes() for p in directory.iterdir()}

    def test_seed_draft_is_deterministic_new_and_refuses_overwrites_and_aliases(self):
        cli = self.cli("seed")
        outputs = []
        for index in range(2):
            out = self.root / f"draft-{index}.json"
            summary, _ = self.call(cli, ["--blueprint", self.blueprint, "--out", out], ok=True)
            self.assertEqual(summary["status"], "draft")
            self.assertEqual(set(summary["missing"]), {"scope", "actions", "permissions"})
            self.assertEqual(summary["scope"], "draft")
            self.assertEqual(summary["counts"]["roles"], 2)
            self.assertEqual(summary["counts"]["scenarios"], 2)
            self.assertEqual(summary["counts"]["actions"], 0)
            self.assertGreater(summary["counts"]["gaps"], 0)
            self.assertEqual(summary["counts"]["gaps"], len(summary["gaps"]))
            self.assertEqual(summary["selected_surfaces"], [])
            self.assertTrue(summary["warnings"])
            raw = out.read_bytes()
            self.assertTrue(raw.endswith(b"\n"))
            self.assertNotIn(b"\r", raw)
            draft = json.loads(raw)
            self.assertFalse(any(r["decision"] == "selected" for r in draft["surface_recommendations"]))
            outputs.append(raw)
            self.call(cli, ["--blueprint", self.blueprint, "--out", out], ok=False)
            self.assertEqual(out.read_bytes(), raw)
        self.assertEqual(*outputs)
        original = self.blueprint.read_bytes()
        for out in (self.blueprint, self.root, self.root / "SOURCE.JSON"):
            with self.subTest(out=out):
                self.call(cli, ["--blueprint", self.blueprint, "--out", out], ok=False)
        alias = self.root / "hardlink.json"
        os.link(self.blueprint, alias)
        self.call(cli, ["--blueprint", self.blueprint, "--out", alias], ok=False)
        self.assertEqual(alias.read_bytes(), original)
        self.assertEqual(self.blueprint.read_bytes(), original)

    def test_errors_are_json_private_and_leave_inputs_and_existing_output_untouched(self):
        cli = self.cli("apply")
        out = self.root / "good"
        out.mkdir()
        sentinel = out / "sentinel.txt"
        sentinel.write_bytes(b"previous-good")
        for args in (self.apply_args(out), self.apply_args(self.root),
                     self.apply_args(self.blueprint), self.apply_args(self.root / "SOURCE.JSON")):
            with self.subTest(args=args):
                self.call(cli, args, ok=False)
                self.assertEqual(sentinel.read_bytes(), b"previous-good")
        for raw in ('{bad PRIVATE-JSON-SENTINEL', '[]', '{"a":1,"a":2}', '{"a":NaN}'):
            self.authored.write_text(raw, encoding="utf-8")
            summary, text = self.call(cli, self.apply_args(self.root / "absent"), ok=False)
            self.assertEqual(summary["status"], "error")
            self.assertNotIn("PRIVATE-", text)
            self.assertNotIn(str(self.root), text)
            self.assertFalse((self.root / "absent").exists())
        self.authored.unlink()
        self.call(cli, self.apply_args(self.root / "absent"), ok=False)
        save(self.authored, self.model)
        for flag in ("--force", "--execute", "--live", "--codegen", "--consent"):
            self.call(cli, [*self.apply_args(self.root / "absent"), flag], ok=False)
        shared = sys.modules["seed_user_experience"]
        for invalid in ("\x00", "stream:alias", "trailing."):
            with self.subTest(invalid_path=repr(invalid)), self.assertRaises(cli.UXError):
                shared.plain_path(invalid, missing=True)
        with mock.patch.object(cli, "blueprint_library", side_effect=cli.DependencyError("dependency unavailable")):
            _, text = self.call(cli, self.apply_args(self.root / "absent"), ok=False)
        self.assertIn("dependency", text)
        self.assertFalse((self.root / "absent").exists())

    def test_internal_apply_is_detached_deterministic_and_checks_original_before_projection(self):
        cli = self.cli("apply")
        originals = (self.blueprint.read_bytes(), self.authored.read_bytes())
        inventories = []
        for index in range(2):
            out = self.root / f"internal-{index}"
            summary, _ = self.call(cli, self.apply_args(out, "internal"), ok=True)
            self.assertEqual(summary["ux_status"], "retained")
            inventory = self.inventory(out)
            self.assertEqual(set(inventory), {
                "blueprint.json", "user-experience.normalized.json", "report.json"})
            self.assertTrue(all(b"\r" not in raw and raw.endswith(b"\n") for raw in inventory.values()))
            result = json.loads(inventory["blueprint.json"])
            self.assertEqual(result["user_experience"], self.model)
            self.assertEqual(json.loads(inventory["user-experience.normalized.json"]), self.model)
            inventories.append(inventory)
        self.assertEqual(*inventories)
        self.assertEqual((self.blueprint.read_bytes(), self.authored.read_bytes()), originals)
        self.model["meta"]["audience"] = "customer"
        save(self.authored, self.model)
        self.call(cli, self.apply_args(self.root / "bad-audience"), ok=False)
        self.model["meta"]["audience"] = "internal"
        self.model["scenarios"][0]["agent_ids"] = ["not-canonical"]
        save(self.authored, self.model)
        self.call(cli, self.apply_args(self.root / "bad-reference"), ok=False)
        self.assertFalse((self.root / "bad-reference").exists())
        # Existing financial and process source refusals are not bypassed.
        _, self.model = customer_fixtures()
        save(self.authored, self.model)
        for block in ("agent_finops", "ontology"):
            bp = copy.deepcopy(self.bp)
            bp[block] = ({"schema": "invalid"} if block == "agent_finops" else
                         {"sources": [{"route_assessment": "invalid"}]})
            save(self.blueprint, bp)
            self.call(cli, self.apply_args(self.root / ("bad-" + block)), ok=False)

    def test_validation_errors_have_safe_actionable_reason_codes(self):
        cli = self.cli("apply")
        for case, category, code, hint in (
            ("binding", "binding", "PERSONA_BINDING", "persona"),
            ("agent", "reference", "BLUEPRINT_REFERENCE", "canonical"),
            ("evidence", "reference", "BLUEPRINT_REFERENCE", "canonical"),
            ("confirmation", "action-confirmation", "ACTION_CONFIRMATION_REQUIRED", "requires_confirmation"),
        ):
            with self.subTest(case=case):
                model = copy.deepcopy(self.model)
                if case == "binding":
                    model["roles"][0]["persona_bindings"][0]["persona_role"] = (
                        "PRIVATE-STALE-PERSONA-SENTINEL " + str(self.root))
                elif case == "agent":
                    model["scenarios"][0]["agent_ids"] = ["PRIVATE-AGENT-REFERENCE-SENTINEL"]
                elif case == "evidence":
                    model["roles"][0]["src"] = ["PRIVATE-EVIDENCE-REFERENCE-SENTINEL"]
                else:
                    model["scenarios"][0]["actions"][0].update(
                        id="PRIVATE-ACTION-SENTINEL", kind="propose-change", requires_confirmation=False)
                save(self.authored, model)
                out = self.root / ("bad-" + case)
                summary, text = self.call(cli, self.apply_args(out), ok=False)
                self.assertEqual(summary["category"], category)
                self.assertEqual(summary["code"], code)
                self.assertIn(hint, summary["guidance"])
                self.assertNotIn("PRIVATE-", text)
                self.assertNotIn(str(self.root), text)
                self.assertNotIn("UXR-1", text)
                self.assertNotIn("UXS-1", text)
                self.assertFalse(out.exists())


class UserExperienceBuild(unittest.TestCase):
    """Run the real builders from an installed sibling tree, not helper mocks."""

    def setUp(self):
                temporary = tempfile.TemporaryDirectory()
                self.addCleanup(temporary.cleanup)
                self.root = Path(temporary.name)
                self.skills = self.root / "installed/skills"
                for skill in ("frontier-blueprint", "frontier-user-experience", "frontier-agent-identity",
                              "frontier-process", "frontier-value-case"):
                    shutil.copytree(ROOT / "plugin/skills" / skill, self.skills / skill,
                                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
                self.bp, self.model = customer_fixtures()
                self.bp["schema"] = "frontier-blueprint/1.0"
                self.bp["meta"].update(customer="Caldova Industrial AG", short="Caldova")
                for domain in self.bp["domains"]:
                    domain["name"] = "Procurement" if domain["id"] == "D1" else "Operations"
                    for case in domain["use_cases"]:
                        case["name"] = "Review requests"
                # Core creates this canonical ID. UX must never accept its raw name as ID.
                self.bp["domains"][0]["orchestrator"].pop("id")
                for scenario in self.model["scenarios"]:
                    scenario["agent_ids"] = ["D1-LEAD"]
                    scenario["actions"][0]["agent_id"] = "D1-LEAD"
                self.source = self.root / "source.json"
                self.authored = self.root / "author.json"
                save(self.source, self.bp)
                save(self.authored, self.model)

    def invoke(self, wrapper, out, *, explicit=False, audience="customer", identity=False, extra=()):
                args = ["--data", self.source, "--audience", audience, "--report", out / "build-report.json",
                        "--save-normalized", out / "blueprint.normalized.json"]
                if wrapper:
                    args += ["--out-dir", out, "--no-png"]
                    if not identity:
                        args.append("--no-identity")
                    if explicit:
                        args += ["--user-experience", self.authored]
                else:
                    args += ["--out", out / "blueprint.html", "--no-product-icons"]
                script = self.skills / "frontier-blueprint/scripts" / (
                    "build_with_identity.py" if wrapper else "build_blueprint.py")
                return subprocess.run(
                    [sys.executable, "-I", "-B", str(script), *map(str, [*args, *extra])],
                    cwd=self.root, env=dict(os.environ, PYTHONPATH="", PYTHONNOUSERSITE="1"),
                    capture_output=True, text=True, encoding="utf-8", timeout=120)

    def tree(self, out):
                return {p.relative_to(out).as_posix(): p.read_bytes() for p in out.rglob("*") if p.is_file()}

    def report(self, out):
                return json.loads((out / "build-report.json").read_bytes())

    def assert_private_free(self, files, text):
                for name, raw in files.items():
                    with self.subTest(file=name):
                        self.assertNotIn(b"PRIVATE-", raw)
                        self.assertNotIn(b"UXR-1", raw)
                        self.assertNotIn(b"UXS-1", raw)
                        self.assertNotIn(b'"E2"', raw)
                        if name.endswith(".zip"):
                            import zipfile
                            with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                                for member in archive.namelist():
                                    self.assertNotIn(b"PRIVATE-", archive.read(member))
                                    self.assertNotIn(b"UXS-1", archive.read(member))
                self.assertNotIn("PRIVATE-", text)
                self.assertNotIn("UXS-1", text)

    def test_absence_does_not_require_optional_sibling_or_change_core_bytes(self):
                # Preserve the existing no-UX wrapper's canonical-input contract.
                bp = copy.deepcopy(self.bp)
                bp["domains"][0]["orchestrator"]["id"] = "D1-LEAD"
                save(self.source, bp)
                for wrapper in (False, True):
                    with self.subTest(wrapper=wrapper):
                        first = self.root / f"old-{wrapper}"
                        result = self.invoke(wrapper, first)
                        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                        self.assertNotIn("user_experience", self.report(first))
                        sibling = self.skills / "frontier-user-experience"
                        hidden = sibling.with_name("uninstalled")
                        sibling.rename(hidden)
                        try:
                            second = self.root / f"absent-{wrapper}"
                            result = self.invoke(wrapper, second)
                            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                            self.assertEqual((first / "blueprint.normalized.json").read_bytes(),
                                             (second / "blueprint.normalized.json").read_bytes())
                            self.assertEqual(next(first.glob("*.html")).read_bytes(), next(second.glob("*.html")).read_bytes())
                        finally:
                            hidden.rename(sibling)

    def test_malformed_embedded_presence_refuses_and_preserves_every_previous_byte(self):
                for wrapper in (False, True):
                    good = self.root / f"good-{wrapper}"
                    result = self.invoke(wrapper, good, audience="internal")
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    before = self.tree(good)
                    for invalid in (None, {}, [], "", False, 0, "PRIVATE-INVALID-SENTINEL"):
                        with self.subTest(wrapper=wrapper, invalid=invalid):
                            save(self.source, dict(self.bp, user_experience=invalid))
                            source_before = self.source.read_bytes()
                            result = self.invoke(wrapper, good, audience="internal")
                            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                            self.assertNotIn("PRIVATE-", result.stdout + result.stderr)
                            self.assertEqual(self.tree(good), before)
                            self.assertEqual(self.source.read_bytes(), source_before)
                    save(self.source, self.bp)

    def test_explicit_empty_wrapper_path_is_requested_not_absent(self):
        bp = copy.deepcopy(self.bp)
        bp["domains"][0]["orchestrator"]["id"] = "D1-LEAD"
        save(self.source, bp)
        for audience in ("internal", "customer"):
                    good = self.root / ("no-ux-" + audience)
                    result = self.invoke(True, good, audience=audience)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertNotIn("user_experience", self.report(good))
                    before = self.tree(good)
                    for out in (self.root / ("empty-" + audience), good):
                        with self.subTest(audience=audience, fresh=out != good):
                            result = self.invoke(True, out, audience=audience, extra=["--user-experience", ""])
                            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                            self.assertNotIn(str(self.root), result.stdout + result.stderr)
                            self.assertEqual(self.tree(good), before)
                    self.assertFalse((self.root / ("empty-" + audience)).exists())

    def test_canonical_agent_ids_are_established_before_validation_not_rebound_from_names(self):
                for wrapper in (False, True):
                    for raw_name in (False, True):
                        with self.subTest(wrapper=wrapper, raw_name=raw_name):
                            model = copy.deepcopy(self.model)
                            if raw_name:
                                model["scenarios"][0]["agent_ids"] = ["Lead"]
                                model["scenarios"][0]["actions"][0]["agent_id"] = "Lead"
                            save(self.authored, model)
                            save(self.source, self.bp if wrapper else dict(self.bp, user_experience=model))
                            before = (self.source.read_bytes(), self.authored.read_bytes())
                            out = self.root / f"canonical-{wrapper}-{raw_name}"
                            result = self.invoke(wrapper, out, explicit=wrapper, audience="internal")
                            self.assertEqual(result.returncode == 0, not raw_name, result.stdout + result.stderr)
                            self.assertEqual((self.source.read_bytes(), self.authored.read_bytes()), before)
                            if raw_name:
                                self.assertFalse(out.exists())
                            else:
                                final = json.loads((out / "blueprint.normalized.json").read_bytes())
                                self.assertEqual(final["user_experience"], model)
                                self.assertEqual(self.report(out)["user_experience"]["ux_status"], "retained")

    def test_customer_to_internal_round_trip_is_canonical_across_actual_build_outputs(self):
        save(self.source, dict(self.bp, user_experience=self.model))
        originals = {path: path.read_bytes() for path in (self.source, self.authored)}
        customer_out = self.root / "projected-customer"
        result = self.invoke(False, customer_out)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        customer_path = customer_out / "blueprint.normalized.json"
        originals[customer_path] = customer_path.read_bytes()
        customer = json.loads(originals[customer_path])
        self.assertEqual(customer["meta"]["audience"], "customer")
        self.assertEqual(customer["user_experience"]["meta"]["audience"], "customer")
        self.assertEqual([row["id"] for row in customer["user_experience"]["scenarios"]], ["UXS-public"])
        self.assert_private_free(self.tree(customer_out), result.stdout + result.stderr)
        expected = copy.deepcopy(customer["user_experience"])
        expected["meta"]["audience"] = "internal"
        for wrapper in (False, True):
            with self.subTest(wrapper=wrapper):
                self.source = customer_path
                out = self.root / f"internal-round-trip-{wrapper}"
                result = self.invoke(wrapper, out, audience="internal")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                canonical = out / "blueprint.normalized.json"
                raw = canonical.read_bytes()
                document = json.loads(raw)
                self.assertEqual(document["meta"]["audience"], "internal")
                self.assertEqual(document["user_experience"]["meta"]["audience"], "internal")
                self.assertEqual(document["user_experience"], expected)
                html = next(out.glob("*.html")).read_text(encoding="utf-8")
                embedded = html.partition('<script type="application/json" id="bp-data">')[2].partition("</script>")[0]
                self.assertTrue(embedded)
                self.assertEqual(json.loads(embedded), document)
                report = self.report(out)
                self.assertEqual(report["audience"], "internal")
                self.assertEqual(report["user_experience"]["audience"], "internal")
                self.assertEqual(report["user_experience"]["ux_status"], "retained")
                if wrapper:
                    self.assertEqual(json.loads((out / "user-experience/user-experience.normalized.json").read_bytes()),
                                     expected)
                    self.assertEqual(json.loads((out / "user-experience/report.json").read_bytes()),
                                     report["user_experience"])
                    summary = json.loads(result.stdout)
                else:
                    summary = json.loads(result.stdout.splitlines()[-1])
                self.assertEqual(summary["user_experience"], report["user_experience"])
                self.assert_private_free(self.tree(out), result.stdout + result.stderr)
                # Re-enter original-input validation using the actual emitted
                # canonical file, not just a helper on a repaired in-memory copy.
                self.source = canonical
                next_out = self.root / f"next-canonical-{wrapper}"
                result = self.invoke(wrapper, next_out, audience="internal")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(canonical.read_bytes(), raw)
                self.assertEqual(json.loads((next_out / "blueprint.normalized.json").read_bytes())["user_experience"],
                                 expected)
        self.assertEqual({path: path.read_bytes() for path in originals}, originals)

    def test_audience_round_trip_never_repairs_an_original_audience_mismatch(self):
        save(self.source, dict(self.bp, user_experience=self.model))
        originals = {path: path.read_bytes() for path in (self.source, self.authored)}
        customer_out = self.root / "mismatch-control-customer"
        result = self.invoke(False, customer_out)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        customer_path = customer_out / "blueprint.normalized.json"
        originals[customer_path] = customer_path.read_bytes()
        customer = json.loads(originals[customer_path])
        for wrapper in (False, True):
            for source_audience, model_audience in (("customer", "internal"), ("internal", "customer")):
                for requested in ("internal", "customer"):
                    with self.subTest(wrapper=wrapper, source=source_audience, requested=requested):
                        invalid = copy.deepcopy(customer)
                        invalid["meta"]["audience"] = source_audience
                        invalid["user_experience"]["meta"]["audience"] = model_audience
                        self.source = self.root / f"mismatch-{wrapper}-{source_audience}-{requested}.json"
                        save(self.source, invalid)
                        before = self.source.read_bytes()
                        out = self.root / f"refused-{wrapper}-{source_audience}-{requested}"
                        result = self.invoke(wrapper, out, audience=requested)
                        self.assertNotEqual(result.returncode, 0)
                        self.assertFalse(out.exists())
                        self.assertEqual(self.source.read_bytes(), before)
        self.assertEqual({path: path.read_bytes() for path in originals}, originals)

    def test_requested_missing_sibling_errors_but_never_publishes_notes_as_success(self):
                shutil.rmtree(self.skills / "frontier-user-experience")
                for wrapper in (False, True):
                    save(self.source, self.bp if wrapper else dict(self.bp, user_experience=self.model))
                    out = self.root / f"missing-{wrapper}"
                    result = self.invoke(wrapper, out, explicit=wrapper, audience="internal")
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn("frontier-user-experience", result.stderr)
                    self.assertFalse(out.exists())

    def test_customer_original_ancestry_covers_html_json_reports_copies_and_withheld_extent(self):
                for wrapper, explicit in ((False, False), (True, False), (True, True)):
                    for withheld in (False, True):
                        with self.subTest(wrapper=wrapper, explicit=explicit, withheld=withheld):
                            bp = copy.deepcopy(self.bp)
                            if withheld:
                                bp["domains"][0]["personas"][1]["src"] = ["E2"]
                            if not explicit:
                                bp["user_experience"] = self.model
                            save(self.source, bp)
                            before = (self.source.read_bytes(), self.authored.read_bytes())
                            out = self.root / f"customer-{wrapper}-{explicit}-{withheld}"
                            result = self.invoke(wrapper, out, explicit=explicit)
                            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                            self.assertEqual((self.source.read_bytes(), self.authored.read_bytes()), before)
                            final = json.loads((out / "blueprint.normalized.json").read_bytes())
                            self.assertEqual("user_experience" in final, not withheld)
                            ux = self.report(out)["user_experience"]
                            self.assertEqual(ux["ux_status"], "withheld" if withheld else "retained")
                            self.assertEqual(ux["scope"], "unavailable" if withheld else "retained")
                            if withheld:
                                for key in ("counts", "gaps", "selected_surfaces"):
                                    self.assertIsNone(ux[key])
                                self.assertIn("withheld", ux["warnings"][0])
                            else:
                                self.assertEqual([s["id"] for s in final["user_experience"]["scenarios"]], ["UXS-public"])
                                self.assertEqual(ux["counts"]["scenarios"], 1)
                                self.assertEqual(ux["selected_surfaces"], sorted(SURFACES))
                            if wrapper:
                                sidecar = out / "user-experience/user-experience.normalized.json"
                                self.assertEqual(sidecar.exists(), not withheld)
                                if not withheld:
                                    self.assertEqual(json.loads(sidecar.read_bytes()), final["user_experience"])
                                self.assertEqual(json.loads((out / "user-experience/report.json").read_bytes()), ux)
                                summary = json.loads(result.stdout)
                                self.assertEqual(summary["user_experience"], ux)
                            self.assert_private_free(self.tree(out), result.stdout + result.stderr)

    def test_customer_ux_reports_and_receipts_have_no_host_local_paths(self):
        def check(value):
            if isinstance(value, dict):
                for key, child in value.items():
                            check(key)
                            check(child)
            elif isinstance(value, list):
                for child in value:
                            check(child)
            elif isinstance(value, str):
                text = value.replace("\\", "/").casefold()
                for prefix in (self.root, self.source.parent, ROOT):
                            self.assertNotIn(prefix.as_posix().casefold(), text)

        for wrapper in (False, True):
            # The no-UX interface still exposes its original operational paths.
            bp = copy.deepcopy(self.bp)
            bp["domains"][0]["orchestrator"]["id"] = "D1-LEAD"
            save(self.source, bp)
            control = self.root / f"path-control-{wrapper}"
            result = self.invoke(wrapper, control)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(Path(self.report(control)["out"]).parent, control)
            if wrapper:
                # Preserve the literal legacy no-UX report, including key order.
                legacy = self.report(control)
                expected = {
                    "status": "ok", "audience": "customer", "out": legacy["out"], "notice": legacy["notice"],
                }
                self.assertEqual((control / "build-report.json").read_bytes(),
                                 (json.dumps(expected, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
            for withheld in (False, True):
                with self.subTest(wrapper=wrapper, withheld=withheld):
                            bp = copy.deepcopy(self.bp)
                            if withheld:
                                bp["domains"][0]["personas"][1]["src"] = ["E2"]
                            if not wrapper:
                                bp["user_experience"] = self.model
                            save(self.source, bp)
                            out = self.root / f"private-report-root-{wrapper}-{withheld}"
                            result = self.invoke(wrapper, out, explicit=wrapper)
                            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                            reports = list(out.rglob("*report*.json"))
                            self.assertTrue(reports)
                            for path in reports:
                                with self.subTest(report=path.name):
                                    check(json.loads(path.read_bytes()))
                            report = self.report(out)
                            self.assertNotIn("out", report)
                            self.assertNotIn("normalized", report)
                            check(json.loads(result.stdout.splitlines()[-1]) if not wrapper else json.loads(result.stdout))

    def test_explicit_ux_composes_with_real_identity_process_and_ordinary_value(self):
                # A long sentinel avoids accidental two-byte matches in required PNG
                # payloads under the existing secondary identity ZIP byte scan.
                bp = copy.deepcopy(self.bp)
                bp["evidence"][1]["id"] = "UX-PRIVATE-SOURCE-SENTINEL"
                bp["domains"][0]["personas"][0]["src"] = ["UX-PRIVATE-SOURCE-SENTINEL"]
                save(self.source, bp)
                ontology = {
                    "schema": "frontier-ontology/1.0", "meta": {"short": "Caldova"},
                    "namespaces": [{"id": "core"}],
                    "entity_types": [{"id": "Request", "namespace": "core", "key": ["requestId"],
                                      "properties": [{"name": "requestId", "type": "string"}]}],
                    "sources": [], "relationship_types": [], "data_agents": [], "rules": [],
                }
                process, value = self.root / "process.json", self.root / "value.json"
                save(process, ontology)
                value_source = ROOT / "plugin/skills/frontier-value-case/examples/caldova-value.json"
                save(value, json.loads(value_source.read_text(encoding="utf-8")))
                before = {p: p.read_bytes() for p in (self.source, self.authored, process, value)}
                for audience in ("internal", "customer"):
                    with self.subTest(audience=audience):
                        out = self.root / f"composed-{audience}"
                        result = self.invoke(True, out, explicit=True, audience=audience, identity=True,
                                             extra=["--ontology", process, "--value", value])
                        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                        final = json.loads((out / "blueprint.normalized.json").read_bytes())
                        for block in ("identity", "ontology", "value_case", "user_experience"):
                            self.assertIn(block, final)
                        self.assertEqual(self.report(out)["user_experience"]["ux_status"], "retained")
                        self.assertTrue(list(out.rglob("*.zip")))
                        self.assertTrue((out / "ontology/ontology.normalized.json").is_file())
                        if audience == "customer":
                            self.assert_private_free(self.tree(out), result.stdout + result.stderr)
                self.assertEqual({p: p.read_bytes() for p in before}, before)

    def test_standalone_ux_refuses_any_existing_target_without_changing_no_ux_overwrites(self):
                control = self.root / "overwrite-control"
                result = self.invoke(False, control, audience="internal")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                bp = copy.deepcopy(self.bp)
                bp["meta"]["headline"] = "Updated no-UX control"
                save(self.source, bp)
                result = self.invoke(False, control, audience="internal")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(json.loads((control / "blueprint.normalized.json").read_bytes())["meta"]["headline"],
                                 "Updated no-UX control")
                save(self.source, dict(self.bp, user_experience=self.model))
                inputs = (self.source.read_bytes(), self.authored.read_bytes())
                for audience in ("internal", "customer"):
                    for name in ("blueprint.normalized.json", "blueprint.html", "build-report.json"):
                        with self.subTest(audience=audience, existing=name):
                            out = self.root / f"existing-{audience}-{name}"
                            out.mkdir()
                            (out / name).write_bytes(b"previous-good")
                            before = self.tree(out)
                            result = self.invoke(False, out, audience=audience)
                            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                            self.assertEqual(self.tree(out), before)
                            self.assertNotIn('"status": "ok"', result.stdout)
                self.assertEqual((self.source.read_bytes(), self.authored.read_bytes()), inputs)

    def test_standalone_ux_staging_late_io_and_destination_race_never_overwrite_or_certify(self):
                core = load(str(self.skills / "frontier-blueprint/scripts/build_blueprint.py"))
                save(self.source, dict(self.bp, user_experience=self.model))
                original = self.source.read_bytes()
                real_link, real_write = os.link, Path.write_bytes
                for failure in ("staging", "late-io", "race"):
                    with self.subTest(failure=failure):
                        out = self.root / failure
                        normal, html, report = (out / name for name in (
                            "data/blueprint.json", "html/blueprint.html", "receipt/build-report.json"))
                        for path in (normal, html, report):
                            path.parent.mkdir(parents=True, exist_ok=True)
                        previous = out / "unrelated-good.txt"
                        previous.write_bytes(b"previous-good-unrelated")
                        reached = []

                        def write(path, raw):
                            if failure == "staging" and b'id="bp-data"' in raw:
                                reached.append("staging")
                                raise OSError("PRIVATE-STAGING-SENTINEL")
                            return real_write(path, raw)

                        def link(source, destination, *args, **kwargs):
                            destination = Path(destination)
                            if destination == html:
                                reached.append(failure)
                                self.assertTrue(normal.is_file())
                                self.assertFalse(report.exists())
                                self.assertTrue(Path(source).read_bytes().rstrip().endswith(b"</html>"))
                                if failure == "late-io":
                                    raise OSError("PRIVATE-LATE-IO-SENTINEL")
                                if failure == "race":
                                    real_write(html, b"raced-previous-good")
                            return real_link(source, destination, *args, **kwargs)

                        stdout, stderr = io.StringIO(), io.StringIO()
                        with mock.patch.object(Path, "write_bytes", new=write), \
                                mock.patch.object(os, "link", side_effect=link), \
                                contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                            code = core.main(list(map(str, [
                                "--data", self.source, "--out", html, "--save-normalized", normal,
                                "--report", report, "--audience", "customer", "--no-product-icons",
                            ])))
                        self.assertNotEqual(code, 0)
                        self.assertTrue(reached, "The injected staging/publication failure must actually occur")
                        self.assertFalse(report.exists())
                        self.assertNotIn('"status": "ok"', stdout.getvalue())
                        self.assertNotIn("PRIVATE-", stdout.getvalue() + stderr.getvalue())
                        self.assertEqual(previous.read_bytes(), b"previous-good-unrelated")
                        if failure == "staging":
                            self.assertFalse(normal.exists())
                            self.assertFalse(html.exists())
                        else:
                            self.assertIn("publication incomplete", (stdout.getvalue() + stderr.getvalue()).lower())
                            self.assertIn("user_experience", json.loads(normal.read_bytes()))
                            if failure == "race":
                                self.assertEqual(html.read_bytes(), b"raced-previous-good")
                            else:
                                self.assertFalse(html.exists())
                        self.assertEqual(self.source.read_bytes(), original)

    def test_explicit_ux_invalid_late_component_and_output_aliases_preserve_good_outputs(self):
                good = self.root / "previous"
                result = self.invoke(True, good, explicit=True, audience="internal")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                before = self.tree(good)
                inputs = (self.source.read_bytes(), self.authored.read_bytes())
                save(self.authored, dict(self.model, scenarios=[]))
                for out in (good, self.root / "invalid"):
                    result = self.invoke(True, out, explicit=True, audience="internal", identity=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(self.tree(good), before)
                self.assertFalse((self.root / "invalid").exists())
                save(self.authored, self.model)
                # Actual installed late component failure, after identity work in staging.
                script = self.skills / "frontier-process/scripts/build_ontology.py"
                reached = self.root / "late-reached.txt"
                script.write_text(
                    "from pathlib import Path\n"
                    f"Path({str(reached)!r}).write_bytes(b'late component reached')\n"
                    "raise SystemExit(2)\n", encoding="utf-8")
                process = self.root / "process.json"
                save(process, {"schema": "frontier-ontology/1.0", "entity_types": []})
                for out in (good, self.root / "late-failure"):
                    result = self.invoke(True, out, explicit=True, audience="internal", identity=True,
                                         extra=["--ontology", process])
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(self.tree(good), before)
                self.assertFalse((self.root / "late-failure").exists())
                self.assertEqual(reached.read_bytes(), b"late component reached")
                for target in (self.authored, self.root / "author.json" / "child.json",
                               self.root / "AUTHOR.JSON"):
                    result = self.invoke(True, self.root / "alias", explicit=True, audience="internal",
                                         extra=["--save-normalized", target])
                    self.assertNotEqual(result.returncode, 0)
                    self.assertFalse((self.root / "alias").exists())
                self.assertEqual((self.source.read_bytes(), self.authored.read_bytes()), inputs)

    def test_internal_publication_failure_has_no_early_completion_report_or_success_receipt(self):
                wrapper = load(str(self.skills / "frontier-blueprint/scripts/build_with_identity.py"))
                out = self.root / "partial"
                report = out / "build-report.json"
                real_open = Path.open

                def fail_receipt(path, mode="r", *args, **kwargs):
                    if path == out / "user-experience/report.json" and mode == "xb":
                        raise OSError("PRIVATE-PUBLICATION-SENTINEL")
                    return real_open(path, mode, *args, **kwargs)

                stdout, stderr = io.StringIO(), io.StringIO()
                with mock.patch.object(Path, "open", new=fail_receipt), \
                        contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    code = wrapper.main(list(map(str, [
                        "--data", self.source, "--out-dir", out, "--audience", "internal",
                        "--user-experience", self.authored, "--no-identity", "--report", report,
                    ])))
                self.assertNotEqual(code, 0)
                self.assertIn("publication incomplete", stderr.getvalue().lower())
                self.assertNotIn("PRIVATE-", stdout.getvalue() + stderr.getvalue())
                self.assertNotIn('"status": "ok"', stdout.getvalue())
                self.assertFalse(report.exists())
                self.assertFalse((out / "user-experience/report.json").exists())
                self.assertTrue((out / "user-experience/user-experience.normalized.json").is_file())

    def test_customer_certification_refuses_tampered_ux_html_sidecar_and_report_before_publication(self):
                wrapper = load(str(self.skills / "frontier-blueprint/scripts/build_with_identity.py"))
                publish = wrapper.publish_customer
                for component in ("html", "sidecar", "report"):
                    out = self.root / ("tampered-" + component)

                    def tamper(a, lib, private_work, summary, original, inputs):
                        stage = private_work / "artifacts"
                        if component == "html":
                            path = stage / summary["html_name"]
                            raw = path.read_bytes()
                            self.assertIn(b"Find the right channel", raw)
                            path.write_bytes(raw.replace(b"Find the right channel", b"PRIVATE-CHILD-SENTINEL"))
                        else:
                            name = "report.json" if component == "report" else "user-experience.normalized.json"
                            path = stage / "user-experience" / name
                            document = json.loads(path.read_bytes())
                            if component == "report":
                                document["warnings"] = ["PRIVATE-CHILD-SENTINEL"]
                            else:
                                document["meta"]["title"] = "PRIVATE-CHILD-SENTINEL"
                            save(path, document)
                        return publish(a, lib, private_work, summary, original, inputs)

                    stdout, stderr = io.StringIO(), io.StringIO()
                    with self.subTest(component=component), \
                            mock.patch.object(wrapper, "publish_customer", side_effect=tamper), \
                            contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                        code = wrapper.main(list(map(str, [
                            "--data", self.source, "--out-dir", out, "--audience", "customer",
                            "--user-experience", self.authored, "--no-identity",
                        ])))
                        self.assertNotEqual(code, 0)
                        self.assertFalse(out.exists())
                        self.assertNotIn("PRIVATE-", stdout.getvalue() + stderr.getvalue())

    def test_all_withheld_cannot_bless_malformed_present_ux_in_a_copied_blueprint(self):
        wrapper = load(str(self.skills / "frontier-blueprint/scripts/build_with_identity.py"))
        publish = wrapper.publish_customer
        bp = copy.deepcopy(self.bp)
        bp["domains"][0]["personas"][1]["src"] = ["E2"]
        save(self.source, bp)
        process = self.root / "process.json"
        save(process, {
            "schema": "frontier-ontology/1.0", "meta": {"short": "Caldova"},
            "namespaces": [{"id": "core"}],
            "entity_types": [{"id": "Request", "namespace": "core", "key": ["requestId"],
                                      "properties": [{"name": "requestId", "type": "string"}]}],
        })
        out = self.root / "malformed-copy"
        good = self.root / "withheld-process"
        result = self.invoke(True, good, explicit=True, extra=["--ontology", process])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assert_private_free(self.tree(good), result.stdout + result.stderr)

        def tamper(a, lib, private_work, summary, original, inputs):
            self.assertEqual(summary["user_experience"]["ux_status"], "withheld")
            path = private_work / "artifacts/ontology/blueprint-ontology.json"
            document = json.loads(path.read_bytes())
            self.assertIn("user_experience", document)
            document["user_experience"] = None
            save(path, document)
            return publish(a, lib, private_work, summary, original, inputs)

        stdout, stderr = io.StringIO(), io.StringIO()
        with mock.patch.object(wrapper, "publish_customer", side_effect=tamper), \
                        contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = wrapper.main(list(map(str, [
                        "--data", self.source, "--out-dir", out, "--audience", "customer",
                        "--user-experience", self.authored, "--ontology", process, "--no-identity",
            ])))
        self.assertNotEqual(code, 0)
        self.assertFalse(out.exists())

    def test_explicit_ux_preserves_financial_source_refusal_and_supported_cache_rebuild(self):
        from tests.unit.test_finops_baseline import DAY, example

        # Optional source-only finance capability is installed only for this
        # compatibility test; synthetic examples grant no financial permission.
        shutil.copytree(ROOT / "plugin/skills/frontier-finops", self.skills / "frontier-finops",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        save(self.source, json.loads((ROOT / "plugin/skills/frontier-blueprint/examples/caldova-blueprint.json")
                                    .read_text(encoding="utf-8")))
        save(self.authored, json.loads((ROOT / UX_SCRIPTS).parent.joinpath("examples/caldova-user-experience.json")
                                      .read_text(encoding="utf-8")))
        financial = self.root / "baseline.json"
        save(financial, example())
        common = ["--agent-finops", financial, "--as-of", DAY.isoformat()]
        refused = self.root / "unacknowledged"
        result = self.invoke(True, refused, explicit=True, audience="internal", extra=common)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(refused.exists())
        first = self.root / "financial-first"
        result = self.invoke(True, first, explicit=True, audience="internal",
                             extra=[*common, "--acknowledge-finops-preview"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        final = json.loads((first / "blueprint.normalized.json").read_bytes())
        self.assertIn("agent_finops", final)
        save(self.source, final)
        before = (self.source.read_bytes(), self.authored.read_bytes(), financial.read_bytes())
        second = self.root / "financial-rebuilt"
        result = self.invoke(True, second, audience="internal",
                             extra=[*common, "--acknowledge-finops-preview"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        rebuilt = json.loads((second / "blueprint.normalized.json").read_bytes())
        self.assertEqual(rebuilt["user_experience"], final["user_experience"])
        self.assertIn("agent_finops", rebuilt)
        self.assertEqual((self.source.read_bytes(), self.authored.read_bytes(), financial.read_bytes()), before)


class UserExperienceCLI(_UserExperienceCLITests, unittest.TestCase):
    def test_customer_text_accepts_relative_identity_template_but_refuses_absolute_paths(self):
        cli = self.cli("apply")
        # Real identity-kit rule, not a local filesystem path.
        self.bp["identity"] = {
            "rules": [{"text": "bots/<schemaname>/bot.xml with <name> and <iconbase64>"}],
        }
        save(self.blueprint, self.bp)
        summary, _ = self.call(cli, self.apply_args(self.root / "relative"), ok=True)
        self.assertEqual(summary["ux_status"], "retained")
        for value in ("/private/context.txt", "Source (/private/context.txt)",
                      'Source "/private/context.txt"', "Source='/private/context.txt'"):
            self.bp["identity"]["rules"][0]["text"] = value
            save(self.blueprint, self.bp)
            self.call(cli, self.apply_args(self.root / "absolute"), ok=False)
            self.assertFalse((self.root / "absolute").exists())

    def test_customer_partial_and_all_withheld_never_emit_private_children_or_author_model(self):
        cli = self.cli("apply")
        self.model["roles"][0]["gaps"] = ["PRIVATE-ROLE-GAP-SENTINEL"]
        self.model["scenarios"][0]["gaps"] = ["PRIVATE-SCENARIO-GAP-SENTINEL"]
        save(self.authored, self.model)
        # Embedded authoring data must not enter the core projection (including future UX hooks).
        self.bp["user_experience"] = self.model
        save(self.blueprint, self.bp)
        original = (self.blueprint.read_bytes(), self.authored.read_bytes())
        core = cli.blueprint_library()
        projector = core.customer_version

        def core_only(document, report):
            self.assertNotIn("user_experience", document)
            return projector(document, report)

        with mock.patch.object(cli, "blueprint_library", return_value=core), \
                mock.patch.object(core, "customer_version", side_effect=core_only):
            for all_withheld in (False, True):
                if all_withheld:
                    self.bp["domains"][0]["personas"][1]["src"] = ["E2"]
                    save(self.blueprint, self.bp)
                out = self.root / ("withheld" if all_withheld else "public")
                summary, diagnostics = self.call(cli, self.apply_args(out), ok=True)
                self.assertEqual(summary["status"], "ok")
                self.assertEqual(summary["ux_status"], "withheld" if all_withheld else "retained")
                inventory = self.inventory(out)
                self.assertEqual(json.loads(inventory["report.json"]), summary)
                self.assertEqual(summary["scope"], "unavailable" if all_withheld else "retained")
                if all_withheld:
                    # Original scope is withheld, not silently reported as zero.
                    self.assertIsNone(summary["counts"])
                    self.assertIsNone(summary["gaps"])
                    self.assertIsNone(summary["selected_surfaces"])
                    self.assertEqual(len(summary["warnings"]), 1)
                    self.assertIn("withheld", summary["warnings"][0])
                else:
                    self.assertEqual(summary["counts"], {
                        "roles": 1, "scenarios": 1, "actions": 1,
                        "surface_recommendations": 4, "host_profiles": 4, "gaps": 1,
                    })
                    self.assertEqual(summary["gaps"], ["Confirm the public workflow with its owner"])
                    self.assertEqual(summary["selected_surfaces"], sorted(SURFACES))
                    self.assertIn("Offline concept; no tenant verification", summary["warnings"])
                self.assertEqual(set(inventory), {"blueprint.json", "report.json"} if all_withheld else {
                    "blueprint.json", "user-experience.normalized.json", "report.json"})
                for name, raw in inventory.items():
                    with self.subTest(all_withheld=all_withheld, file=name):
                        self.assertNotIn(b"PRIVATE-", raw)
                        self.assertNotIn(b"UXR-1", raw)
                        self.assertNotIn(b"UXS-1", raw)
                        self.assertNotIn(str(self.root).encode(), raw)
                        self.assertNotIn(b'"E2"', raw)
                self.assertNotIn("PRIVATE-", diagnostics)
                result = json.loads(inventory["blueprint.json"])
                self.assertEqual("user_experience" in result, not all_withheld)
                if not all_withheld:
                    self.assertEqual([s["id"] for s in result["user_experience"]["scenarios"]], ["UXS-public"])
                    self.assertEqual((self.blueprint.read_bytes(), self.authored.read_bytes()), original)
        self.assertEqual(self.authored.read_bytes(), original[1])

    def test_failed_staging_does_not_publish_or_damage_previous_files(self):
        cli = self.cli("apply")
        original = (self.blueprint.read_bytes(), self.authored.read_bytes())
        destination = self.root / "out"
        with mock.patch.object(Path, "write_bytes", side_effect=OSError("PRIVATE-WRITE-SENTINEL")):
            _, text = self.call(cli, self.apply_args(destination), ok=False)
        self.assertNotIn("PRIVATE-", text)
        self.assertFalse(destination.exists())
        with mock.patch.object(cli, "project_customer", side_effect=RuntimeError("programming bug")):
            with self.assertRaisesRegex(RuntimeError, "programming bug"):
                cli.main(list(map(str, self.apply_args(destination))))
        # Exclusive publication cannot replace a racing caller-created directory.
        shared = sys.modules["seed_user_experience"]
        original_output_path = shared.output_path

        def reserve_race(value, inputs):
            checked = original_output_path(value, inputs)
            if Path(value) == destination:
                destination.mkdir()
                (destination / "previous-good.txt").write_bytes(b"untouched")
            return checked

        with mock.patch.object(shared, "output_path", side_effect=reserve_race):
            self.call(cli, self.apply_args(destination), ok=False)
        self.assertEqual(self.inventory(destination), {"previous-good.txt": b"untouched"})
        # Nothing in our code owns an existing dir, even after a failed attempt.
        self.call(cli, self.apply_args(destination), ok=False)
        self.assertEqual(self.inventory(destination), {"previous-good.txt": b"untouched"})
        shutil.rmtree(destination)
        self.assertEqual((self.blueprint.read_bytes(), self.authored.read_bytes()), original)

    def test_post_reservation_data_link_failure_has_no_success_receipt(self):
        cli = self.cli("apply")
        original = (self.blueprint.read_bytes(), self.authored.read_bytes())
        previous = self.root / "previous"
        previous.mkdir()
        (previous / "report.json").write_bytes(b"previous-good")
        destination = self.root / "partial"
        linked, real_link = [], os.link

        def fail_final_data(source, target):
            linked.append(Path(target).name)
            if Path(target).name == "user-experience.normalized.json":
                raise OSError("PRIVATE-LINK-SENTINEL " + str(self.root))
            return real_link(source, target)

        with mock.patch.object(os, "link", side_effect=fail_final_data):
            summary, text = self.call(cli, self.apply_args(destination), ok=False)
        self.assertTrue(destination.is_dir())
        self.assertFalse((destination / "report.json").exists(), "Incomplete data must have no ok receipt")
        self.assertEqual(linked, ["blueprint.json", "user-experience.normalized.json"])
        self.assertEqual(summary["category"], "publication")
        self.assertEqual(summary["code"], "PUBLICATION_INCOMPLETE")
        self.assertEqual(summary["publication_status"], "incomplete")
        self.assertIs(summary["success_receipt"], False)
        self.assertIn("new destination", summary["guidance"])
        self.assertNotIn("PRIVATE-", text)
        self.assertNotIn(str(self.root), text)
        partial = self.inventory(destination)
        self.assertEqual(set(partial), {"blueprint.json"})
        self.assertNotIn(b"PRIVATE-", partial["blueprint.json"])
        self.call(cli, self.apply_args(destination), ok=False)
        self.assertEqual(self.inventory(destination), partial)
        self.assertEqual(self.inventory(previous), {"report.json": b"previous-good"})
        self.assertEqual((self.blueprint.read_bytes(), self.authored.read_bytes()), original)

    def test_physical_symlink_aliases_are_refused(self):
        cli = self.cli("apply")
        destination = self.root / "out"
        alias = self.root / "alias"
        try:
            alias.symlink_to(self.root, target_is_directory=True)
        except OSError:
            self.skipTest("Host does not permit symbolic link creation")
        self.call(cli, self.apply_args(alias / "out"), ok=False)
        args = ["--blueprint", alias / self.blueprint.name, "--model", self.authored,
                "--out-dir", destination, "--audience", "customer"]
        self.call(cli, args, ok=False)
        self.assertFalse(destination.exists())

    def test_customer_shared_metadata_cannot_bypass_terms_or_carry_absolute_paths(self):
        cli = self.cli("apply")
        for case in ("original terms", "windows path", "posix path",
                     "file URI", "removed role ID", "removed child text"):
            with self.subTest(case=case):
                bp, model = customer_fixtures()
                if case == "original terms":
                    bp["meta"]["internal_terms"] = ["PRIVATE-TERM-SENTINEL"]
                    model["meta"]["title"] = "Design for PRIVATE-TERM-SENTINEL"
                elif case == "windows path":
                    model["meta"]["gaps"] = ["Source is C:\\private\\PRIVATE-PATH-SENTINEL.txt"]
                elif case == "posix path":
                    model["host_profiles"][0]["limitations"] = ["/private/PRIVATE-PATH-SENTINEL.txt"]
                elif case == "file URI":
                    model["meta"]["title"] = "Source file:///private/PRIVATE-PATH-SENTINEL.txt"
                elif case == "removed role ID":
                    model["meta"]["title"] = "Report for UXR-1"
                else:
                    model["meta"]["title"] = "Report for PRIVATE-CHILD-SENTINEL"
                save(self.blueprint, bp)
                save(self.authored, model)
                out = self.root / ("unsafe-" + case.replace(" ", "-"))
                _, text = self.call(cli, self.apply_args(out), ok=False)
                self.assertNotIn("PRIVATE-", text)
                self.assertNotIn(str(self.root), text)
                self.assertFalse(out.exists())

    def test_actual_installed_source_subprocess_has_no_repository_imports(self):
        self.cli("apply")  # A readable RED assertion before attempting the missing script.
        installed = self.root / "installed" / "skills"
        for skill in ("frontier-user-experience", "frontier-blueprint"):
            shutil.copytree(ROOT / "plugin/skills" / skill / "scripts", installed / skill / "scripts",
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        script = installed / "frontier-user-experience/scripts/apply_user_experience.py"
        env = dict(os.environ, PYTHONPATH="", PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1")
        for index in range(2):
            out = self.root / f"installed-out-{index}"
            run = subprocess.run(
                [sys.executable, "-I", "-B", str(script), *map(str, self.apply_args(out))],
                cwd=self.root, env=env, capture_output=True, text=True, encoding="utf-8", timeout=60)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            self.assertEqual(run.stderr, "")
            for raw in self.inventory(out).values():
                self.assertNotIn(b"PRIVATE-", raw)
            if index == 0:
                first = self.inventory(out)
            else:
                self.assertEqual(self.inventory(out), first)
        bp = copy.deepcopy(self.bp)
        bp["ontology"] = {"sources": []}
        save(self.blueprint, bp)
        out = self.root / "missing-process"
        run = subprocess.run(
            [sys.executable, "-I", "-B", str(script), *map(str, self.apply_args(out))],
            cwd=self.root, env=env, capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("dependency", run.stdout + run.stderr)
        self.assertFalse(out.exists())
        save(self.blueprint, self.bp)
        shutil.rmtree(installed / "frontier-blueprint")
        out = self.root / "missing-dependency"
        run = subprocess.run(
            [sys.executable, "-I", "-B", str(script), *map(str, self.apply_args(out))],
            cwd=self.root, env=env, capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("dependency", run.stdout + run.stderr)
        self.assertNotIn(str(self.root), run.stdout + run.stderr)
        self.assertFalse(out.exists())
