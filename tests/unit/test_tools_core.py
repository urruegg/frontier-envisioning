"""Template assembly, neutrality scanner, repository rules, release notes and the release manifest."""
from __future__ import annotations

import io
import contextlib
import json
import os
import subprocess
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from tests.unit._util import ROOT, load

assemble = load("tools/assemble_template.py")
neutrality = load("tools/neutrality.py")
check_repo = load("tools/check_repo.py")
release_notes = load("tools/release_notes.py")
verify_release = load("tools/verify_release.py")
fe_lib = load("tools/fe_lib.py")
build_package = load("tools/build_package.py")
build_demo = load("tools/build_demo.py")


class Template(unittest.TestCase):
    def test_committed_template_is_assembled_from_the_sources(self):
        self.assertEqual(assemble.assemble(), fe_lib.TEMPLATE.read_bytes())

    def test_drift_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "t.html"
            out.write_bytes(b"stale")
            self.assertEqual(assemble.main(["--check", "--out", str(out)]), 1)
            self.assertEqual(assemble.main(["--out", str(out)]), 0)
            self.assertEqual(assemble.main(["--check", "--out", str(out)]), 0)


class PackagePortability(unittest.TestCase):
    def test_skill_files_use_case_sensitive_relative_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "references").mkdir()
            (root / "SKILL.md").write_text("skill", encoding="utf-8")
            (root / "references" / "method.md").write_text("reference", encoding="utf-8")
            with mock.patch.object(build_package, "PLUGIN", root):
                names = [p.relative_to(root).as_posix() for p in build_package.files_under(root)]
        self.assertEqual(names, ["SKILL.md", "references/method.md"])

    def test_archive_creator_metadata_is_portable(self):
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as archive:
            build_package.add_bytes(archive, b"content", "SKILL.md")
        with zipfile.ZipFile(data) as archive:
            info = archive.getinfo("SKILL.md")
        self.assertEqual(info.create_system, 3)
        self.assertEqual(info.date_time, build_package.FIXED_DATE)
        self.assertEqual(info.external_attr, 0o644 << 16)


class DemoPortability(unittest.TestCase):
    def setUp(self):
        version = mock.patch.object(build_demo, "plugin_version", return_value="2.0.0", create=True)
        version.start()
        self.addCleanup(version.stop)

    def test_generated_text_and_zip_are_canonical_without_changing_binary_data(self):
        self.assertTrue(hasattr(build_demo, "canonicalise_outputs"), "demo output canonicalisation is missing")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "demo.html").write_bytes(b"<html>\r\nCaldova\r\n</html>\r\n")
            kit = out / "identity"
            kit.mkdir()
            text = kit / "README.md"
            text.write_bytes(b"Caldova\r\nidentity\r\n")
            png = kit / "icon.png"
            binary = b"\x89PNG\r\n\x1a\nbinary\r\n"
            png.write_bytes(binary)
            archive_path = out / "identity.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.comment = b"Caldova identity"
                for name, data in (("identity/icon.png", binary), ("identity/README.md", text.read_bytes())):
                    info = zipfile.ZipInfo(name, date_time=(2026, 10, 30, 0, 0, 0))
                    info.create_system = 0
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    archive.writestr(info, data)
            build_demo.canonicalise_outputs(out, archive_path)
            self.assertEqual((out / "demo.html").read_bytes(), b"<html>\nCaldova\n</html>\n")
            self.assertEqual(text.read_bytes(), b"Caldova\nidentity\n")
            self.assertEqual(png.read_bytes(), binary)
            with zipfile.ZipFile(archive_path) as archive:
                self.assertEqual(archive.comment, b"Caldova identity")
                self.assertEqual(archive.namelist(), ["identity/README.md", "identity/icon.png"])
                self.assertEqual(archive.read("identity/README.md"), text.read_bytes())
                self.assertEqual(archive.read("identity/icon.png"), binary)
                for info in archive.infolist():
                    self.assertEqual(info.create_system, 3)
                    self.assertEqual(info.date_time, (2026, 10, 30, 0, 0, 0))
                    self.assertEqual(info.external_attr, 0o644 << 16)
            first = archive_path.read_bytes()
            build_demo.canonicalise_outputs(out, archive_path)
            self.assertEqual(archive_path.read_bytes(), first)

    def wrapper_without_converter(self, cmd, **kwargs):
        out = Path(cmd[cmd.index("--out-dir") + 1])
        kit = out / "identity" / "caldova-agent-identity"
        card = kit / "agents" / "sample" / "identity" / "card.svg"
        card.parent.mkdir(parents=True)
        card.write_text("<svg/>\n", encoding="utf-8")
        catalogue = kit / "catalog.html"
        catalogue.write_text("<html/>\n", encoding="utf-8")
        archive = kit.parent / "Caldova - agent identity package v1.0.zip"
        with zipfile.ZipFile(archive, "w") as zip_file:
            zip_file.writestr("caldova-agent-identity/catalog.html", catalogue.read_bytes())
        (out / fe_lib.DEMO_HTML_NAME).write_bytes(b"<html/>\r\n")
        summary = {
            "identity": {
                "kit": str(kit), "zip": str(archive), "catalogue": str(catalogue),
                "tests": "passed", "validation": {"errors": []}, "without_identity": [],
                "png": {"converted": 0, "method": None},
            },
            "blueprint": {"stats": {}},
        }
        return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(summary), stderr="")

    def test_default_demo_reports_missing_raster_conversion_as_failure(self):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(build_demo.demo_raster, "PREVIEW_VERSIONS", set()), \
                mock.patch.object(build_demo.subprocess, "run", side_effect=self.wrapper_without_converter), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            out = Path(tmp) / "demo"
            code = build_demo.main(["--out", str(out)])
            report = json.loads((out / "build-report.json").read_text(encoding="utf-8"))
        self.assertEqual(code, 1)
        self.assertEqual(report.get("status"), "incomplete")
        self.assertIn("raster conversion incomplete", output.getvalue())
        self.assertIn("unavailable", output.getvalue())

    def test_explicit_svg_only_demo_is_labelled_and_still_writes_lf(self):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(build_demo.subprocess, "run", side_effect=self.wrapper_without_converter), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            out = Path(tmp) / "demo"
            self.assertEqual(build_demo.main(["--out", str(out), "--no-png"]), 0)
            self.assertEqual((out / fe_lib.DEMO_HTML_NAME).read_bytes(), b"<html/>\n")
        self.assertIn('"variant": "svg-only"', output.getvalue())

    def test_full_demo_requires_the_reported_png_to_exist(self):
        def reported_conversion(cmd, **kwargs):
            result = self.wrapper_without_converter(cmd, **kwargs)
            summary = json.loads(result.stdout)
            summary["identity"]["png"] = {"converted": 1, "method": "fixture"}
            result.stdout = json.dumps(summary)
            return result

        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(build_demo.demo_raster, "PREVIEW_VERSIONS", set()), \
                mock.patch.object(build_demo.subprocess, "run", side_effect=reported_conversion), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(build_demo.main(["--out", str(Path(tmp) / "demo")]), 1)
        self.assertIn("1 missing PNGs", output.getvalue())

    def test_full_demo_with_complete_conversion_retains_renderer_evidence(self):
        def complete_conversion(cmd, **kwargs):
            result = self.wrapper_without_converter(cmd, **kwargs)
            summary = json.loads(result.stdout)
            kit = Path(summary["identity"]["kit"])
            (kit / "agents" / "sample" / "identity" / "card.png").write_bytes(b"\x89PNG\r\n\x1a\n")
            summary["identity"]["png"] = {"converted": 1, "method": "fixture"}
            result.stdout = json.dumps(summary)
            return result

        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(build_demo.demo_raster, "PREVIEW_VERSIONS", set()), \
                mock.patch.object(build_demo.subprocess, "run", side_effect=complete_conversion), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            out = Path(tmp) / "demo"
            self.assertEqual(build_demo.main(["--out", str(out)]), 0)
            report = json.loads((out / "build-report.json").read_text(encoding="utf-8"))
        self.assertEqual(report["identity"]["png"], {"converted": 1, "method": "fixture"})
        self.assertEqual(report.get("status"), "built")
        self.assertIn('"variant": "full"', output.getvalue())


class DemoReleaseDate(unittest.TestCase):
    def test_baseline_rate_age_uses_the_explicit_build_date(self):
        self.assertTrue(hasattr(build_demo, "build_at_release_date"), "release-date model generation is missing")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            folder = out / "value-finops"
            folder.mkdir()
            data = folder / "blueprint-value-finops.json"
            finops, value = folder / "finops.json", folder / "value.json"
            shutil.copyfile(build_demo.EXAMPLES["data"], data)
            shutil.copyfile(build_demo.EXAMPLES["finops"], finops)
            shutil.copyfile(build_demo.EXAMPLES["value"], value)
            with mock.patch.object(sys, "path", [str(fe_lib.SKILLS / "frontier-finops" / "scripts"), *sys.path]):
                calculator = load("plugin/skills/frontier-finops/scripts/finops_calc.py", "test_date_finops")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(calculator.main(["--finops", str(finops), "--value", str(value),
                                                  "--acknowledge-finops-preview"]), 0)
                summary = {"value_finops": {"folder": str(folder), "finops": str(finops), "value": str(value)}}
                self.assertEqual(build_demo.build_at_release_date(
                    out, summary, "2026-11-08", acknowledge_finops_preview=True), 0)
                self.assertEqual(json.loads(data.read_text(encoding="utf-8"))["finops"]["rates_age_days"], 4)
                self.assertEqual(build_demo.build_at_release_date(
                    out, summary, "2026-11-09", acknowledge_finops_preview=True), 0)
                self.assertEqual(json.loads(data.read_text(encoding="utf-8"))["finops"]["rates_age_days"], 5)
                self.assertTrue((out / fe_lib.DEMO_HTML_NAME).is_file())


class DevGateWiring(unittest.TestCase):
    gate_commands = ("cmd_template_check", "cmd_lint", "cmd_docs", "cmd_scan", "cmd_test", "cmd_selftest",
                     "cmd_package", "cmd_demo", "cmd_docs_demo_check", "cmd_dom")

    def test_validation_children_do_not_create_source_bytecode(self):
        for command, target in (("test", "cmd_test"), ("selftest", "cmd_selftest")):
            with self.subTest(command=command), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                source = root / "fixture_module.py"
                source.write_bytes(b"VALUE = 7\n")
                dev = load("tools/dev.py")

                def child_import():
                    result = subprocess.run(
                        [sys.executable, "-c", "import fixture_module; print(fixture_module.VALUE)"],
                        cwd=root, capture_output=True, text=True, check=True,
                    )
                    self.assertEqual(result.stdout.strip(), "7")

                with mock.patch.dict(os.environ, {"PYTHONDONTWRITEBYTECODE": "0"}), \
                        mock.patch.object(dev, target, side_effect=child_import), \
                        contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(dev.main([command]), 0)
                self.assertEqual(source.read_bytes(), b"VALUE = 7\n")
                self.assertFalse((root / "__pycache__").exists())

    def outcome(self, status):
        return {
            "status": status, "version": "1.10.0", "source_commit": "a" * 40 if status == "verified" else None,
            "manifest": None, "message": {
                "verified": "release 1.10.0: 4 of 4 artefacts reproduced",
                "development": "No exact published release or conflicting tag for v1.10.0",
                "not-performed": "Published-release comparison not performed: no offline evidence",
            }[status],
        }

    @contextlib.contextmanager
    def gate_fixture(self, dev, outcome=None, error=None):
        calls = []
        commands = {name: mock.Mock(side_effect=lambda *a, name=name, **kw: calls.append(name))
                    for name in self.gate_commands}
        check = mock.Mock(return_value=outcome, side_effect=error)
        # main is only the old int-only boundary: keeping it offline lets RED
        # show that check was never called, rather than touching GitHub.
        verifier = SimpleNamespace(check=check, plugin_version=lambda: "1.10.0", main=lambda argv: 0)
        check.side_effect = error or (lambda *a, **kw: (calls.append("release"), outcome)[1])
        output = io.StringIO()
        with mock.patch.multiple(dev, **commands), mock.patch.object(dev, "load_module", return_value=verifier), \
                contextlib.redirect_stdout(output):
            yield check, output, commands, calls

    def test_release_policy_matrix_runs_actual_release_step_and_summary(self):
        for argv, ci, online in ((["check"], "", False), (["check", "--strict"], "", False),
                                 (["ci"], "", True), (["check"], "true", True)):
            with self.subTest(argv=argv, ci=ci):
                dev = load("tools/dev.py")
                result = self.outcome("development" if online else "not-performed")
                with mock.patch.dict(os.environ, {"CI": ci}), self.gate_fixture(dev, result) as (check, out, cmds, calls):
                    self.assertEqual(dev.main(argv), 0)
                check.assert_called_once_with(dev.ROOT, "1.10.0", online=online)
                cmds["cmd_test"].assert_called_once_with(include_slow=True)
                self.assertEqual(calls, [
                    "cmd_template_check", "cmd_lint", "cmd_docs", "cmd_scan", "cmd_test", "cmd_selftest",
                    "cmd_package", "cmd_demo", "cmd_docs_demo_check", "release", "cmd_dom", "cmd_scan",
                ])
                self.assertEqual(dev.RESULTS[0][:2], ("release reproduction", f"{result['status']}: {result['message']}"))
                self.assertIn(result["status"], out.getvalue())
                self.assertIn(result["message"], out.getvalue())
                self.assertEqual("ALL GATES PASSED" in out.getvalue(), online)
                if not online:
                    self.assertIn("LOCAL CHECKS COMPLETED; published-release verification NOT PERFORMED", out.getvalue())
                self.assertEqual(dev.STRICT, online or "--strict" in argv)

    def test_verified_summary_includes_released_source_and_actual_outcome(self):
        dev = load("tools/dev.py")
        result = self.outcome("verified")
        with mock.patch.dict(os.environ, {"CI": ""}), self.gate_fixture(dev, result) as (_, out, _, _):
            self.assertEqual(dev.main(["check"]), 0)
        self.assertIn(result["source_commit"], out.getvalue())
        self.assertIn("verified: " + result["message"], out.getvalue())
        self.assertIn("ALL GATES PASSED", out.getvalue())

    def test_release_error_stops_before_dom_and_records_diagnostic(self):
        dev = load("tools/dev.py")
        with mock.patch.dict(os.environ, {"CI": ""}), \
                self.gate_fixture(dev, error=ValueError("missing: dist/plugin.zip")) as (check, out, cmds, _):
            self.assertEqual(dev.main(["check"]), 1)
        check.assert_called_once_with(dev.ROOT, "1.10.0", online=False)
        cmds["cmd_dom"].assert_not_called()
        self.assertEqual(cmds["cmd_scan"].call_count, 1)
        self.assertIn("missing: dist/plugin.zip", dev.RESULTS[0][1])
        self.assertIn("GATE FAILED", out.getvalue())
        self.assertNotIn("ALL GATES PASSED", out.getvalue())

    def test_ci_authentication_error_fails_closed(self):
        dev = load("tools/dev.py")
        with mock.patch.dict(os.environ, {"CI": "true"}), \
                self.gate_fixture(dev, error=ValueError("GitHub metadata request failed")) as (check, out, cmds, _):
            self.assertEqual(dev.main(["check"]), 1)
        check.assert_called_once_with(dev.ROOT, "1.10.0", online=True)
        cmds["cmd_dom"].assert_not_called()
        self.assertIn("GitHub metadata request failed", out.getvalue())
        self.assertNotIn("ALL GATES PASSED", out.getvalue())

    def test_ci_cannot_accept_an_unavailable_comparison(self):
        dev = load("tools/dev.py")
        with mock.patch.dict(os.environ, {"CI": ""}), \
                self.gate_fixture(dev, self.outcome("not-performed")) as (_, out, cmds, _):
            self.assertEqual(dev.main(["ci"]), 1)
        cmds["cmd_dom"].assert_not_called()
        self.assertNotIn("ALL GATES PASSED", out.getvalue())

    def test_repeated_main_calls_reset_policy_and_results(self):
        dev = load("tools/dev.py")
        for argv, ci, online, status in (
            (["ci"], "", True, "development"), (["check"], "", False, "not-performed"),
            (["check"], "true", True, "development"), (["check", "--strict"], "", False, "not-performed"),
            (["check"], "", False, "verified"),
        ):
            with self.subTest(argv=argv, ci=ci), mock.patch.dict(os.environ, {"CI": ci}), \
                    self.gate_fixture(dev, self.outcome(status)) as (check, out, _, _):
                self.assertEqual(dev.main(argv), 0)
                check.assert_called_once_with(dev.ROOT, "1.10.0", online=online)
                self.assertEqual(len(dev.RESULTS), 1)
                self.assertEqual("ALL GATES PASSED" in out.getvalue(), status != "not-performed")
                self.assertEqual(dev.STRICT, online or "--strict" in argv)

    def test_ci_includes_pipeline_tests(self):
        dev = load("tools/dev.py", "dev_gate_wiring")
        with mock.patch.multiple(
            dev,
            cmd_template_check=mock.DEFAULT,
            cmd_lint=mock.DEFAULT,
            cmd_docs=mock.DEFAULT,
            cmd_scan=mock.DEFAULT,
            cmd_test=mock.DEFAULT,
            cmd_selftest=mock.DEFAULT,
            cmd_package=mock.DEFAULT,
            cmd_demo=mock.DEFAULT,
            cmd_docs_demo_check=mock.DEFAULT,
            cmd_verify_release=mock.DEFAULT,
            cmd_dom=mock.DEFAULT,
        ) as commands:
            self.assertEqual(dev.main(["ci"]), 0)
        commands["cmd_test"].assert_called_once_with(include_slow=True)


class BrowserCache(unittest.TestCase):
    def test_default_cache_is_project_local(self):
        dev = load("tools/dev.py", "browser_cache_default")
        self.assertTrue(hasattr(dev, "browser_env"), "browser environment helper is missing")
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(
                dev.browser_env(),
                {"PLAYWRIGHT_BROWSERS_PATH": str(fe_lib.BUILD / "playwright-browsers")},
            )

    def test_explicit_cache_override_is_preserved(self):
        dev = load("tools/dev.py", "browser_cache_override")
        self.assertTrue(hasattr(dev, "browser_env"), "browser environment helper is missing")
        with mock.patch.dict(os.environ, {"PLAYWRIGHT_BROWSERS_PATH": "custom-cache"}, clear=True):
            self.assertEqual(dev.browser_env(), {"PLAYWRIGHT_BROWSERS_PATH": "custom-cache"})

    def test_setup_passes_the_browser_cache(self):
        dev = load("tools/dev.py", "browser_cache_setup")
        with mock.patch.dict(os.environ, {}, clear=True), \
                mock.patch.object(dev, "run", return_value=0) as run, \
                mock.patch.object(dev, "which", return_value="npm"), \
                mock.patch.object(dev, "npx", return_value="npx"):
            self.assertEqual(dev.cmd_setup(), 0)
        self.assertEqual(
            run.call_args.kwargs.get("env"),
            {"PLAYWRIGHT_BROWSERS_PATH": str(fe_lib.BUILD / "playwright-browsers")},
        )

    def test_e2e_passes_the_browser_cache(self):
        dev = load("tools/dev.py", "browser_cache_e2e")
        ux = fe_lib.BUILD / "fixture-user-experience"
        with mock.patch.dict(os.environ, {}, clear=True), \
                mock.patch.object(dev, "run", return_value=0) as run, \
                mock.patch.object(dev, "node_modules", return_value=True), \
                mock.patch.object(dev, "cmd_demo"), \
                mock.patch.object(dev, "prepare_user_experience_fixture", return_value=ux), \
                mock.patch.object(dev, "tool", return_value=0):
            dev.cmd_e2e()
        self.assertEqual(
            run.call_args.kwargs.get("env"),
            {"PLAYWRIGHT_BROWSERS_PATH": str(fe_lib.BUILD / "playwright-browsers"),
             "FRONTIER_SITE_DIR": str(fe_lib.BUILD / "site-e2e"),
             "BLUEPRINT_BASELINE_HTML": str(fe_lib.BUILD / "demo-agent-finops-preview" / fe_lib.DEMO_HTML_NAME),
             "BLUEPRINT_UX_HTML": str(ux / fe_lib.DEMO_HTML_NAME)},
        )


class PreviewGateFixtures(unittest.TestCase):
    def test_ci_browser_job_uses_the_isolated_fixture_runner(self):
        import yaml

        workflow = yaml.safe_load((fe_lib.ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"))
        browser_step = next(step for step in workflow["jobs"]["l2"]["steps"] if step.get("name") == "Browser tests")
        self.assertEqual(browser_step["run"], "python tools/dev.py e2e --strict")
        self.assertEqual(
            workflow["jobs"]["l2"].get("env", {}).get("PLAYWRIGHT_BROWSERS_PATH"),
            "${{ github.workspace }}/build/playwright-browsers",
            "Chromium installation and the task runner must use the same explicit cache",
        )

    def test_dom_prepares_explicit_preview_and_passes_both_fixtures(self):
        dev = load("tools/dev.py")
        ux = fe_lib.BUILD / "fixture-user-experience"
        with mock.patch.object(dev, "which", return_value="node"), \
                mock.patch.object(dev, "node_modules", return_value=True), \
                mock.patch.object(dev, "cmd_demo"), \
                mock.patch.object(dev, "prepare_user_experience_fixture", return_value=ux), \
                mock.patch.object(dev, "tool", return_value=0) as tool, \
                mock.patch.object(dev, "run", return_value=0) as run:
            dev.cmd_dom()
        preview = fe_lib.BUILD / "demo-finops-preview"
        baseline = fe_lib.BUILD / "demo-agent-finops-preview"
        tool.assert_any_call("build_demo", [
            "--out", str(preview), "--with-finops-preview", "--acknowledge-finops-preview",
        ])
        tool.assert_any_call("build_demo", [
            "--out", str(baseline), "--with-finops-baseline", "--acknowledge-finops-preview",
        ])
        self.assertEqual(run.call_args.kwargs["env"], {
            "BLUEPRINT_HTML": str(fe_lib.DEMO_DIR / fe_lib.DEMO_HTML_NAME),
            "BLUEPRINT_PREVIEW_HTML": str(preview / fe_lib.DEMO_HTML_NAME),
            "BLUEPRINT_BASELINE_HTML": str(baseline / fe_lib.DEMO_HTML_NAME),
            "BLUEPRINT_UX_HTML": str(ux / fe_lib.DEMO_HTML_NAME),
        })

    def test_e2e_prepares_an_isolated_site_with_both_real_csp_fixtures(self):
        dev = load("tools/dev.py")
        ux = fe_lib.BUILD / "fixture-user-experience"
        with mock.patch.object(dev, "node_modules", return_value=True), \
                mock.patch.object(dev, "cmd_demo"), \
                mock.patch.object(dev, "prepare_user_experience_fixture", return_value=ux), \
                mock.patch.object(dev, "tool", return_value=0) as tool, \
                mock.patch.object(dev, "run", return_value=0) as run:
            dev.cmd_e2e()
        preview = fe_lib.BUILD / "demo-finops-preview"
        baseline = fe_lib.BUILD / "demo-agent-finops-preview"
        tool.assert_any_call("build_demo", [
            "--out", str(preview), "--with-finops-preview", "--acknowledge-finops-preview",
        ])
        tool.assert_any_call("build_site", [
            "--out", str(fe_lib.BUILD / "site-e2e"), "--preview-demo", str(preview),
            "--baseline-demo", str(baseline), "--ux-demo", str(ux), "--auth", "none",
        ])
        self.assertEqual(run.call_args.kwargs["env"]["FRONTIER_SITE_DIR"], str(fe_lib.BUILD / "site-e2e"))

    def test_failed_preview_build_stops_the_test_runner(self):
        for command in ("cmd_dom", "cmd_e2e"):
            with self.subTest(command=command):
                dev = load("tools/dev.py")
                with mock.patch.object(dev, "which", return_value="node"), \
                        mock.patch.object(dev, "node_modules", return_value=True), \
                        mock.patch.object(dev, "cmd_demo"), \
                        mock.patch.object(dev, "tool", return_value=1), \
                        mock.patch.object(dev, "run") as run:
                    with self.assertRaises(dev.GateFailure):
                        getattr(dev, command)()
                    run.assert_not_called()

    def test_failed_baseline_build_stops_both_runners(self):
        for command in ("cmd_dom", "cmd_e2e"):
            with self.subTest(command=command):
                dev = load("tools/dev.py")
                with mock.patch.object(dev, "which", return_value="node"), \
                        mock.patch.object(dev, "node_modules", return_value=True), \
                        mock.patch.object(dev, "cmd_demo"), \
                        mock.patch.object(dev, "tool", side_effect=[0, 1]), \
                        mock.patch.object(dev, "run") as run:
                    with self.assertRaisesRegex(dev.GateFailure, "baseline"):
                        getattr(dev, command)()
                    run.assert_not_called()

    def test_dom_helper_exports_baseline_path_without_new_ui_logic(self):
        helper = (ROOT / "tests/dom/helpers.mjs").read_text(encoding="utf-8")
        self.assertIn("export const BASELINE_HTML = process.env.BLUEPRINT_BASELINE_HTML", helper)
        self.assertIn('"demo-agent-finops-preview"', helper)


class BaselineSelftest(unittest.TestCase):
    def test_unicode_installed_child_explicitly_uses_utf8(self):
        selftest = load("tools/selftest.py")
        with tempfile.TemporaryDirectory(prefix="task5-\u00fc-") as directory:
            root = Path(directory)
            script = root / "probe.py"
            script.write_text(
                "import json, sys\n"
                "from pathlib import Path\n"
                "if len(sys.argv) > 1:\n"
                "    print(str(Path(__file__)))\n"
                "else:\n"
                "    print(json.dumps({'utf8_mode': sys.flags.utf8_mode, 'encoding': sys.stdout.encoding}))\n",
                encoding="utf-8")
            facts_run = selftest.installed_run(script, [], root)
            self.assertEqual(facts_run.returncode, 0, facts_run.stderr)
            facts = json.loads(facts_run.stdout)
            self.assertEqual(facts["utf8_mode"], 1, facts)
            self.assertEqual(facts["encoding"].lower().replace("_", "-"), "utf-8")
            raw_run = selftest.installed_run(script, ["raw"], root)
            self.assertEqual(raw_run.returncode, 0, raw_run.stderr)
            self.assertEqual(raw_run.stdout.strip(), str(script))
            self.assertIn("\u00fc", raw_run.stdout)

    def test_cli_subprocess_has_no_pythonpath_or_in_process_import_substitute(self):
        selftest = load("tools/selftest.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            scripts, work, poison = root / "scripts", root / "work", root / "poison"
            for path in (scripts, work, poison):
                path.mkdir()
            (scripts / "task5_probe_helper.py").write_text("VALUE = 'installed-sibling'\n", encoding="utf-8")
            for path in (work, poison):
                (path / "task5_probe_helper.py").write_text("raise AssertionError('wrong import')\n", encoding="utf-8")
            script = scripts / "probe.py"
            script.write_text(
                "import json, sys, task5_probe_helper\n"
                "print(json.dumps({'value': task5_probe_helper.VALUE, 'path': sys.path, "
                "'no_site': sys.flags.no_user_site, 'ignore_env': sys.flags.ignore_environment, "
                "'no_bytecode': sys.dont_write_bytecode}))\n", encoding="utf-8")
            with mock.patch.dict(os.environ, {"PYTHONPATH": str(poison), "PYTHONHOME": str(poison)}):
                result = selftest.installed_run(script, [], work)
            self.assertEqual(result.returncode, 0, result.stderr)
            facts = json.loads(result.stdout)
            self.assertEqual(facts["value"], "installed-sibling")
            self.assertNotIn(str(poison), facts["path"])
            self.assertEqual(facts["no_site"], 1)
            self.assertEqual(facts["ignore_env"], 1)
            self.assertIs(facts["no_bytecode"], True)
            self.assertFalse(list(root.rglob("__pycache__")))

    def test_real_cli_selftest_contract(self):
        selftest = load("tools/selftest.py")
        self.assertTrue(callable(getattr(selftest, "baseline_cli_checks", None)),
                        "the installed baseline CLI self-test is missing")
        results = []
        with tempfile.TemporaryDirectory() as directory:
            selftest.baseline_cli_checks(ROOT / "plugin", Path(directory),
                                         lambda name, passed, detail="": results.append((name, passed, detail)))
        self.assertGreaterEqual(len(results), 10)
        self.assertTrue(all(passed for _, passed, _ in results), results)


class Neutrality(unittest.TestCase):
    def test_terms_match_whole_words_case_and_form_insensitive(self):
        h = {neutrality.term_hash("Acme Widgets"), neutrality.term_hash("Zürich")}
        self.assertEqual([w for _, w in neutrality.find_terms("Meeting with ACME   widgets", h)], ["acme widgets"])
        self.assertEqual(neutrality.find_terms("acmewidgets and acme alone", h), [])
        self.assertTrue(neutrality.find_terms("in Zu\u0308rich", h), "combining umlaut is normalised")

    def test_denylist_holds_hashes_only(self):
        lines = [ln for ln in neutrality.DENYLIST.read_text(encoding="utf-8").splitlines() if ln and not ln.startswith("#")]
        self.assertTrue(lines)
        self.assertTrue(all(len(ln) == 64 and all(c in "0123456789abcdef" for c in ln) for ln in lines))

    def test_extra_terms_from_the_environment(self):
        old = os.environ.get("FRONTIER_NEUTRALITY_EXTRA")
        os.environ["FRONTIER_NEUTRALITY_EXTRA"] = "Secret Corp"
        try:
            self.assertTrue(neutrality.find_terms("hello secret corp"))
        finally:
            if old is None:
                del os.environ["FRONTIER_NEUTRALITY_EXTRA"]
            else:
                os.environ["FRONTIER_NEUTRALITY_EXTRA"] = old

    def test_repository_is_customer_neutral(self):
        self.assertEqual(neutrality.scan_paths(fe_lib.tracked_files()), [])


class RepositoryRules(unittest.TestCase):
    def test_repository_passes(self):
        r = check_repo.Report()
        files = fe_lib.tracked_files()
        check_repo.check_version(r)
        check_repo.check_skills(r)
        check_repo.check_licence(r)
        check_repo.check_copilot(r)
        check_repo.check_workflows(r)
        check_repo.check_hygiene(r, files)
        self.assertEqual(r.errors, [])

    def test_secret_patterns(self):
        hits = [what for rx, what in check_repo.SECRET_PATTERNS if rx.search("token ghp_" + "a" * 36)]
        self.assertEqual(hits, ["GitHub token"])

    def test_utf16_units(self):
        self.assertEqual(fe_lib.utf16_units("a\U0001F600"), 3)


class ReleaseNotes(unittest.TestCase):
    def test_section_of_a_version(self):
        notes = release_notes.section((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), "1.4.0")
        self.assertIn("Innovation Hub journey", notes)
        self.assertNotIn("## 1.3.0", notes)


class ReleaseManifest(unittest.TestCase):
    def test_manifest_1_4_0_is_well_formed(self):
        m = json.loads((ROOT / "releases/1.4.0/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(m["version"], "1.4.0")
        self.assertEqual(len(m["artefacts"]), 4)
        for a in m["artefacts"]:
            self.assertEqual(len(a["sha256"]), 64)

    def test_generated_date_is_normalised(self):
        a = b'{"meta":{"generated":"2026-11-08","x":1}}'
        b = b'{"meta":{"generated":"2027-01-01","x":1}}'
        self.assertEqual(verify_release.normalise(a, "generated-date"), verify_release.normalise(b, "generated-date"))
        self.assertNotEqual(verify_release.normalise(a, None), verify_release.normalise(b, None))

    def test_missing_artefacts_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            m = {"artefacts": [{"name": "x", "build_path": "dist/x.zip", "sha256": "0" * 64}]}
            self.assertEqual(len(verify_release.verify(m, base=Path(tmp))), 1)


if __name__ == "__main__":
    unittest.main()
