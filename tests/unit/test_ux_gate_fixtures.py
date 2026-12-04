"""UX gate fixtures use fresh explicit data and the real hashed site route."""
import contextlib
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from tests.unit._util import load


class UserExperienceGateFixtures(unittest.TestCase):
    def test_prepare_uses_fresh_explicit_ux_destinations_without_financial_flags(self):
        module = load("tools/dev.py")
        prepare = getattr(module, "prepare_user_experience_fixture", None)
        self.assertTrue(callable(prepare), "UX fixture preparation is not implemented")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            outputs = []

            def tool(name, arguments):
                self.assertEqual(name, "build_demo")
                output = Path(arguments[arguments.index("--out") + 1])
                self.assertFalse(output.exists())
                self.assertTrue(output.is_relative_to(root))
                self.assertEqual(
                    Path(arguments[arguments.index("--user-experience") + 1]),
                    module.SKILLS / "frontier-user-experience/examples/caldova-user-experience.json",
                )
                self.assertNotIn("--acknowledge-finops-preview", arguments)
                self.assertNotIn("--with-finops-preview", arguments)
                outputs.append(output)
                return 0

            with mock.patch.object(module, "BUILD", root), mock.patch.object(module, "tool", side_effect=tool):
                self.assertEqual(prepare(), outputs[-1])
                self.assertEqual(prepare(), outputs[-1])
            self.assertNotEqual(*outputs)

    def test_dom_and_browser_runners_receive_the_built_ux_path(self):
        module = load("tools/dev.py")
        for runner in ("cmd_dom", "cmd_e2e"):
            with self.subTest(runner=runner), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                core = root / "core"
                core.mkdir()
                (core / module.DEMO_HTML_NAME).write_text("<p>fixture</p>", encoding="utf-8")
                ux = root / "ux"
                with contextlib.ExitStack() as stack:
                    stack.enter_context(mock.patch.object(module, "DEMO_DIR", core))
                    stack.enter_context(mock.patch.object(module, "BUILD", root / "build"))
                    stack.enter_context(mock.patch.object(module, "which", return_value="node"))
                    stack.enter_context(mock.patch.object(module, "node_modules", return_value=True))
                    stack.enter_context(mock.patch.object(module, "prepare_preview_fixture", return_value=root / "preview"))
                    stack.enter_context(mock.patch.object(module, "prepare_baseline_fixture", return_value=root / "baseline"))
                    prepare = stack.enter_context(mock.patch.object(
                        module, "prepare_user_experience_fixture", return_value=ux, create=True))
                    tool = stack.enter_context(mock.patch.object(module, "tool", return_value=0))
                    run = stack.enter_context(mock.patch.object(module, "run", return_value=0))
                    getattr(module, runner)()
                    prepare.assert_called_once_with()
                    self.assertEqual(run.call_args.kwargs["env"]["BLUEPRINT_UX_HTML"],
                                     str(ux / module.DEMO_HTML_NAME))
                    if runner == "cmd_e2e":
                        arguments = tool.call_args.args[1]
                        self.assertEqual(tool.call_args.args[0], "build_site")
                        self.assertEqual(arguments[arguments.index("--ux-demo") + 1], str(ux))


if __name__ == "__main__":
    unittest.main()
