"""The plugin's end-to-end self-test (slow: about a minute)."""
from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.unit._util import ROOT, load


class PluginSelfTest(unittest.TestCase):
    def test_extracted_ux_checks_execute_without_repository_imports_or_source_mutation(self):
        selftest = load("tools/selftest.py", "selftest_ux")
        exercise = getattr(selftest, "user_experience_checks", None)
        self.assertTrue(callable(exercise), "Extracted UX CLI self-test is not implemented")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            package = root / "package"
            for name in ("frontier-blueprint", "frontier-user-experience"):
                shutil.copytree(ROOT / "plugin/skills" / name, package / "skills" / name)
            before = {p.relative_to(package): p.read_bytes() for p in package.rglob("*") if p.is_file()}
            work = root / "work"
            work.mkdir()
            results = []
            exercise(package, work, lambda name, ok, detail="": results.append((name, ok, detail)))
            self.assertTrue(results)
            self.assertTrue(all(ok for _, ok, _ in results), results)
            html = (work / "user-experience/showcase.html").read_text(encoding="utf-8")
            data = json.loads(re.search(r'<script[^>]+id="bp-data"[^>]*>(.*?)</script>', html, re.S)[1])
            self.assertEqual(data["user_experience"]["schema"], "frontier-user-experience/1.0")
            self.assertEqual({row["surface"] for row in data["user_experience"]["surface_recommendations"]
                              if row["decision"] == "selected"},
                             {"m365-copilot", "teams", "react-control-plane", "ios-native"})
            self.assertEqual({p.relative_to(package): p.read_bytes() for p in package.rglob("*") if p.is_file()}, before)

    def test_all_checks_pass(self):
        selftest = load("tools/selftest.py", "selftest_p")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = selftest.main()
        self.assertEqual(code, 0, buf.getvalue()[-2000:])
        self.assertIn("ALL PASSED", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
