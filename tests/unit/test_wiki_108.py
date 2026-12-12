# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Repository wiki topology, metadata, navigation and current skill contracts."""
import re
import unittest

from tests.unit._util import ROOT, load

NAMES = (
    "frontier-envisioning", "frontier-context-discovery", "frontier-blueprint",
    "frontier-solution-design", "frontier-agent-identity", "frontier-value-case",
    "frontier-process", "frontier-software-factory", "frontier-user-experience",
    "frontier-workspace",
)
GUIDES = (
    "overview", "installation", "method", "architecture-data",
    "ux-identity", "engineering", "troubleshooting",
)
LEGACY = "skills/frontier-agent-factory.md"


class Wiki108(unittest.TestCase):
    def test_pages_metadata_navigation_and_skill_contracts(self):
        checker = load("tools/check_docs.py")
        wiki = ROOT / "docs/wiki"
        expected = {"README.md", "skills/README.md", LEGACY}
        expected |= {name + ".md" for name in GUIDES}
        expected |= {"skills/" + name + ".md" for name in NAMES}
        actual = {path.relative_to(wiki).as_posix() for path in wiki.rglob("*.md")}
        self.assertEqual(actual, expected)
        for relative in sorted(expected):
            path = wiki / relative
            text = path.read_text(encoding="utf-8")
            with self.subTest(page=relative):
                self.assertEqual(checker.metadata_errors(text), [])
                self.assertEqual(checker.link_errors(ROOT, path, text), [])
                self.assertNotIn("docs/analysis", text)
                self.assertNotIn("../../../analysis/", text)
                if relative.startswith("skills/frontier-") and relative != LEGACY:
                    for heading in (
                        "Purpose and routing", "Inputs", "Steps and commands",
                        "Outputs", "Caldova example", "Review and failures", "Limits",
                    ):
                        self.assertIn("## " + heading, text)
                    name = path.stem
                    source = ROOT / "plugin/skills" / name / "SKILL.md"
                    self.assertNotEqual(text, source.read_text(encoding="utf-8"))
                    self.assertIn(f"../../../plugin/skills/{name}/SKILL.md", text)
                    self.assertIn("Caldova", text)
                    self.assertIn("../../brandkit/README.md", text)
                for script in re.findall(r"(?:plugin/skills/|tools/)[\w./-]+\.py", text):
                    self.assertTrue((ROOT / script).is_file(), script)
        catalogue = (wiki / "skills/README.md").read_text(encoding="utf-8")
        self.assertIn("| Date | 2026-12-12 |", catalogue)
        self.assertIn("Published 1.13.0 historical inventory", catalogue)
        self.assertIn("Current 2.0.0 source inventory", catalogue)
        self.assertIn("`frontier-agent-factory`", catalogue)
        self.assertIn("`frontier-software-factory`", catalogue)
        readme = (wiki / "README.md").read_text(encoding="utf-8")
        self.assertIn("20 Markdown pages", readme)
        self.assertIn("eleven skill pages", readme)
        for name in NAMES:
            self.assertIn(f"({name}.md)", catalogue)
        self.assertNotIn("(frontier-finops.md)", catalogue)
        legacy = (wiki / LEGACY).read_text(encoding="utf-8")
        self.assertIn("historical compatibility pointer", legacy)
        self.assertIn("frontier-software-factory.md", legacy)
        for entry in (ROOT / "README.md", ROOT / "docs/README.md"):
            self.assertIn("wiki/README.md", entry.read_text(encoding="utf-8"))
