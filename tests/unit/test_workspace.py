# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Offline Workspace contract and actual isolated CLI evidence."""
import contextlib
import copy
import datetime as dt
import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from tests.unit._util import ROOT, load

SCRIPTS = ROOT / "plugin/skills/frontier-workspace/scripts"


def examples():
    folder = SCRIPTS.parent / "examples"
    return tuple(json.loads((folder / name).read_bytes())
                 for name in ("caldova-listing.json", "caldova-engagement.json"))


class WorkspaceFixture:
    def setUp(self):
        self.assertTrue((SCRIPTS / "workspace_lib.py").is_file(),
                        "Workspace contract library is not implemented")
        spec = importlib.util.spec_from_file_location(
            "workspace_contract_under_test", SCRIPTS / "workspace_lib.py")
        self.lib = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = self.lib
        spec.loader.exec_module(self.lib)
        self.listing, self.record = examples()

    def request(self, listing=None, record=None, url=None):
        listing = self.listing if listing is None else listing
        record = self.record if record is None else record
        return self.lib.Request(
            identity=copy.deepcopy(listing["identity"]), as_of=dt.date(2026, 12, 5),
            max_age_days=0,
            expected_listing_sha256=self.lib.sha256(self.lib.json_bytes(listing)),
            expected_record_sha256=self.lib.sha256(self.lib.json_bytes(record)),
            workspace_url=url,
            engine_room=self.lib.read_engine_reference(record, listing["identity"]),
        )


class WorkspaceContract(WorkspaceFixture, unittest.TestCase):
    def test_known_area_conflict_is_not_downgraded_to_unknown(self):
        listing = copy.deepcopy(self.listing)
        listing["pagination"].update(state="partial", pages_expected=None,
                                     next_token="opaque-next")
        listing["items"] = [dict(self.listing["items"][2], kind="file")]
        checked = self.lib.check_snapshot(
            self.lib.normalise_listing(listing), self.record, self.request(listing))
        self.assertEqual(checked["status"], "error")
        self.assertEqual(checked["findings"][0]["code"], "AREA_CONFLICT")
        self.assertEqual(checked["counts"], {"items": None, "proposals": None})
        self.assertEqual(checked["outputs"], [])

    def test_strict_json_and_deep_input_errors(self):
        for data in (b'{"deep":' + b"[" * 1100 + b"0" + b"]" * 1100 + b"}",
                     b'{"a":1,"a":2}', b'{"a":NaN}', b'{"a":1e999}',
                     b"\xff", b"[]", b'{"x":"\\ud800"}'):
            with self.subTest(data=data[:30]), \
                    self.assertRaisesRegex(self.lib.WorkspaceError, "INVALID_JSON"):
                self.lib.read_object(data, "listing")

    def test_valid_json_too_deep_for_detached_merge_is_input_error(self):
        data = b'{"deep":' + b"[" * 550 + b"0" + b"]" * 550 + b"}"
        with self.assertRaisesRegex(self.lib.WorkspaceError, "INVALID_JSON"):
            self.lib.read_object(data, "record")

    def test_internal_parent_and_private_engine_are_independent(self):
        listing = copy.deepcopy(self.listing)
        listing["items"] = []
        checked = self.lib.check_snapshot(
            self.lib.normalise_listing(listing), self.record, self.request(listing))
        self.assertEqual(checked["status"], "ok")
        self.assertEqual(checked["engine_room_status"], "unverified")
        plan, merged, _ = self.lib.propose(
            self.lib.normalise_listing(listing), self.record, self.request(listing))
        self.assertEqual([op["path"] for op in plan["operations"]],
                         ["GoldenSource", "99", "99/_internal"])
        self.assertTrue(all(op["state"] == "propose-empty" for op in plan["operations"]))
        self.assertNotIn("engine_room", plan["areas"])
        self.assertEqual(merged["engine_room"], self.record["engine_room"])
        for locator in (listing["identity"]["root"], listing["identity"]["root"] + "/child",
                        "projects", "PROJECTS/CALDOVA-ENVISIONING-01"):
            wrong = copy.deepcopy(self.record)
            wrong["engine_room"]["locator"] = locator
            with self.assertRaisesRegex(self.lib.WorkspaceError, "ENGINE_ROOM_LOCATION"):
                self.lib.read_engine_reference(wrong, listing["identity"])

    def test_detached_merge_index_and_repeat_bytes(self):
        self.record["workspace"]["proposal"] = {"future": {"keep": [1, 2]}}
        self.record["folders"]["engine_room"] = "legacy-private-reference"
        before = copy.deepcopy((self.listing, self.record))
        listing = self.lib.normalise_listing(self.listing)
        plan, merged, index = self.lib.propose(listing, self.record, self.request())
        self.assertEqual(plan["status"], "plan-only")
        self.assertEqual([op["state"] for op in plan["operations"]],
                         ["present", "present", "propose-empty"])
        self.assertTrue(all(op["owner"] is None and op["owner_review"] == "required"
                            for op in plan["operations"]))
        self.assertEqual(merged["future_root"], self.record["future_root"])
        for key in ("engagement", "folders", "workspace"):
            self.assertEqual(merged[key]["future"], self.record[key]["future"])
        self.assertEqual(merged["workspace"]["proposal"]["future"], {"keep": [1, 2]})
        self.assertEqual(merged["workspace"]["link"], self.record["workspace"]["link"])
        self.assertEqual(merged["files"], self.record["files"])
        self.assertEqual(index["items"], self.listing["items"][3:])
        files, private = self.lib.render_files(plan, merged, index)
        self.assertEqual(set(files), {
            "plan.json", "outcome-index.json", "kit/README.md",
            "kit/owner-review.md", "instructions.md", "report.json",
        })
        self.assertEqual(set(private), {"engagement.proposed.json"})
        self.assertEqual((files, private), self.lib.render_files(
            *self.lib.propose(listing, self.record, self.request())))
        self.assertEqual(merged["engine_room"], self.record["engine_room"])
        for token in (b"private-engine/caldova", b"legacy-private-reference"):
            self.assertFalse(any(token in data for data in files.values()))
            self.assertIn(token, private["engagement.proposed.json"])
        self.assertEqual((self.listing, self.record), before)
        report = json.loads(files["report.json"])
        self.assertEqual(report["remote_status"], "not-performed")
        self.assertEqual(report["engine_room_status"], "unverified")
        self.assertEqual(report["audience"], "internal")
        self.assertEqual(report["counts"], {"items": 5, "proposals": 1})
        merged["engagement"]["future"]["keep"] = False
        self.assertEqual((self.listing, self.record), before)

    def test_unknown_never_proves_absence(self):
        for change in ("pagination", "permissions", "item-permissions", "recursive"):
            listing = copy.deepcopy(self.listing)
            if change == "pagination":
                listing["pagination"].update(state="partial", pages_expected=None,
                                             next_token="opaque-next")
            elif change == "permissions":
                listing["permission_state"] = "unavailable"
            elif change == "item-permissions":
                listing["items"][0]["permission_state"] = "unavailable"
            else:
                listing["recursive"] = False
            with self.subTest(change=change):
                normal = self.lib.normalise_listing(listing)
                report = self.lib.check_snapshot(normal, self.record, self.request(listing))
                self.assertEqual(report["status"], "unknown")
                self.assertEqual(report["counts"], {"items": None, "proposals": None})
                self.assertEqual(report["outputs"], [])
                with self.assertRaises(self.lib.WorkspaceError):
                    self.lib.propose(normal, self.record, self.request(listing))

    def test_path_and_owned_record_conflicts(self):
        for value in ("../escape", "/absolute", "a//b", "a\\b", "a:b", "a/CON.txt",
                      "a/trailing.", "a/space ", "a/\x01", "a/e\u0301", "a/COM1"):
            with self.subTest(path=value), self.assertRaises(self.lib.WorkspaceError):
                self.lib.relative_path(value, "listing.items.path")
        for item in (dict(self.listing["items"][0], path="goldensource"),
                     dict(self.listing["items"][0], kind="link"),
                     dict(self.listing["items"][0], path="99/Service/README.md/child")):
            listing = copy.deepcopy(self.listing)
            listing["items"].append(item)
            with self.assertRaises(self.lib.WorkspaceError):
                self.lib.normalise_listing(listing)
        for field, value in (("customer", "Foreign synthetic identity"),
                             ("engagement", None), ("folders", "bad"), ("workspace", None)):
            record = copy.deepcopy(self.record)
            record[field] = value
            report = self.lib.check_snapshot(
                self.lib.normalise_listing(self.listing), record, self.request(record=record))
            self.assertEqual(report["status"], "error")
        for key, value in (("engagement", {"id": "other"}),
                           ("folders", {"outcomes": "Renumbered"}),
                           ("workspace", {"root": "other"}),
                           ("workspace", {"schema": "unknown"}),
                           ("workspace", {"proposal": {"schema": "unknown"}})):
            record = copy.deepcopy(self.record)
            record[key] = value
            self.assertEqual(self.lib.check_snapshot(
                self.lib.normalise_listing(self.listing), record,
                self.request(record=record))["status"], "error")

    def test_pagination_dates_area_parents_and_explicit_links(self):
        for pages in ({"pages_received": True}, {"pages_expected": True},
                      {"pages_expected": None}, {"next_token": "next"},
                      {"pages_expected": 2}, {"pages_received": 0}):
            listing = copy.deepcopy(self.listing)
            listing["pagination"].update(pages)
            with self.assertRaises(self.lib.WorkspaceError):
                self.lib.normalise_listing(listing)
        for day in ("2026-12-06", "2026-12-04"):
            listing = copy.deepcopy(self.listing)
            listing["observed_on"] = day
            report = self.lib.check_snapshot(
                self.lib.normalise_listing(listing), self.record, self.request(listing))
            self.assertEqual(report["findings"][0]["code"], "STALE_LISTING")
        listing = copy.deepcopy(self.listing)
        listing["areas"]["internal_outcome"] = "99/missing/_internal"
        record = copy.deepcopy(self.record)
        del record["folders"]["internal_outcome"]
        report = self.lib.check_snapshot(
            self.lib.normalise_listing(listing), record, self.request(listing, record))
        self.assertEqual(report["findings"][0]["code"], "AREA_PARENT")
        for url in ("http://example.invalid", "https://user:pass@example.invalid",
                    "https://example.invalid/a b"):
            report = self.lib.check_snapshot(
                self.lib.normalise_listing(self.listing), self.record, self.request(url=url))
            self.assertEqual(report["status"], "error")
        _, merged, _ = self.lib.propose(self.lib.normalise_listing(self.listing),
                                       self.record, self.request(url="https://example.invalid/new"))
        self.assertEqual(merged["workspace"]["link"], "https://example.invalid/new")

    def test_serialisation_refuses_non_json_containers_and_keys(self):
        for value in ((1, 2), {1: "not a JSON key"}, {"nested": (1, 2)}):
            with self.subTest(value=value), self.assertRaises((TypeError, ValueError)):
                self.lib.json_bytes(value)

    def test_implicit_parent_aliases_are_not_normalised(self):
        listing = copy.deepcopy(self.listing)
        listing["items"] = [
            dict(self.listing["items"][1], path="Unlisted/file-a"),
            dict(self.listing["items"][1], path="unlisted/file-b"),
        ]
        with self.assertRaisesRegex(self.lib.WorkspaceError, "PATH_ALIAS"):
            self.lib.normalise_listing(listing)

    def test_proposal_input_hashes_preserve_nested_future_provenance(self):
        future = {"source": "synthetic-private-provenance", "history": [{"keep": [1, 2]}]}
        self.record["workspace"]["proposal"] = {
            "input_sha256": {"listing": "0" * 64, "record": "1" * 64, "future": future},
        }
        before = copy.deepcopy(self.record)
        plan, merged, index = self.lib.propose(
            self.lib.normalise_listing(self.listing), self.record, self.request())
        hashes = merged["workspace"]["proposal"]["input_sha256"]
        self.assertEqual(hashes, {**plan["input_sha256"], "future": future})
        self.assertEqual(self.record, before)
        review, private = self.lib.render_files(plan, merged, index)
        self.assertFalse(any(b"synthetic-private-provenance" in data for data in review.values()))
        self.assertIn(b"synthetic-private-provenance", private["engagement.proposed.json"])
        hashes["future"]["history"][0]["keep"].append(3)
        self.assertEqual(self.record, before)

    def test_existing_proposal_input_hashes_require_an_object(self):
        plan, _, _ = self.lib.propose(
            self.lib.normalise_listing(self.listing), self.record, self.request())
        for malformed in (None, "previous hashes", [], 0, True):
            with self.subTest(shape=malformed):
                record = copy.deepcopy(self.record)
                record["workspace"]["proposal"] = {"input_sha256": malformed}
                before = copy.deepcopy(record)
                checked = self.lib.check_snapshot(
                    self.lib.normalise_listing(self.listing), record, self.request(record=record))
                self.assertEqual(checked["status"], "error")
                self.assertEqual(checked["findings"][0]["code"], "INVALID_FIELD")
                self.assertEqual(checked["findings"][0]["field"],
                                 "record.workspace.proposal.input_sha256")
                self.assertEqual(checked["counts"], {"items": None, "proposals": None})
                self.assertEqual(checked["outputs"], [])
                with self.assertRaisesRegex(self.lib.WorkspaceError, "INVALID_FIELD"):
                    self.lib.merge_record(record, plan, None)
                self.assertEqual(record, before)

    def assert_area_prefix_alias_conflicts(self, partial):
        cases = (
            ("golden_source", "GoldenSource", "goldensource/Workshop.md"),
            ("internal_outcome", "99/_internal", "99/_INTERNAL/notes.md"),
            ("outcomes", "Outcomes", "outcomes/Service/README.md"),
            ("golden_source", "Inputs/GoldenSource", "inputs/GoldenSource/Workshop.md"),
            ("internal_outcome", "99/Internal/Outcome", "99/internal/Outcome/notes.md"),
        )
        for area, expected, listed in cases:
            with self.subTest(area=area, listed=listed, partial=partial):
                listing = copy.deepcopy(self.listing)
                listing["areas"][area] = expected
                if area == "outcomes":
                    listing["areas"]["internal_outcome"] = expected + "/_internal"
                listing["items"] = [dict(self.listing["items"][1], path=listed)]
                if partial:
                    listing["pagination"].update(state="partial", pages_expected=None,
                                                 next_token="opaque-next")
                record = copy.deepcopy(self.record)
                record["folders"].update(listing["areas"])
                before = copy.deepcopy((listing, record))
                normal = self.lib.normalise_listing(listing)
                request = self.request(listing, record)
                checked = self.lib.check_snapshot(normal, record, request)
                self.assertEqual(checked["status"], "error")
                self.assertEqual(checked["findings"][0]["code"], "PATH_ALIAS")
                self.assertEqual(checked["counts"], {"items": None, "proposals": None})
                self.assertEqual(checked["outputs"], [])
                with self.assertRaisesRegex(self.lib.WorkspaceError, "PATH_ALIAS"):
                    self.lib.propose(normal, record, request)
                self.assertEqual((listing, record), before)
                self.assertEqual(normal, listing)

    def test_complete_area_aliases_include_implied_listed_prefixes(self):
        self.assert_area_prefix_alias_conflicts(partial=False)

    def test_partial_area_aliases_precede_unknown_and_include_ancestors(self):
        self.assert_area_prefix_alias_conflicts(partial=True)

    def test_all_area_aliases_are_preflighted_before_missing_parent_proposals(self):
        for partial in (False, True):
            with self.subTest(partial=partial):
                listing = copy.deepcopy(self.listing)
                listing["areas"] = {
                    "golden_source": "Missing/GoldenSource",
                    "outcomes": "Outcomes", "internal_outcome": "Outcomes/_internal",
                }
                listing["items"] = [
                    dict(self.listing["items"][1], path="outcomes/README.md"),
                ]
                if partial:
                    listing["pagination"].update(state="partial", pages_expected=None,
                                                 next_token="opaque-next")
                record = copy.deepcopy(self.record)
                record["folders"].update(listing["areas"])
                before = copy.deepcopy((listing, record))
                checked = self.lib.check_snapshot(
                    self.lib.normalise_listing(listing), record, self.request(listing, record))
                self.assertEqual(checked["status"], "error")
                self.assertEqual(checked["findings"][0]["code"], "PATH_ALIAS")
                self.assertEqual(checked["counts"], {"items": None, "proposals": None})
                self.assertEqual(checked["outputs"], [])
                self.assertEqual((listing, record), before)

    def test_listing_item_limit_remains_ten_thousand(self):
        listing = copy.deepcopy(self.listing)
        listing["items"] = [
            {"path": f"99/f{index}", "kind": "file", "permission_state": "known",
             "classification": None, "source_refs": []}
            for index in range(10001)
        ]
        with self.assertRaisesRegex(self.lib.WorkspaceError, "INVALID_FIELD"):
            self.lib.normalise_listing(listing)


class WorkspaceCLI(WorkspaceFixture, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.assertTrue(callable(getattr(self.lib, "run_cli", None)),
                        "Workspace CLI and publisher are not implemented")
        for name in ("plan_workspace.py", "check_workspace.py"):
            self.assertTrue((SCRIPTS / name).is_file(), "Workspace CLI wrapper is missing")

    def args(self, folder, out=None):
        lp, rp = folder / "listing.json", folder / "engagement.json"
        args = [
            "--listing", str(lp), "--engagement", str(rp),
            "--customer", self.listing["identity"]["customer"], "--slug", "caldova",
            "--engagement-id", "caldova-envisioning-01",
            "--root", "projects/caldova-envisioning-01", "--as-of", "2026-12-05",
            "--max-age-days", "0", "--expected-listing-sha256",
            hashlib.sha256(lp.read_bytes()).hexdigest(),
            "--expected-record-sha256", hashlib.sha256(rp.read_bytes()).hexdigest(),
        ]
        if out is not None:
            args += ["--out-dir", str(out),
                     "--private-out-dir", str(folder / (out.name + "-private"))]
        return args

    def write_inputs(self, folder, listing=None, record=None):
        lp, rp = folder / "listing.json", folder / "engagement.json"
        lp.write_bytes(self.lib.json_bytes(self.listing if listing is None else listing))
        rp.write_bytes(self.lib.json_bytes(self.record if record is None else record))
        return {lp: lp.read_bytes(), rp: rp.read_bytes()}

    def cli(self, mode, folder, out=None, listing=None, record=None, extra=()):
        inputs = self.write_inputs(folder, listing, record)
        env = {key: value for key, value in os.environ.items()
               if key not in {"PYTHONPATH", "PYTHONHOME"}}
        result = subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
             str(SCRIPTS / (mode + "_workspace.py")), *self.args(folder, out), *extra],
            cwd=folder, env=env, capture_output=True, text=True,
            encoding="utf-8", timeout=30,
        )
        return result, inputs

    @staticmethod
    def file_map(folder):
        return {p.relative_to(folder).as_posix(): p.read_bytes()
                for p in folder.rglob("*") if p.is_file()}

    def test_actual_stdlib_cli_fresh_repeat_readonly_check_and_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            maps = []
            for name in ("one", "two"):
                result, inputs = self.cli("plan", folder, folder / name)
                self.assertEqual(result.returncode, 0, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(report["status"], "plan-only")
                self.assertEqual(report["remote_status"], "not-performed")
                self.assertEqual(inputs, {p: p.read_bytes() for p in inputs})
                maps.append((self.file_map(folder / name),
                             self.file_map(folder / (name + "-private"))))
                self.assertNotIn(str(folder), result.stdout)
                self.assertNotIn("private-engine/caldova", result.stdout)
            self.assertEqual(*maps)
            before = self.file_map(folder)
            result, _ = self.cli("check", folder)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["status"], "ok")
            self.assertEqual(before, self.file_map(folder))
            result, _ = self.cli("plan", folder, folder / "one")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(maps[0][0], self.file_map(folder / "one"))
            partial = copy.deepcopy(self.listing)
            partial["pagination"].update(state="partial", pages_expected=None,
                                         next_token="opaque-next")
            for mode in ("plan", "check"):
                out = folder / "unknown" if mode == "plan" else None
                result, _ = self.cli(mode, folder, out, listing=partial)
                self.assertEqual(result.returncode, 2)
                report = json.loads(result.stdout)
                self.assertEqual(report["status"], "unknown")
                self.assertEqual(report["counts"], {"items": None, "proposals": None})
                self.assertEqual(report["outputs"], [])
                self.assertFalse((folder / "unknown").exists())
                self.assertFalse((folder / "unknown-private").exists())

    def test_stale_input_and_last_completion_failure_preserve_prior_good_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            result, _ = self.cli("plan", folder, folder / "good")
            self.assertEqual(result.returncode, 0, result.stderr)
            good = self.file_map(folder / "good")
            paths = self.lib.Paths(folder / "listing.json", folder / "engagement.json",
                                   folder / "stale", folder / "stale-private")
            request = self.request()
            files = self.lib.render_files(*self.lib.propose(
                self.lib.normalise_listing(self.listing), self.record, request))
            paths.record.write_bytes(paths.record.read_bytes() + b"\n")
            with self.assertRaisesRegex(self.lib.WorkspaceError, "STALE_INPUT"):
                self.lib.publish_new(paths, request, files)
            self.assertFalse(paths.out.exists())
            self.assertFalse(paths.private_out.exists())
            paths.record.write_bytes(self.lib.json_bytes(self.record))
            partial = self.lib.Paths(paths.listing, paths.record,
                                     folder / "partial", folder / "partial-private")
            real_link = os.link

            def fail_completion(source, destination, **kwargs):
                if Path(destination).name == "report.json":
                    raise OSError("Synthetic last-file failure")
                return real_link(source, destination, **kwargs)

            with mock.patch.object(self.lib.os, "link", side_effect=fail_completion):
                with self.assertRaisesRegex(self.lib.WorkspaceError, "PUBLICATION_INCOMPLETE"):
                    self.lib.publish_new(partial, request, files)
            self.assertTrue(partial.out.exists())
            self.assertFalse((partial.out / "report.json").exists())
            self.assertEqual(good, self.file_map(folder / "good"))
            self.assertEqual(files[1], self.file_map(partial.private_out))

    def test_argument_and_expected_io_errors_have_one_static_report(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = self.lib.run_cli("check", [])
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(output.getvalue())["findings"][0]["code"], "INVALID_FIELD")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            args = self.args(folder)
            for error, expected in ((OSError("private raw payload"), "IO_UNAVAILABLE"),
                                    (self.lib.WorkspaceError("UNSAFE_PATH", "inputs"), "UNSAFE_PATH")):
                output = io.StringIO()
                with mock.patch.object(self.lib, "read_regular", side_effect=error), \
                        contextlib.redirect_stdout(output):
                    code = self.lib.run_cli("check", args)
                report = json.loads(output.getvalue())
                self.assertNotEqual(code, 0)
                self.assertEqual(report["findings"][0]["code"], expected)
                self.assertEqual(report["outputs"], [])
                self.assertEqual(report["counts"], {"items": None, "proposals": None})
                self.assertNotIn("private raw payload", output.getvalue())
            for extra in (["--force"], ["--out-dir", "unused"], ["--workspace-url", "https://example.invalid"]):
                result, _ = self.cli("check", folder, extra=extra)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(json.loads(result.stdout)["status"], "error")

    def test_programmer_errors_propagate_not_become_safe_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            for error in (KeyError("programmer"), TypeError("programmer")):
                with mock.patch.object(self.lib, "read_regular", side_effect=error), \
                        self.assertRaises(type(error)):
                    self.lib.run_cli("check", self.args(folder))

    def test_overlap_alias_reparse_and_nonregular_preflight_no_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            before = self.write_inputs(folder)
            request = self.request()
            files = self.lib.render_files(*self.lib.propose(
                self.lib.normalise_listing(self.listing), self.record, request))
            for out, private in ((folder / "same", folder / "SAME"),
                                 (folder / "out", folder / "out/private"),
                                 (folder / "listing.json", folder / "private"),
                                 (folder, folder / "private")):
                paths = self.lib.Paths(*before, out, private)
                with self.assertRaises(self.lib.WorkspaceError):
                    self.lib.publish_new(paths, request, files)
                self.assertEqual(self.file_map(folder),
                                 {p.relative_to(folder).as_posix(): data for p, data in before.items()})
            with self.assertRaisesRegex(self.lib.WorkspaceError, "UNSAFE_PATH"):
                self.lib.read_regular(folder)
            real_lstat = Path.lstat

            def reparse(path):
                info = real_lstat(path)
                if path == folder:
                    return mock.Mock(st_mode=info.st_mode, st_file_attributes=0x400)
                return info

            with mock.patch.object(Path, "lstat", reparse), \
                    self.assertRaisesRegex(self.lib.WorkspaceError, "UNSAFE_PATH"):
                self.lib.read_regular(folder / "listing.json")
            with self.assertRaisesRegex(self.lib.WorkspaceError, "PATH_ALIAS"):
                self.lib.read_regular(folder / "LISTING.json")

    def test_actual_symlink_ancestor_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            source = folder / "source"
            source.mkdir()
            (source / "input.json").write_bytes(b"{}")
            try:
                (folder / "linked").symlink_to(source, target_is_directory=True)
            except OSError as error:
                self.skipTest(f"Directory symlinks unavailable on this host: errno={error.errno}")
            with self.assertRaisesRegex(self.lib.WorkspaceError, "UNSAFE_PATH"):
                self.lib.read_regular(folder / "linked/input.json")

    def test_destination_race_preserves_colliding_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            paths = self.lib.Paths(folder / "listing.json", folder / "engagement.json",
                                   folder / "race", folder / "private")
            request = self.request()
            files = self.lib.render_files(*self.lib.propose(
                self.lib.normalise_listing(self.listing), self.record, request))
            real_mkdir = Path.mkdir

            def collide(path, *args, **kwargs):
                if path == paths.out:
                    real_mkdir(path)
                    (path / "prior.txt").write_bytes(b"prior good")
                return real_mkdir(path, *args, **kwargs)

            with mock.patch.object(Path, "mkdir", collide), \
                    self.assertRaisesRegex(self.lib.WorkspaceError, "PUBLICATION_INCOMPLETE"):
                self.lib.publish_new(paths, request, files)
            self.assertEqual(self.file_map(paths.out), {"prior.txt": b"prior good"})
            self.assertFalse((paths.out / "report.json").exists())

    def test_missing_local_case_alias_and_reserved_target_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            alias = folder / "LISTING.json"
            real_lstat = Path.lstat

            def case_sensitive(path):
                if path == alias:
                    raise FileNotFoundError("Simulated case-sensitive host")
                return real_lstat(path)

            with mock.patch.object(Path, "lstat", case_sensitive), \
                    self.assertRaisesRegex(self.lib.WorkspaceError, "PATH_ALIAS"):
                self.lib.safe_local(alias)
            for name in ("CON.txt", "trailing.", "a:b", "non-nfc-e\u0301"):
                with self.subTest(name=name), \
                        self.assertRaises(self.lib.WorkspaceError):
                    self.lib.safe_local(folder / name)

    def test_parser_refuses_abbreviated_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            args = self.args(folder)
            args[args.index("--expected-listing-sha256")] = "--expected-listing"
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = self.lib.run_cli("check", args)
            self.assertEqual(code, 2)
            self.assertEqual(json.loads(output.getvalue())["status"], "error")

    def test_cleanup_failure_after_report_is_io_not_false_partial(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            paths = self.lib.Paths(folder / "listing.json", folder / "engagement.json",
                                   folder / "done", folder / "private")
            request = self.request()
            files = self.lib.render_files(*self.lib.propose(
                self.lib.normalise_listing(self.listing), self.record, request))
            original_cleanup = tempfile.TemporaryDirectory.cleanup

            def late_cleanup(directory):
                original_cleanup(directory)
                raise OSError("Synthetic owned staging cleanup failure")

            with mock.patch.object(self.lib.tempfile.TemporaryDirectory, "cleanup", late_cleanup), \
                    self.assertRaisesRegex(self.lib.WorkspaceError, "IO_UNAVAILABLE"):
                self.lib.publish_new(paths, request, files)
            self.assertEqual(self.file_map(paths.out), files[0])
            self.assertEqual(self.file_map(paths.private_out), files[1])

    def test_actual_cli_refuses_deep_private_record_without_traceback_or_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            record = folder / "engagement.json"
            raw = record.read_bytes().rstrip()
            record.write_bytes(raw[:-1] + b',"deep":' + b"[" * 550 + b"0" + b"]" * 550 + b"}")
            args = self.args(folder, folder / "review")
            env = {key: value for key, value in os.environ.items()
                   if key not in {"PYTHONPATH", "PYTHONHOME"}}
            result = subprocess.run(
                [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
                 str(SCRIPTS / "plan_workspace.py"), *args],
                cwd=folder, env=env, capture_output=True, text=True,
                encoding="utf-8", timeout=30)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(json.loads(result.stdout)["findings"][0]["code"], "INVALID_JSON")
            self.assertEqual(result.stderr, "")
            self.assertFalse((folder / "review").exists())
            self.assertFalse((folder / "review-private").exists())

    def test_actual_cli_raw_hash_mismatch_has_no_output_targets(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            args = self.args(folder, folder / "stale")
            record = folder / "engagement.json"
            record.write_bytes(record.read_bytes() + b"\n")
            result = subprocess.run(
                [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
                 str(SCRIPTS / "plan_workspace.py"), *args],
                cwd=folder, capture_output=True, text=True, encoding="utf-8", timeout=30,
                env={key: value for key, value in os.environ.items()
                     if key not in {"PYTHONPATH", "PYTHONHOME"}})
            self.assertEqual(result.returncode, 2, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["findings"][0]["code"], "STALE_INPUT")
            self.assertEqual(report["outputs"], [])
            self.assertFalse((folder / "stale").exists())
            self.assertFalse((folder / "stale-private").exists())

    def test_run_cli_last_link_failure_reports_incomplete_without_receipt(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            before = self.write_inputs(folder)
            real_link = os.link

            def fail_completion(source, destination, **kwargs):
                if Path(destination).name == "report.json":
                    raise OSError("Private error payload must not be reported")
                return real_link(source, destination, **kwargs)

            output = io.StringIO()
            with mock.patch.object(self.lib.os, "link", side_effect=fail_completion), \
                    contextlib.redirect_stdout(output):
                code = self.lib.run_cli("plan", self.args(folder, folder / "partial"))
            self.assertEqual(code, 1)
            report = json.loads(output.getvalue())
            self.assertEqual(report["status"], "publication-incomplete")
            self.assertEqual(report["outputs"], [])
            self.assertEqual(report["counts"], {"items": None, "proposals": None})
            self.assertNotIn("Private error payload", output.getvalue())
            self.assertFalse((folder / "partial/report.json").exists())
            self.assertTrue((folder / "partial-private/engagement.proposed.json").is_file())
            self.assertEqual(before, {path: path.read_bytes() for path in before})

    def test_actual_cli_area_prefix_alias_conflicts_never_publish(self):
        for partial in (False, True):
            for mode in ("plan", "check"):
                with self.subTest(partial=partial, mode=mode), tempfile.TemporaryDirectory() as tmp:
                    folder = Path(tmp)
                    listing = copy.deepcopy(self.listing)
                    listing["items"] = [
                        dict(self.listing["items"][1], path="goldensource/Workshop.md"),
                    ]
                    if partial:
                        listing["pagination"].update(state="partial", pages_expected=None,
                                                     next_token="opaque-next")
                    out = folder / "review" if mode == "plan" else None
                    result, before = self.cli(mode, folder, out, listing=listing)
                    self.assertEqual(result.returncode, 2, result.stderr)
                    report = json.loads(result.stdout)
                    self.assertEqual(report["status"], "error")
                    self.assertEqual(report["findings"][0]["code"], "PATH_ALIAS")
                    self.assertEqual(report["counts"], {"items": None, "proposals": None})
                    self.assertEqual(report["outputs"], [])
                    self.assertFalse((folder / "review").exists())
                    self.assertFalse((folder / "review-private").exists())
                    self.assertEqual(before, {path: path.read_bytes() for path in before})

    def test_compact_input_cli_publishes_large_index_twice_with_report_last(self):
        listing = copy.deepcopy(self.listing)
        listing["items"] = [
            copy.deepcopy(self.listing["items"][0]), copy.deepcopy(self.listing["items"][2]),
            *({"path": f"99/Service-{index:04d}.md", "kind": "file",
               "permission_state": "known", "classification": "internal", "source_refs": []}
              for index in range(6503)),
        ]
        raw_listing = (json.dumps(listing, ensure_ascii=False, separators=(",", ":"),
                                  allow_nan=False) + "\n").encode("utf-8")
        raw_record = self.lib.json_bytes(self.record)
        self.assertLess(len(raw_listing), 1048576)
        self.assertEqual(len(listing["items"]), 6505)
        request = self.lib.Request(
            identity=copy.deepcopy(listing["identity"]), as_of=dt.date(2026, 12, 5),
            max_age_days=0, expected_listing_sha256=hashlib.sha256(raw_listing).hexdigest(),
            expected_record_sha256=hashlib.sha256(raw_record).hexdigest(), workspace_url=None,
            engine_room=self.lib.read_engine_reference(self.record, listing["identity"]),
        )
        intended = self.lib.render_files(*self.lib.propose(
            self.lib.normalise_listing(listing), self.record, request))
        self.assertGreater(len(intended[0]["outcome-index.json"]), 1048576)
        harness = """
import runpy, sys
from pathlib import Path
script = sys.argv.pop(1)
sys.path.insert(0, str(Path(script).parent))
planning = Path(script).name == "plan_workspace.py"
private = Path(sys.argv[sys.argv.index("--private-out-dir") + 1]) if planning else None
completed = False
def report_last(event, args):
    global completed
    if event != "os.link":
        return
    assert not completed, "Publication linked a file after the completion report"
    destination = Path(args[1])
    if destination.name == "report.json":
        root = destination.parent
        assert not destination.exists()
        assert all((root / name).is_file() for name in (
            "plan.json", "outcome-index.json", "kit/README.md",
            "kit/owner-review.md", "instructions.md"))
        assert (private / "engagement.proposed.json").is_file()
        completed = True
sys.addaudithook(report_last)
try:
    runpy.run_path(script, run_name="__main__")
except SystemExit as exit:
    if planning and exit.code == 0:
        assert completed, "Successful plan did not publish its completion report"
    raise
"""
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            lp, rp = folder / "listing.json", folder / "engagement.json"
            lp.write_bytes(raw_listing)
            rp.write_bytes(raw_record)
            before = {lp: raw_listing, rp: raw_record}
            env = {key: value for key, value in os.environ.items()
                   if key not in {"PYTHONPATH", "PYTHONHOME"}}

            def actual(mode, out=None):
                return subprocess.run(
                    [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
                     "-c", harness, str(SCRIPTS / (mode + "_workspace.py")),
                     *self.args(folder, out)],
                    cwd=folder, env=env, capture_output=True, text=True,
                    encoding="utf-8", timeout=60)

            checked = actual("check")
            self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
            self.assertEqual(json.loads(checked.stdout)["status"], "ok")
            self.assertEqual(set(self.file_map(folder)), {"listing.json", "engagement.json"})
            maps = []
            for name in ("large-one", "large-two"):
                result = actual("plan", folder / name)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(result.stderr, "")
                report = json.loads(result.stdout)
                self.assertEqual(report, json.loads(intended[0]["report.json"]))
                self.assertEqual(report["input_sha256"],
                                 {"listing": request.expected_listing_sha256,
                                  "record": request.expected_record_sha256})
                maps.append((self.file_map(folder / name),
                             self.file_map(folder / (name + "-private"))))
                self.assertEqual(maps[-1], intended)
                self.assertEqual(before, {path: path.read_bytes() for path in before})
            self.assertEqual(maps[0], maps[1])
            index = json.loads(maps[0][0]["outcome-index.json"])
            self.assertEqual(index["items"], listing["items"][2:])

    def test_actual_cli_retains_oversized_input_refusal(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.write_inputs(folder)
            listing = folder / "listing.json"
            listing.write_bytes(b'{"padding":"' + b"x" * 1048576 + b'"}\n')
            before = self.file_map(folder)
            result = subprocess.run(
                [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
                 str(SCRIPTS / "plan_workspace.py"), *self.args(folder, folder / "refused")],
                cwd=folder, env={key: value for key, value in os.environ.items()
                                 if key not in {"PYTHONPATH", "PYTHONHOME"}},
                capture_output=True, text=True, encoding="utf-8", timeout=30)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["findings"][0]["code"], "UNSAFE_PATH")
            self.assertEqual(report["outputs"], [])
            self.assertEqual(report["counts"], {"items": None, "proposals": None})
            self.assertEqual(self.file_map(folder), before)
            self.assertFalse((folder / "refused").exists())
            self.assertFalse((folder / "refused-private").exists())

    def test_staged_verification_is_bounded_and_rejects_changed_or_linked_bytes(self):
        self.assertTrue(callable(getattr(self.lib, "verify_staged", None)),
                        "Intended-byte staging verifier is missing")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "staged.json"
            intended = b"synthetic intended bytes"
            path.write_bytes(intended)
            real_open = Path.open
            reads = []

            @contextlib.contextmanager
            def tracked_open(selected, mode="r", *args, **kwargs):
                with real_open(selected, mode, *args, **kwargs) as stream:
                    proxy = mock.Mock(wraps=stream)
                    yield proxy
                    reads.extend(proxy.read.call_args_list)

            with mock.patch.object(Path, "open", autospec=True, side_effect=tracked_open):
                self.lib.verify_staged(path, intended)
            self.assertEqual(reads, [mock.call(len(intended) + 1)])
            for changed in (b"x" * len(intended), intended + b"!"):
                path.write_bytes(changed)
                with self.assertRaisesRegex(self.lib.WorkspaceError, "IO_UNAVAILABLE"):
                    self.lib.verify_staged(path, intended)
            path.write_bytes(intended)
            os.link(path, path.parent / "linked.json")
            with self.assertRaisesRegex(self.lib.WorkspaceError, "UNSAFE_PATH"):
                self.lib.verify_staged(path, intended)


class WorkspaceExtracted(unittest.TestCase):
    def test_selftest_uses_actual_extracted_package_and_isolated_scripts(self):
        runner = load("tools/selftest.py")
        self.assertTrue(callable(getattr(runner, "workspace_checks", None)),
                        "Extracted Workspace self-test callable is missing")
        package = load("tools/build_package.py")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            plugin = folder / "plugin"
            shutil.copytree(ROOT / "plugin", plugin)
            output = io.StringIO()
            with mock.patch.object(package, "PLUGIN", plugin), contextlib.redirect_stdout(output):
                code = package.main(["--dist", str(folder / "dist")])
            self.assertEqual(code, 0, output.getvalue())
            extracted = folder / "extracted"
            with zipfile.ZipFile(
                folder / f"dist/frontier-envisioning-plugin-{load('tools/fe_lib.py').plugin_version()}.zip"
            ) as archive:
                archive.extractall(extracted)
                spec = json.loads(archive.read("install/plugin-install.json"))
                self.assertEqual(len(spec["skills"]), 10)
                self.assertEqual(sum(row["maturity"] == "ga" for row in spec["skills"]), 8)
                self.assertFalse(any(name.startswith("skills/frontier-finops/")
                                     for name in archive.namelist()))
                workspace = [name for name in archive.namelist()
                             if name.startswith("skills/frontier-workspace/") and not name.endswith("/")]
                self.assertEqual(len(workspace), 9)
            work = folder / "empty-cwd"
            work.mkdir()
            results = []
            with mock.patch.object(runner, "installed_run", wraps=runner.installed_run) as actual:
                runner.workspace_checks(extracted, work,
                                        lambda name, ok, detail="": results.append((name, ok, detail)))
            self.assertTrue(results)
            self.assertTrue(all(ok for _, ok, _ in results), results)
            self.assertEqual(actual.call_count, 3)
            for call in actual.call_args_list:
                self.assertTrue(call.args[0].is_relative_to(extracted / "skills/frontier-workspace"))
                self.assertEqual(call.args[2], work)
            self.assertEqual(WorkspaceCLI.file_map(work / "workspace-one"),
                             WorkspaceCLI.file_map(work / "workspace-two"))
            self.assertEqual(WorkspaceCLI.file_map(work / "workspace-one-private"),
                             WorkspaceCLI.file_map(work / "workspace-two-private"))
