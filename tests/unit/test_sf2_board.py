# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Evidence-bound two-axis Software Factory board input and projection."""
from __future__ import annotations

import copy
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.unit._util import ROOT, load

BLUEPRINT = ROOT / "plugin/skills/frontier-blueprint"
FACTORY = ROOT / "plugin/skills/frontier-software-factory"
FIXTURE = ROOT / "tests/fixtures/software-factory/caldova-view.json"
build = load(f"{BLUEPRINT.relative_to(ROOT)}/scripts/build_blueprint.py", "sf2_board_build")
wrapper = load(f"{BLUEPRINT.relative_to(ROOT)}/scripts/build_with_identity.py", "sf2_board_wrapper")
merge = load(f"{BLUEPRINT.relative_to(ROOT)}/scripts/merge_feedback.py", "sf2_board_merge")


def view():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def blueprint(block=None):
    result = {
        "meta": {
            "customer": "Caldova Industrial AG",
            "short": "Caldova",
            "id": "caldova-sf2-board",
        },
        "domains": [
            {
                "id": "D1",
                "name": "Service operations",
                "orchestrator": {
                    "id": "D1-LEAD",
                    "name": "Service operations lead",
                },
                "agents": [
                    {
                        "id": "D1-A01",
                        "name": "Service request assistant",
                        "status": "validated",
                    }
                ],
            }
        ],
    }
    if block is not None:
        result["software_factory"] = block
    return result


def baseline(block):
    package = block["package"]
    subsystem = package["subsystems"][0]
    return {
        "schema": "frontier-capability-baseline/1.0",
        "baseline_id": "caldova-service",
        "supersedes": None,
        "records": [
            {
                "id": "service-build",
                "rp_id": package["rp_id"].lower(),
                "rp_revision": package["revision"],
                "subsystem_id": subsystem["id"],
                "subsystem_source": subsystem["source"],
                "subsystem_source_version": subsystem["source_version"],
                "wp_id": None,
                "wp_source": None,
                "wp_source_version": None,
                "environment": "DEV",
                "phase": "implementation",
                "status": "completed",
                "evidence": [
                    {
                        "id": "build-check",
                        "type": "check-result",
                        "value": True,
                        "source": "synthetic-ci/build",
                        "observed_at": "2026-12-11T10:00:00Z",
                    }
                ],
                "source": "synthetic-engineering/board",
                "source_version": "synthetic-7",
                "as_of": "2026-12-11T11:00:00Z",
            }
        ],
    }


def delivery(block):
    package = block["package"]
    return {
        "rp_id": package["rp_id"],
        "rp_revision": package["revision"],
        "scope": package["handover_scope"],
        "date": "2026-12-11T12:00:00Z",
        "receiving_role": "Caldova synthetic receiving engineering lead",
        "destination": "Caldova synthetic Software Factory receiver",
        "evidence": "synthetic-delivery/receipt-1",
        "source": "caldova-delivery-record",
        "source_version": "synthetic-1",
    }


def package_revision(package, revision):
    result = copy.deepcopy(package)
    result["revision"] = revision
    result["supersedes"] = (
        None if revision == 1 else
        {"rp_id": result["rp_id"], "revision": revision - 1}
    )
    for row in result["acceptance"]:
        row["feature"]["rp_revision"] = revision
    for row in result["work_packages"]:
        row["subsystem"]["rp_revision"] = revision
        for edge in row["coverage"]:
            edge["acceptance"]["rp_revision"] = revision
    return result


def quiet(call, *args, **kwargs):
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        result = call(*args, **kwargs)
    return result, stdout.getvalue(), stderr.getvalue()


def summary(text):
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.lstrip().startswith("{"):
            try:
                return json.loads("\n".join(lines[index:]))
            except json.JSONDecodeError:
                continue
    return None


class BoardBuilder(unittest.TestCase):
    def build(self, bp, *, audience="internal", wrapper_cli=False, identity=False):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "blueprint.json"
            normalized = root / "normalized.json"
            source.write_text(json.dumps(bp), encoding="utf-8")
            if wrapper_cli:
                out = root / "out"
                code, stdout, stderr = quiet(
                    wrapper.main,
                    [
                        "--data", str(source),
                        "--out-dir", str(out),
                        "--save-normalized", str(normalized),
                        *([] if identity else ["--no-identity"]),
                        *(["--no-png"] if identity else []),
                        "--audience", audience,
                    ],
                )
                self.assertEqual((code, stderr), (0, ""))
                self.assertTrue(summary(stdout)["html"])
            else:
                code, stdout, stderr = quiet(
                    build.main,
                    [
                        "--data", str(source),
                        "--out", str(root / "blueprint.html"),
                        "--save-normalized", str(normalized),
                        "--report", str(root / "report.json"),
                        "--no-product-icons",
                        "--audience", audience,
                    ],
                )
                self.assertEqual((code, stderr), (0, ""))
                self.assertEqual(summary(stdout)["status"], "ok")
            return json.loads(normalized.read_text(encoding="utf-8"))

    def reject(self, bp, *, audience="internal"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "blueprint.json"
            source.write_text(json.dumps(bp), encoding="utf-8")
            code, _stdout, stderr = quiet(
                build.main,
                [
                    "--data", str(source),
                    "--out", str(root / "blueprint.html"),
                    "--save-normalized", str(root / "normalized.json"),
                    "--report", str(root / "report.json"),
                    "--no-product-icons",
                    "--audience", audience,
                ],
            )
            self.assertEqual(code, 2)
            self.assertFalse((root / "blueprint.html").exists())
            self.assertIn("software_factory", stderr)
            return stderr

    def test_missing_block_preserves_the_core_build(self):
        built = self.build(blueprint())
        self.assertNotIn("software_factory", built)

    def test_fixture_projects_absent_engineering_as_not_yet_reported(self):
        built = self.build(blueprint(view()))
        card = built["software_factory"]["board"]["cards"][0]
        self.assertEqual(card["rp_id"], "RP-2026-001")
        self.assertEqual(card["rp_revision"], 1)
        self.assertEqual(card["envisioning"], "hypothesis")
        self.assertEqual(card["engineering"]["status"], "not-yet-reported")
        self.assertEqual(card["engineering"]["records"], [])

    def test_actual_standalone_and_wrapper_builds_share_the_projection(self):
        block = view()
        block["baseline"] = baseline(block)
        standalone = self.build(blueprint(block))
        wrapped = self.build(blueprint(block), wrapper_cli=True)
        self.assertEqual(
            standalone["software_factory"]["board"],
            wrapped["software_factory"]["board"],
        )
        record = standalone["software_factory"]["board"]["cards"][0]["engineering"]["records"][0]
        self.assertEqual(
            (record["rp_revision"], record["source"], record["source_version"],
             record["environment"]),
            (1, "synthetic-engineering/board", "synthetic-7", "DEV"),
        )

    def test_notes_and_cached_board_cannot_advance_authority(self):
        block = view()
        block["notes"] = "Released and in production; handover complete."
        block["board"] = {
            "cards": [{"rp_revision": 99, "envisioning": "handed-over"}]
        }
        self.reject(blueprint(block))

        del block["board"]
        card = self.build(blueprint(block))["software_factory"]["board"]["cards"][0]
        self.assertEqual(card["envisioning"], "hypothesis")
        self.assertEqual(card["engineering"]["status"], "not-yet-reported")

    def test_exact_cached_board_is_rederived_instead_of_trusted(self):
        first = self.build(blueprint(view()))
        rebuilt = self.build(first)
        self.assertEqual(
            rebuilt["software_factory"]["board"],
            first["software_factory"]["board"],
        )

    def test_handed_over_requires_exact_recorded_delivery_after_designed(self):
        block = view()
        block["envisioning"] = {
            "status": "designed",
            "rp_id": block["package"]["rp_id"],
            "rp_revision": block["package"]["revision"],
            "scope": block["package"]["handover_scope"],
            "date": "2026-12-11T11:30:00Z",
            "evidence": "synthetic-design/review-2",
            "source": "caldova-design-review",
            "source_version": "synthetic-2",
        }
        block["delivery"] = delivery(block)
        card = self.build(blueprint(block))["software_factory"]["board"]["cards"][0]
        self.assertEqual(card["envisioning"], "handed-over")
        self.assertEqual(card["delivery"], delivery(block))

        changed = copy.deepcopy(block)
        changed["delivery"]["rp_revision"] += 1
        self.reject(blueprint(changed))
        changed = copy.deepcopy(block)
        del changed["envisioning"]
        self.reject(blueprint(changed))
        changed = copy.deepcopy(block)
        changed["delivery"]["date"] = "2026-12-10T12:00:00Z"
        self.reject(blueprint(changed))

    def test_export_shaped_or_reviewer_only_notes_are_not_delivery(self):
        for note in (
            "CSV exported",
            "Reviewer approved",
            "Requirements Package exported",
        ):
            with self.subTest(note=note):
                block = view()
                block["notes"] = note
                card = self.build(blueprint(block))["software_factory"]["board"]["cards"][0]
                self.assertNotEqual(card["envisioning"], "handed-over")

    def test_strict_source_shapes_and_bindings_fail_before_publication(self):
        mutations = []
        block = view()
        block["schema"] = "frontier-software-factory-view/2.0"
        mutations.append(("schema", block))
        block = view()
        block["baseline"] = None
        mutations.append(("null-baseline", block))
        block = view()
        block["baseline"] = baseline(block)
        block["baseline"]["records"][0]["subsystem_source_version"] = "different"
        mutations.append(("baseline-binding", block))
        block = view()
        block["profile"]["revision"] += 1
        mutations.append(("profile-binding", block))
        block = view()
        block["board"] = None
        mutations.append(("null-board", block))
        for label, block in mutations:
            with self.subTest(label=label):
                self.reject(blueprint(block))

    def test_customer_projection_revalidates_and_drops_no_sources(self):
        block = view()
        block["baseline"] = baseline(block)
        block["package"]["readiness"] = [
            {
                "id": "integration-truth",
                "applicability": "to-confirm",
                "role": "Caldova integration owner",
                "gap": "Private endpoint remains to confirm",
                "evidence": "synthetic-readiness/gap",
            }
        ]
        original = blueprint(block)
        built = self.build(original, audience="customer")
        retained = built["software_factory"]
        self.assertEqual(retained["package"], block["package"])
        self.assertEqual(retained["profile"], block["profile"])
        self.assertEqual(retained["baseline"], block["baseline"])
        self.assertEqual(
            retained["board"]["cards"][0]["engineering"]["status"],
            "completed",
        )

    def test_customer_rejects_withheld_blueprint_source_ancestry(self):
        block = view()
        source = blueprint(block)
        source["evidence"] = [{
            "id": block["package"]["domain"]["source"],
            "visibility": "internal",
            "title": "Private domain register",
        }]
        self.reject(source, audience="customer")

    def test_history_includes_only_exact_supplied_package_revisions(self):
        block = view()
        original = block["package"]
        block["package"] = package_revision(original, 3)
        block["package_set"] = [
            package_revision(original, 1),
            package_revision(original, 2),
        ]
        built = self.build(blueprint(block))
        self.assertEqual(
            built["software_factory"]["board"]["cards"][0]["rp_revision"],
            3,
        )
        self.assertEqual(
            [package["revision"] for package in built["software_factory"]["package_set"]],
            [1, 2],
        )

    def test_generated_text_package_handover_scope_uses_n2_root_schema(self):
        block = view()
        block["package"]["handover_scope"] = "Agent Factory handover"
        self.reject(blueprint(block))

    def test_wrapper_propagates_the_selected_identity_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "blueprint.json"
            source.write_text(json.dumps(blueprint(view())), encoding="utf-8")
            out = root / "out"
            code, _stdout, stderr = quiet(
                wrapper.main,
                [
                    "--data", str(source),
                    "--out-dir", str(out),
                    "--no-png",
                ],
            )
            self.assertEqual((code, stderr), (0, ""))
            config = json.loads(
                (out / "identity/config/agent-identity.json").read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(
                config["naming_profile"],
                {"profile_id": "caldova-software-factory", "revision": 1},
            )
            copied = json.loads(
                (
                    out
                    / "identity/caldova-agent-identity/config/naming-profile.json"
                ).read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(copied, view()["profile"])

    def test_feedback_cannot_promote_either_axis(self):
        block = view()
        source = blueprint(block)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bp_path = root / "blueprint.json"
            feedback_path = root / "feedback.json"
            out_path = root / "merged.json"
            bp_path.write_text(json.dumps(source), encoding="utf-8")
            feedback_path.write_text(json.dumps({
                "type": "frontier-blueprint-feedback",
                "blueprint": "caldova-sf2-board",
                "exported": "2026-12-11T13:00:00Z",
                "validations": {
                    "software_factory:RP-2026-001": {
                        "status": "validated",
                        "note": "Released and in production",
                    },
                    "sf2:RP-2026-001": {
                        "status": "completed",
                        "note": "Production deployed",
                    },
                },
            }), encoding="utf-8")
            code, stdout, stderr = quiet(
                merge.main,
                [
                    "--blueprint", str(bp_path),
                    "--feedback", str(feedback_path),
                    "--out", str(out_path),
                    "--no-bump",
                ],
            )
            self.assertEqual((code, stderr), (0, ""))
            report = summary(stdout)
            self.assertEqual(
                set(report["unknown"]),
                {"software_factory:RP-2026-001", "sf2:RP-2026-001"},
            )
            merged = json.loads(out_path.read_text(encoding="utf-8"))
        card = self.build(merged)["software_factory"]["board"]["cards"][0]
        self.assertEqual(card["envisioning"], "hypothesis")
        self.assertEqual(card["engineering"]["status"], "not-yet-reported")

    def test_requested_factory_dependency_is_not_an_implicit_core_import(self):
        build.software_factory_preflight(blueprint())
        with mock.patch.object(
            build, "SOFTWARE_FACTORY_SCRIPTS", ROOT / "missing-sf2"
        ):
            with self.assertRaisesRegex(
                ValueError,
                "Requested software_factory requires frontier-software-factory",
            ):
                build.software_factory_preflight(blueprint(view()))

    def test_prd_exposes_only_retained_rp_references(self):
        built = self.build(blueprint(view()))
        refs = built["prd"]["software_factory_references"]
        self.assertEqual(
            refs,
            [{
                "rp_id": "RP-2026-001",
                "rp_revision": 1,
                "scope": "service-request-review",
                "domain": {
                    "id": "domain-service-operations",
                    "source": "caldova-domain-register",
                    "source_version": "synthetic-1",
                },
                "subsystems": [{
                    "id": "subsystem-service-portal",
                    "source": "caldova-solution-design",
                    "source_version": "synthetic-1",
                }],
            }],
        )
        self.assertEqual(
            (BLUEPRINT / "scripts/prd_model.py").read_bytes(),
            (ROOT / "plugin/skills/frontier-solution-design/scripts/prd_model.py").read_bytes(),
        )


if __name__ == "__main__":
    unittest.main()
