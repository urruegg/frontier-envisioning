"""Finite 2.0.0 raster policy permits only the measured Identity inventory."""
from __future__ import annotations

import contextlib
import hashlib
import json
import unittest
from unittest import mock

from tests.unit._util import ROOT, load
from tests.unit import test_demo_raster_1111 as fixtures


CHANGED = {
    "config/agent-identity.schema.json",
    "scripts/identity_lib.py",
    "scripts/validate_identity.py",
}
ADDED = {
    "config/naming-profile.json",
    "config/naming-profile.schema.json",
    "scripts/naming_profile.py",
}
LEGACY_OVERRIDES = {"catalog.html", "scripts/identity_docs.py"}


class SoftwareFactory200Raster(unittest.TestCase):
    @contextlib.contextmanager
    def fixture(self):
        with fixtures.Cowork1111Raster().fixture() as (
            module, helper, root, kit, profile, previous
        ):
            base_path = profile / "manifest.json"
            base = json.loads(base_path.read_bytes())
            record = json.loads(previous.read_bytes())
            record["version"] = "2.0.0"
            measured = dict(record["inputs"])
            for name in sorted(CHANGED):
                old = f"historical {name}\n".encode()
                target = kit / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(old)
                base["inputs"][name] = hashlib.sha256(old).hexdigest()
                new = f"measured 2.0 {name}\n".encode()
                target.write_bytes(new)
                measured[name] = hashlib.sha256(new).hexdigest()
            for name in sorted(ADDED):
                target = kit / name
                target.parent.mkdir(parents=True, exist_ok=True)
                new = f"measured 2.0 {name}\n".encode()
                target.write_bytes(new)
                measured[name] = hashlib.sha256(new).hexdigest()
            base_path.write_text(json.dumps(base), encoding="utf-8")
            record["base_profile_sha256"] = hashlib.sha256(base_path.read_bytes()).hexdigest()
            record["inputs"] = dict(sorted(measured.items()))
            current = root / "tests/fixtures/caldova-raster-2.0.0-inputs.json"
            current.write_bytes((json.dumps(record, indent=2) + "\n").encode("utf-8"))
            with mock.patch.multiple(
                module,
                BASE_PROFILE_SHA256=hashlib.sha256(base_path.read_bytes()).hexdigest(),
                SOFTWARE_FACTORY_INPUT_PROFILE=current.relative_to(root).as_posix(),
                SOFTWARE_FACTORY_INPUT_PROFILE_SHA256=hashlib.sha256(current.read_bytes()).hexdigest(),
                create=True,
            ):
                yield module, helper, root, kit, profile, current

    def test_real_profile_is_exactly_pinned_and_history_stays_finite(self):
        module = load("tools/demo_raster.py")
        self.assertIn("2.0.0", module.PREVIEW_VERSIONS)
        self.assertEqual(module.SUPPORTED_VERSIONS, {"1.4.0", "1.5.0", "1.6.0"})
        base = json.loads((ROOT / "tests/fixtures/caldova-raster-1.4.0/manifest.json").read_bytes())
        self.assertEqual((len(base["inputs"]), len(base["assets"])), (205, 223))
        raw = (ROOT / module.SOFTWARE_FACTORY_INPUT_PROFILE).read_bytes()
        self.assertNotIn(b"\r", raw)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), module.SOFTWARE_FACTORY_INPUT_PROFILE_SHA256)
        record = json.loads(raw)
        self.assertEqual(record["version"], "2.0.0")
        self.assertEqual(record["base_profile_sha256"], module.BASE_PROFILE_SHA256)
        self.assertEqual(set(record["inputs"]), LEGACY_OVERRIDES | CHANGED | ADDED)
        self.assertEqual(len(set(base["inputs"]) | set(record["inputs"])), 208)
        self.assertEqual(raw, (json.dumps(record, indent=2) + "\n").encode("utf-8"))

    def test_named_replay_verifies_all_208_inputs_then_restores_verified_assets(self):
        with self.fixture() as (module, _, root, kit, profile, current):
            before = {p.relative_to(kit): p.read_bytes() for p in kit.rglob("*") if p.is_file()}
            report = module.replay(kit, profile, version="2.0.0")
            self.assertEqual((report["verified_inputs"], report["restored"]), (9, 2))
            self.assertEqual(report["current_input_profile"], {
                "version": "2.0.0",
                "path": current.relative_to(root).as_posix(),
                "sha256": hashlib.sha256(current.read_bytes()).hexdigest(),
                "changed_paths": sorted(LEGACY_OVERRIDES | CHANGED | ADDED),
            })
            self.assertTrue(report["preview"])
            for path, data in before.items():
                self.assertEqual((kit / path).read_bytes(), data)
            for name in ("agents/sample/identity/card.png", "visuals/second.png"):
                self.assertEqual((kit / name).read_bytes(), (profile / "assets" / name).read_bytes())

    def test_measured_inventory_and_assets_refuse_every_mutation_before_png_writes(self):
        for change in (
            "profile", "missing-profile", "malformed-profile", "changed", "added",
            "unrelated", "missing-added", "extra", "extra-png", "asset",
        ):
            with self.subTest(change=change), self.fixture() as (
                module, _, _, kit, profile, current
            ):
                if change == "profile":
                    current.write_bytes(current.read_bytes() + b"\n")
                elif change == "missing-profile":
                    current.unlink()
                elif change == "malformed-profile":
                    current.write_text("{", encoding="utf-8")
                elif change == "asset":
                    (profile / "assets/visuals/second.png").write_bytes(b"tampered")
                elif change == "changed":
                    (kit / "scripts/identity_lib.py").write_bytes(b"unapproved")
                elif change == "added":
                    (kit / "config/naming-profile.json").write_bytes(b"unapproved")
                elif change == "unrelated":
                    (kit / "agents/sample/identity/card.svg").write_bytes(b"changed")
                elif change == "missing-added":
                    (kit / "scripts/naming_profile.py").unlink()
                elif change == "extra":
                    (kit / "unexpected.txt").write_bytes(b"unexpected")
                else:
                    (kit / "unexpected.png").write_bytes(b"unexpected raster")
                with self.assertRaises(module.RasterProfileError):
                    module.replay(kit, profile, version="2.0.0")
                self.assertFalse((kit / "agents/sample/identity/card.png").exists())
                self.assertFalse((kit / "visuals/second.png").exists())

    def test_future_versions_and_unexpected_historical_names_never_inherit_2_0(self):
        with self.fixture() as (module, _, root, kit, profile, _):
            for version in ("2.0.1", "2.1.0"):
                with self.subTest(version=version):
                    with self.assertRaisesRegex(module.RasterProfileError, "not approved"):
                        module.replay(kit, profile, version=version)
                    with self.assertRaisesRegex(
                        module.RasterProfileError, "no authoritative release digest"
                    ):
                        module.verify_release_identity(
                            root / "absent.zip", {"version": version, "preview": True}
                        )


if __name__ == "__main__":
    unittest.main()
