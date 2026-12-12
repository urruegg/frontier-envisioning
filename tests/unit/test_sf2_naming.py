# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""N1 naming profile consumers retain one identity authority."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.unit._util import ROOT, load

IDENTITY = ROOT / "plugin/skills/frontier-agent-identity"
BLUEPRINT = ROOT / "plugin/skills/frontier-blueprint/examples/caldova-blueprint.json"
BRAND = ROOT / "tests/fixtures/caldova-brand.json"
PROFILE = IDENTITY / "kit/config/naming-profile.json"
IDENTITY_ORIGINALS = ROOT / "tests/fixtures/cowork-identity-originals.json"


def historical_unbound_script(relative: str) -> bytes:
    source = (IDENTITY / relative).read_bytes()
    if relative == "kit/scripts/identity_lib.py":
        import_line = b"import naming_profile as NP\n"
        profile_validator = (
            b"\n"
            b"def validate_config_profile(cfg: dict, root: Path = ROOT) -> dict:\n"
            b'    """Validate a selected profile binding; unbound legacy identity inputs remain historical."""\n'
            b'    if "naming_profile" not in cfg:\n'
            b"        return cfg\n"
            b'    path = root / "config" / "naming-profile.json"\n'
            b"    if not path.is_file():\n"
            b'        raise ValueError("naming profile binding selected but bundled profile is missing")\n'
            b"    profile = NP.load_profile(path)\n"
            b"    return NP.validate_identity_config(cfg, profile)\n"
            b"\n"
        )
        if source.count(import_line) != 1 or source.count(profile_validator) != 1:
            raise AssertionError("identity profile delta no longer has the approved shape")
        return source.replace(import_line, b"", 1).replace(profile_validator, b"", 1)
    if relative == "kit/scripts/validate_identity.py":
        profile_check = (
            b"    try:\n"
            b"        L.validate_config_profile(cfg, root)\n"
            b"    except ValueError as exc:\n"
            b'        errors.append(f"N0 {exc}")\n'
        )
        if source.count(profile_check) != 1:
            raise AssertionError("identity validator profile delta no longer has the approved shape")
        return source.replace(profile_check, b"", 1)
    raise AssertionError(f"unexpected historical identity script: {relative}")


class Sf2Naming(unittest.TestCase):
    def setUp(self):
        if PROFILE.is_file():
            self.naming = load("plugin/skills/frontier-agent-identity/kit/scripts/naming_profile.py",
                               "sf2_naming_profile")
            self.profile = json.loads(PROFILE.read_text(encoding="utf-8"))

    def seed(self, *extra, profile=None):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        out = Path(directory.name) / "config"
        command = [
            sys.executable,
            "-B",
            str(IDENTITY / "scripts/seed_identity.py"),
            "--blueprint",
            str(BLUEPRINT),
            "--brand",
            str(BRAND),
            "--out-dir",
            str(out),
            "--date",
            "2026-10-30",
        ]
        if profile is not None:
            command += ["--naming-profile", str(profile)]
        result = subprocess.run(
            command + list(extra),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=120,
        )
        return result, out

    def test_seed_uses_the_bundled_profile_instead_of_independent_settings(self):
        result, out = self.seed()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        cfg = json.loads((out / "agent-identity.json").read_text(encoding="utf-8"))
        self.assertEqual(
            cfg.get("naming_profile"),
            {"profile_id": "frontier-software-factory", "revision": 1},
        )
        self.assertEqual(
            [(row["name"], row["postfix"], row.get("production", False))
             for row in cfg["environments"]],
            [("DEV", "DEV", False), ("TEST", "TEST", False), ("PROD", "", True)],
        )

    def test_bundled_profile_freezes_the_approved_c0_values(self):
        self.assertTrue(PROFILE.is_file(), "bundled C0 naming profile is missing")
        self.assertEqual(
            self.profile,
            {
                "schema": "frontier-naming-profile/1.0",
                "profile_id": "frontier-software-factory",
                "revision": 1,
                "profile_language": "en",
                "display_name_terms": {
                    "domain": "Domain",
                    "subsystem": "Subsystem",
                    "tech_stack": "Tech Stack",
                    "feature": "Feature",
                    "work_package": "Work Package",
                    "requirements_package": "Requirements Package",
                    "capability_baseline": "Capability Baseline",
                    "coding_agent": "Coding Agent",
                    "checker": "Checker",
                },
                "phases": [
                    {"id": "triage", "label": "Triage"},
                    {"id": "specification", "label": "Specification"},
                    {"id": "gate-spec", "label": "Gate Spec"},
                    {"id": "planning", "label": "Planning"},
                    {"id": "test-design", "label": "Test Design"},
                    {"id": "implementation", "label": "Implementation"},
                    {"id": "review", "label": "Review"},
                    {"id": "integration", "label": "Integration"},
                    {"id": "sit", "label": "SIT"},
                    {"id": "acceptance", "label": "Acceptance"},
                    {"id": "gate-go-live", "label": "Gate Go-Live"},
                    {"id": "release", "label": "Release"},
                    {"id": "operate-learn", "label": "Operate & Learn"},
                ],
                "roles": [
                    {"id": "coding-agent", "label": "Coding Agent", "kind": "coding-agent"},
                    {"id": "checker", "label": "Checker", "kind": "checker"},
                    {"id": "persona", "label": "Persona", "kind": "persona"},
                    {"id": "human-decision", "label": "Human decision", "kind": "human-decision"},
                ],
                "environments": [
                    {"name": "DEV", "postfix": "DEV", "production": False},
                    {"name": "TEST", "postfix": "TEST", "production": False},
                    {"name": "PROD", "postfix": "PROD", "production": True},
                ],
                "terminology": [
                    {
                        "preferred": "Software Factory",
                        "avoid": ["Agent Factory", "factory floor", "production line", "assembly line"],
                        "applies_to": "generated-text",
                    },
                ],
            },
        )

    def test_profile_api_generates_and_checks_identity_settings(self):
        expected = self.naming.identity_settings(self.profile)
        result, out = self.seed()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        cfg = json.loads((out / "agent-identity.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["naming_profile"], expected["naming_profile"])
        self.assertEqual(cfg["naming"]["displayNameTerms"], expected["naming"]["displayNameTerms"])
        self.assertEqual(
            [(row["name"], row["postfix"], row.get("production", False))
             for row in cfg["environments"]],
            [(row["name"], row["postfix"], row.get("production", False))
             for row in expected["environments"]],
        )
        checked = self.naming.validate_identity_config(cfg, self.profile)
        self.assertIs(checked, cfg)
        cfg["environments"][0]["name"] = "OTHER"
        with self.assertRaisesRegex(ValueError, "profile"):
            self.naming.validate_identity_config(cfg, self.profile)

    def test_seed_explicit_envs_agree_but_prefix_remains_independent(self):
        accepted, out = self.seed("--envs", "DEV,TEST,PROD", "--prefix", "other")
        self.assertEqual(accepted.returncode, 0, accepted.stdout + accepted.stderr)
        self.assertTrue((out / "agent-identity.json").is_file())
        cfg = json.loads((out / "agent-identity.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["naming"]["publisherPrefix"], "other")
        rejected, _ = self.seed("--envs", "DEV,PROD")
        self.assertEqual(rejected.returncode, 1)
        self.assertIn("naming profile environment conflict", rejected.stdout + rejected.stderr)
        invalid, _ = self.seed("--prefix", "x")
        self.assertEqual(invalid.returncode, 1)
        self.assertIn("publisher prefix", invalid.stdout + invalid.stderr)

    def test_seed_accepts_explicit_bundled_profile_path(self):
        accepted, out = self.seed(profile=PROFILE)
        self.assertEqual(accepted.returncode, 0, accepted.stdout + accepted.stderr)
        cfg = json.loads((out / "agent-identity.json").read_text(encoding="utf-8"))
        self.assertEqual(
            cfg["naming_profile"],
            {"profile_id": "frontier-software-factory", "revision": 1},
        )

    def test_profile_cli_validates_real_file(self):
        result = subprocess.run(
            [sys.executable, "-B", str(IDENTITY / "kit/scripts/naming_profile.py"),
             "--profile", str(PROFILE)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        summary = json.loads(result.stdout)
        self.assertEqual(summary["schema"], "frontier-naming-profile/1.0")
        self.assertEqual(summary["phases"], 13)

    def test_profile_rejects_extra_fields_and_wrong_phase_order(self):
        with self.subTest("extra"):
            extra = json.loads(json.dumps(self.profile))
            extra["independent_authority"] = True
            with self.assertRaisesRegex(ValueError, "profile"):
                self.naming.validate_profile(extra)
        with self.subTest("phase-order"):
            reordered = json.loads(json.dumps(self.profile))
            reordered["phases"][0], reordered["phases"][1] = (
                reordered["phases"][1],
                reordered["phases"][0],
            )
            with self.assertRaisesRegex(ValueError, "profile"):
                self.naming.validate_profile(reordered)

    def test_schema_matches_runtime_canonical_constraints(self):
        schema = json.loads(
            (IDENTITY / "kit/config/naming-profile.schema.json").read_text(encoding="utf-8"),
        )
        phase_schema = schema["properties"]["phases"]
        self.assertEqual(len(phase_schema["prefixItems"]), 13)
        self.assertEqual(
            [(entry["properties"]["id"]["const"], entry["properties"]["label"]["const"])
             for entry in phase_schema["prefixItems"]],
            [(entry["id"], entry["label"]) for entry in self.profile["phases"]],
        )
        environments = schema["properties"]["environments"]
        self.assertTrue(environments["minItems"] == 3)
        self.assertEqual(
            environments["prefixItems"][-1],
            {
                "type": "object",
                "additionalProperties": False,
                "required": ["name", "postfix", "production"],
                "properties": {
                    "name": {"const": "PROD"},
                    "postfix": {"const": "PROD"},
                    "production": {"const": True},
                },
            },
        )
        self.assertEqual(
            [entry["properties"]["kind"]["const"]
             for entry in schema["properties"]["roles"]["prefixItems"]],
            ["coding-agent", "checker", "persona", "human-decision"],
        )
        self.assertEqual(
            schema["properties"]["terminology"]["prefixItems"][0]["properties"]["applies_to"]["const"],
            "generated-text",
        )

    def test_runtime_rejects_non_prod_profile_without_final_prod(self):
        malformed = json.loads(json.dumps(self.profile))
        malformed["environments"][-1]["name"] = "LIVE"
        with self.assertRaisesRegex(ValueError, "PROD"):
            self.naming.validate_profile(malformed)

    def test_legacy_unbound_kit_does_not_require_new_profile_library(self):
        with tempfile.TemporaryDirectory() as directory:
            kit = Path(directory) / "legacy-kit"
            shutil.copytree(IDENTITY / "kit", kit)
            (kit / "config/naming-profile.json").unlink()
            (kit / "config/naming-profile.schema.json").unlink()
            (kit / "scripts/naming_profile.py").unlink()
            expected_hashes = json.loads(IDENTITY_ORIGINALS.read_bytes())["unchanged"]
            for relative in ("kit/scripts/identity_lib.py", "kit/scripts/validate_identity.py"):
                historical = historical_unbound_script(relative)
                self.assertEqual(hashlib.sha256(historical).hexdigest(), expected_hashes[relative])
                (kit / relative.removeprefix("kit/")).write_bytes(historical)
            (kit / "config/agent-identity.json").write_bytes(
                (IDENTITY / "examples/caldova-agent-identity.json").read_bytes(),
            )
            (kit / "config/palette.json").write_bytes(
                (IDENTITY / "examples/caldova-palette.json").read_bytes(),
            )
            result = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(IDENTITY / "scripts/apply_identity.py"),
                    "--blueprint",
                    str(BLUEPRINT),
                    "--kit",
                    str(kit),
                    "--out",
                    str(Path(directory) / "blueprint.json"),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_make_kit_preserves_explicit_selected_profile_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            custom_profile = json.loads(json.dumps(self.profile))
            custom_profile["profile_id"] = "caldova-software-factory"
            custom_profile["revision"] = 2
            selected = root / "selected-profile.json"
            selected.write_text(json.dumps(custom_profile, indent=4) + "\n", encoding="utf-8")
            result, config_dir = self.seed(profile=selected)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            out = root / "identity-kit"
            made = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(IDENTITY / "scripts/make_kit.py"),
                    "--config",
                    str(config_dir / "agent-identity.json"),
                    "--palette",
                    str(config_dir / "palette.json"),
                    "--naming-profile",
                    str(selected),
                    "--out",
                    str(out),
                    "--no-png",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=120,
            )
            self.assertEqual(made.returncode, 0, made.stdout + made.stderr)
            self.assertEqual(
                (out / "config/naming-profile.json").read_bytes(),
                selected.read_bytes(),
            )
            generated = json.loads((out / "config/agent-identity.json").read_text(encoding="utf-8"))
            self.assertEqual(
                generated["naming_profile"],
                {"profile_id": "caldova-software-factory", "revision": 2},
            )

    def test_make_kit_refuses_config_profile_binding_conflict_cleanly(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            result, config_dir = self.seed()
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            different = json.loads(json.dumps(self.profile))
            different["profile_id"] = "different-profile"
            selected = root / "different-profile.json"
            selected.write_text(json.dumps(different, indent=2) + "\n", encoding="utf-8")
            made = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(IDENTITY / "scripts/make_kit.py"),
                    "--config",
                    str(config_dir / "agent-identity.json"),
                    "--palette",
                    str(config_dir / "palette.json"),
                    "--naming-profile",
                    str(selected),
                    "--out",
                    str(root / "identity-kit"),
                    "--no-png",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            self.assertEqual(made.returncode, 1)
            self.assertIn("naming profile binding conflict", made.stderr)
            self.assertNotIn("Traceback", made.stderr)
            self.assertFalse((root / "identity-kit").exists())

    def test_apply_and_validate_refuse_profile_conflicts(self):
        with tempfile.TemporaryDirectory() as directory:
            kit = Path(directory) / "identity-kit"
            shutil.copytree(IDENTITY / "kit", kit)
            config = json.loads((IDENTITY / "examples/caldova-agent-identity.json").read_text(encoding="utf-8"))
            settings = self.naming.identity_settings(self.profile)
            config["naming_profile"] = settings["naming_profile"]
            config["naming"]["displayNameTerms"] = settings["naming"]["displayNameTerms"]
            config["environments"] = settings["environments"]
            for env in config["environments"]:
                if not env.get("production"):
                    env["shortPrefix"] = env["name"] + " · "
                    env["fullBanner"] = env["name"] + " build - not for production use."
            (kit / "config/agent-identity.json").write_text(
                json.dumps(config, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            (kit / "config/palette.json").write_bytes(
                (IDENTITY / "examples/caldova-palette.json").read_bytes(),
            )
            (kit / "config/agent-identity.json").write_text(
                json.dumps(config, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            config["environments"][0]["postfix"] = "WRONG"
            (kit / "config/agent-identity.json").write_text(
                json.dumps(config, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            apply = load("plugin/skills/frontier-agent-identity/scripts/apply_identity.py",
                         "sf2_apply_identity")
            blueprint = json.loads(BLUEPRINT.read_text(encoding="utf-8"))
            with self.assertRaisesRegex(ValueError, "profile"):
                apply.build_identity(blueprint, kit)
            validate = load("plugin/skills/frontier-agent-identity/kit/scripts/validate_identity.py",
                            "sf2_validate_identity")
            report = validate.validate(kit, skip_files=True)
            self.assertFalse(report["ok"])
            self.assertTrue(any("profile" in error for error in report["errors"]))


if __name__ == "__main__":
    unittest.main()
