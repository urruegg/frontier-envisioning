"""Only named 1.11.1 may reuse fully verified historical rasters."""
import contextlib
import hashlib
import json
import unittest

from tests.unit._util import ROOT, load
from tests.unit import test_demo_raster_1101 as fixtures


class Cowork1111Raster(unittest.TestCase):
    @contextlib.contextmanager
    def fixture(self):
        with fixtures.Patch1101Raster().fixture() as (module, helper, root, kit, profile, previous):
            record = json.loads(previous.read_bytes())
            record["version"] = "1.11.1"
            current = root / "tests/fixtures/caldova-raster-1.11.1-inputs.json"
            current.write_bytes((json.dumps(record, indent=2) + "\n").encode("utf-8"))
            module.COWORK_INPUT_PROFILE = current.relative_to(root).as_posix()
            module.COWORK_INPUT_PROFILE_SHA256 = hashlib.sha256(current.read_bytes()).hexdigest()
            yield module, helper, root, kit, profile, current

    def test_named_1111_replay_and_present_release_authority(self):
        with self.fixture() as (module, helper, root, kit, profile, current):
            before = {p.relative_to(kit): p.read_bytes() for p in kit.rglob("*") if p.is_file()}
            try:
                report = module.replay(kit, profile, version="1.11.1")
            except module.RasterProfileError as exc:
                self.fail(f"named 1.11.1 replay rejected: {exc}")
            self.assertTrue(report["preview"])
            self.assertEqual(report["reference_version"], "1.6.0")
            self.assertEqual(report["current_input_profile"], {
                "version": "1.11.1", "path": current.relative_to(root).as_posix(),
                "sha256": hashlib.sha256(current.read_bytes()).hexdigest(),
                "changed_paths": ["catalog.html", "scripts/identity_docs.py"],
            })
            self.assertEqual((report["verified_inputs"], report["restored"]), (3, 2))
            for path, raw in before.items():
                self.assertEqual((kit / path).read_bytes(), raw)
            for name in ("agents/sample/identity/card.png", "visuals/second.png"):
                self.assertEqual((kit / name).read_bytes(), (profile / "assets" / name).read_bytes())
            self.assertIsNone(report["expected_release_identity_sha256"])
            final = root / "identity.zip"
            final.write_bytes(b"synthetic candidate")
            module.verify_release_identity(final, report)
            digest = hashlib.sha256(final.read_bytes()).hexdigest()
            helper.release_record(root, "1.11.1", digest)
            report = module.replay(kit, profile, version="1.11.1")
            self.assertFalse(report["preview"])
            self.assertEqual(report["expected_release_identity_sha256"], digest)
            module.verify_release_identity(final, report)
            final.write_bytes(b"changed")
            with self.assertRaisesRegex(module.RasterProfileError, "finished identity archive"):
                module.verify_release_identity(final, report)

    def test_tampered_profile_inputs_assets_and_extra_file_block_before_png_writes(self):
        for change in ("profile", "missing-profile", "input", "script-input", "unrelated-input", "asset",
                       "extra", "missing-input", "extra-png"):
            with self.subTest(change=change), self.fixture() as (module, _, _, kit, profile, current):
                self.assertIn("1.11.1", module.PREVIEW_VERSIONS, "named Cowork support missing")
                if change == "profile":
                    current.write_bytes(current.read_bytes() + b"\n")
                elif change == "missing-profile":
                    current.unlink()
                elif change == "input":
                    (kit / "catalog.html").write_bytes(b"changed input")
                elif change == "script-input":
                    (kit / "scripts/identity_docs.py").write_bytes(b"unapproved history script")
                elif change == "unrelated-input":
                    (kit / "agents/sample/identity/card.svg").write_bytes(b"changed input")
                elif change == "asset":
                    (profile / "assets/visuals/second.png").write_bytes(b"bad PNG")
                elif change == "extra":
                    (kit / "extra.txt").write_bytes(b"extra")
                elif change == "missing-input":
                    (kit / "catalog.html").unlink()
                else:
                    (kit / "unexpected.png").write_bytes(b"extra PNG")
                reason = ("inventory" if change in ("extra", "missing-input", "extra-png") else
                          "asset" if change == "asset" else "input")
                with self.assertRaisesRegex(module.RasterProfileError, reason):
                    module.replay(kit, profile, version="1.11.1")
                self.assertFalse((kit / "agents/sample/identity/card.png").exists())
                self.assertFalse((kit / "visuals/second.png").exists())

    def test_malformed_present_release_never_falls_back_to_preview(self):
        for record in ("{", "[]", "{}", '{"artefacts":[]}',
                       '{"artefacts":[{"name":"Caldova - agent identity package v1.0.zip","sha256":"bad"}]}'):
            with self.subTest(record=record), self.fixture() as (module, helper, root, kit, profile, _):
                self.assertIn("1.11.1", module.PREVIEW_VERSIONS, "named Cowork support missing")
                release = helper.release_record(root, "1.11.1", "0" * 64)
                release.write_bytes(record.encode("utf-8"))
                with self.assertRaisesRegex(module.RasterProfileError, "release record"):
                    module.replay(kit, profile, version="1.11.1")
                self.assertFalse((kit / "agents/sample/identity/card.png").exists())
                self.assertFalse((kit / "visuals/second.png").exists())

    def test_future_versions_cannot_inherit_replay_or_archive_exemption(self):
        for version in ("1.11.2", "1.12.0"):
            with self.subTest(version=version), self.fixture() as (module, _, root, kit, profile, _):
                with self.assertRaisesRegex(module.RasterProfileError, "not approved"):
                    module.replay(kit, profile, version=version)
                with self.assertRaisesRegex(module.RasterProfileError, "no authoritative release digest"):
                    module.verify_release_identity(root / "absent.zip", {"version": version, "preview": True})
                self.assertFalse((kit / "agents/sample/identity/card.png").exists())
                self.assertFalse((kit / "visuals/second.png").exists())

    def test_real_profile_pins_only_measured_script_delta_and_preserves_205_223(self):
        module = load("tools/demo_raster.py")
        self.assertIn("1.11.1", module.PREVIEW_VERSIONS)
        self.assertEqual(module.SUPPORTED_VERSIONS, {"1.4.0", "1.5.0", "1.6.0"})
        data = (ROOT / module.COWORK_INPUT_PROFILE).read_bytes()
        self.assertNotIn(b"\r", data)
        previous_bytes = (ROOT / module.FACTORY_INPUT_PROFILE).read_bytes()
        historical_pin = "1d121105e337321c1fca7f7ee912a8214eaeb07db121f2feb1019742492dff22"
        self.assertEqual(hashlib.sha256(previous_bytes).hexdigest(), historical_pin)
        self.assertEqual(module.FACTORY_INPUT_PROFILE_SHA256, historical_pin)
        previous = json.loads(previous_bytes)
        self.assertEqual(previous_bytes, (json.dumps(previous, indent=2) + "\n").encode("utf-8"))
        self.assertEqual(previous["inputs"]["scripts/identity_docs.py"],
                         "0add18be32170798c79f2b982c9073bb21ae4b4e1a38562a9cd5d576d62ae959")
        expected = dict(previous, version="1.11.1", inputs={
            "catalog.html": "5eb2902c5ec2e03c3c2d33a883a375347afd3913e89527fb4c22723d9672d63c",
            "scripts/identity_docs.py": "0a1bbd6db47b537d182357463200a753bed8fc51881bd0790f76ad1072ab9429",
        })
        self.assertEqual(json.loads(data), expected)
        self.assertEqual([name for name in previous["inputs"]
                          if previous["inputs"][name] != expected["inputs"][name]],
                         ["scripts/identity_docs.py"])
        measured_pin = "a473e02b8cabd2241629d566837fd224dc9f2c4bce57f79b070931d530a9f443"
        self.assertEqual(hashlib.sha256(data).hexdigest(), measured_pin)
        self.assertEqual(module.COWORK_INPUT_PROFILE_SHA256, measured_pin)
        self.assertEqual(data, (json.dumps(json.loads(data), indent=2) + "\n").encode("utf-8"))
        base_bytes = (module.PROFILE / "manifest.json").read_bytes()
        base_pin = "46d37eef1a55f8655c4d09447b6335e39ec3b356621186339404c813ecfa5d15"
        self.assertEqual(hashlib.sha256(base_bytes).hexdigest(), base_pin)
        self.assertEqual(module.BASE_PROFILE_SHA256, base_pin)
        base = json.loads(base_bytes)
        self.assertEqual((len(base["inputs"]), len(base["assets"])), (205, 223))
        self.assertEqual(set(previous["inputs"]), {"catalog.html", "scripts/identity_docs.py"})
        self.assertEqual(set(expected["inputs"]), set(previous["inputs"]))
