"""Named UX1 replay must verify every input before restoring historical pixels."""
import contextlib
import hashlib
import json
import unittest

from tests.unit import test_demo_raster_1111 as fixtures


class UserExperience1120Raster(unittest.TestCase):
    version = "1.12.0"
    profile_field = "UX_INPUT_PROFILE"

    @contextlib.contextmanager
    def fixture(self):
        with fixtures.Cowork1111Raster().fixture() as (module, helper, root, kit, profile, previous):
            record = json.loads(previous.read_bytes())
            record["version"] = self.version
            current = root / f"tests/fixtures/caldova-raster-{self.version}-inputs.json"
            current.write_bytes((json.dumps(record, indent=2) + "\n").encode("utf-8"))
            setattr(module, self.profile_field, current.relative_to(root).as_posix())
            setattr(module, self.profile_field + "_SHA256", hashlib.sha256(current.read_bytes()).hexdigest())
            yield module, helper, root, kit, profile, current

    def test_named_ux_replay_preserves_generated_inputs_and_restores_verified_assets(self):
        with self.fixture() as (module, _, root, kit, profile, current):
            before = {p.relative_to(kit): p.read_bytes() for p in kit.rglob("*") if p.is_file()}
            try:
                report = module.replay(kit, profile, version=self.version)
            except module.RasterProfileError as error:
                self.fail(f"named UX1 profile refused: {error}")
            self.assertEqual((report["verified_inputs"], report["restored"]), (3, 2))
            self.assertEqual(report["current_input_profile"], {
                "version": self.version, "path": current.relative_to(root).as_posix(),
                "sha256": hashlib.sha256(current.read_bytes()).hexdigest(),
                "changed_paths": ["catalog.html", "scripts/identity_docs.py"],
            })
            self.assertEqual(report["reference_version"], "1.6.0")
            for path, data in before.items():
                self.assertEqual((kit / path).read_bytes(), data)
            for name in ("agents/sample/identity/card.png", "visuals/second.png"):
                self.assertEqual((kit / name).read_bytes(), (profile / "assets" / name).read_bytes())
            self.assertTrue(report["preview"])
            self.assertFalse((root / "releases" / self.version).exists())

    def test_bad_ux_input_profile_asset_or_inventory_prevents_all_png_writes(self):
        for change in ("profile", "catalog", "script", "unrelated", "asset", "extra"):
            with self.subTest(change=change), self.fixture() as (module, _, _, kit, profile, current):
                if change == "profile":
                    current.write_bytes(current.read_bytes() + b"\n")
                elif change == "asset":
                    (profile / "assets/visuals/second.png").write_bytes(b"tampered")
                else:
                    name = {
                        "catalog": "catalog.html", "script": "scripts/identity_docs.py",
                        "unrelated": "agents/sample/identity/card.svg", "extra": "unexpected.txt",
                    }[change]
                    (kit / name).write_bytes(b"tampered")
                with self.assertRaises(module.RasterProfileError):
                    module.replay(kit, profile, version=self.version)
                self.assertFalse((kit / "agents/sample/identity/card.png").exists())
                self.assertFalse((kit / "visuals/second.png").exists())

    def test_present_ux_release_authority_and_future_versions_are_not_bypassed(self):
        with self.fixture() as (module, helper, root, kit, profile, _):
            try:
                report = module.replay(kit, profile, version=self.version)
            except module.RasterProfileError as error:
                self.fail(f"named UX1 profile refused: {error}")
            archive = root / "identity.zip"
            archive.write_bytes(b"synthetic candidate")
            helper.release_record(root, self.version, hashlib.sha256(archive.read_bytes()).hexdigest())
            report = module.replay(kit, profile, version=self.version)
            self.assertFalse(report["preview"])
            module.verify_release_identity(archive, report)
            archive.write_bytes(b"changed")
            with self.assertRaisesRegex(module.RasterProfileError, "finished identity archive"):
                module.verify_release_identity(archive, report)
            for version in ("1.12.2", "1.13.0"):
                with self.subTest(version=version):
                    with self.assertRaisesRegex(module.RasterProfileError, "not approved"):
                        module.replay(kit, profile, version=version)
                    with self.assertRaisesRegex(module.RasterProfileError, "no authoritative release digest"):
                        module.verify_release_identity(archive, {"version": version, "preview": True})


class UserExperience1121Raster(UserExperience1120Raster):
    version = "1.12.1"
    profile_field = "UX_GA_INPUT_PROFILE"
