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


class UserExperienceCLI(unittest.TestCase):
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
