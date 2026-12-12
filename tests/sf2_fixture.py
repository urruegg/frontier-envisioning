# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Fresh synthetic Requirements Package contract fixtures for SF2 tests."""
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path


class Fixture:
    def profile(self):
        return {
            "schema": "frontier-naming-profile/1.0",
            "profile_id": "caldova-software-factory",
            "revision": 1,
        }

    def package(self):
        domain = {
            "id": "domain-service-operations",
            "source": "caldova-domain-register",
            "source_version": "synthetic-1",
        }
        subsystem = {
            "id": "subsystem-service-portal",
            "source": "caldova-solution-design",
            "source_version": "synthetic-1",
        }
        feature = {
            "id": "FEAT-CAL-1",
            "source": "caldova-prd",
            "source_version": "synthetic-1",
        }
        acceptance = {
            "id": "AC-CAL-17",
            "source": "caldova-prd",
            "source_version": "synthetic-1",
        }
        return {
            "schema": "frontier-requirements-package/1.0",
            "rp_id": "RP-2026-001",
            "revision": 1,
            "supersedes": None,
            "domain": domain,
            "handover_scope": "service-request-review",
            "naming_profile": {
                "profile_id": "caldova-software-factory",
                "revision": 1,
            },
            "features": [
                {
                    "id": feature["id"],
                    "source": feature["source"],
                    "source_version": feature["source_version"],
                    "domain": copy.deepcopy(domain),
                }
            ],
            "acceptance": [
                {
                    "id": acceptance["id"],
                    "source": acceptance["source"],
                    "source_version": acceptance["source_version"],
                    "feature": {
                        **copy.deepcopy(feature),
                        "rp_id": "RP-2026-001",
                        "rp_revision": 1,
                    },
                }
            ],
            "subsystems": [copy.deepcopy(subsystem)],
            "work_packages": [
                {
                    "id": "WP-CAL-1",
                    "source": "caldova-planning",
                    "source_version": "synthetic-1",
                    "subsystem": {
                        **copy.deepcopy(subsystem),
                        "rp_id": "RP-2026-001",
                        "rp_revision": 1,
                    },
                    "coverage": [
                        {
                            "acceptance": {
                                **copy.deepcopy(acceptance),
                                "rp_id": "RP-2026-001",
                                "rp_revision": 1,
                            },
                            "role": "PRIMARY",
                        }
                    ],
                },
                {
                    "id": "WP-CAL-2",
                    "source": "caldova-planning",
                    "source_version": "synthetic-1",
                    "subsystem": {
                        **copy.deepcopy(subsystem),
                        "rp_id": "RP-2026-001",
                        "rp_revision": 1,
                    },
                    "coverage": [],
                },
            ],
            "material_inventory": [
                {
                    "path": "attachments/service-review.html",
                    "role": "mockup",
                    "classification": "synthetic",
                    "sha256": "a" * 64,
                    "bytes": 0,
                    "mode": "0644",
                }
            ],
        }

    def signoff_for(self, package, disposition="rejected"):
        inventory = sorted(
            package["material_inventory"],
            key=lambda item: item["path"].encode("utf-8"),
        )
        raw = (
            json.dumps(inventory, ensure_ascii=False, indent=2, allow_nan=False)
            + "\n"
        ).encode("utf-8")
        result = {
            "role": "Synthetic business reviewer",
            "date": "2026-12-11T12:00:00Z",
            "disposition": disposition,
            "evidence": "synthetic-only",
            "rp_id": package["rp_id"],
            "rp_revision": package["revision"],
            "scope": package["handover_scope"],
            "material_inventory_sha256": hashlib.sha256(raw).hexdigest(),
        }
        readiness_order = (
            "integration-truth",
            "dev-per-tech-stack",
            "service-doubles",
            "synthetic-data",
            "ci-duration",
            "preview-affordability",
        )
        by_id = {
            item["id"]: {
                field: item[field]
                for field in ("id", "applicability", "role", "gap", "evidence")
            }
            for item in package.get("readiness", ())
        }
        canonical_readiness = [
            by_id[item_id] for item_id in readiness_order if item_id in by_id
        ]
        readiness_raw = (
            json.dumps(
                canonical_readiness,
                ensure_ascii=False,
                indent=2,
                allow_nan=False,
            )
            + "\n"
        ).encode("utf-8")
        if disposition == "approved":
            result["readiness_sha256"] = hashlib.sha256(readiness_raw).hexdigest()
        return result

    def export_request(self):
        approval = {
            "reviewer_role": "Synthetic transfer reviewer",
            "date": "2026-12-11T12:00:00Z",
            "evidence": "synthetic-only",
            "decision": "approved",
        }
        package_path = "requirements/RP-2026-001.json"
        attachment_path = "attachments/service-review.html"
        return {
            "schema": "frontier-requirements-export/1.0",
            "export_id": "sf2-p1-caldova",
            "created_at": "2026-12-11T12:00:00Z",
            "customer_scope": "Caldova synthetic service review",
            "evidence_kind": "synthetic",
            "package": package_path,
            "source_root": "originals",
            "baseline_root": "reviewed",
            "profile": "config/naming-profile.json",
            "attachments": [attachment_path],
            "sharing_review": {
                "customer_scope": "Caldova synthetic service review",
                "metadata_approved": copy.deepcopy(approval),
                "artifact_approvals": {
                    f"mockup:{attachment_path}": copy.deepcopy(approval),
                    f"package:{package_path}": copy.deepcopy(approval),
                },
            },
        }

    def prepare_export(self, root, package=None):
        root = Path(root)
        source = root / "originals"
        baseline = root / "reviewed"
        package = self.package() if package is None else package
        request = self.export_request()
        request["source_root"] = str(source)
        request["baseline_root"] = str(baseline)
        attachment = (
            b'<section id="service-review">Synthetic service review</section>\n'
        )
        package["material_inventory"] = [
            {
                "path": request["attachments"][0],
                "role": "mockup",
                "classification": "synthetic",
                "sha256": hashlib.sha256(attachment).hexdigest(),
                "bytes": len(attachment),
                "mode": "0644",
            }
        ]
        profile = json.loads(
            (
                Path(__file__).resolve().parents[1]
                / "plugin/skills/frontier-agent-identity/kit/config/naming-profile.json"
            ).read_text(encoding="utf-8")
        )
        package["naming_profile"] = {
            "profile_id": profile["profile_id"],
            "revision": profile["revision"],
        }
        for spelling, raw in (
            (request["package"], (json.dumps(package, ensure_ascii=False, indent=2) + "\n").encode()),
            (request["profile"], (json.dumps(profile, ensure_ascii=False, indent=2) + "\n").encode()),
            (request["attachments"][0], attachment),
        ):
            target = baseline / spelling
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
        for path in request["attachments"]:
            target = source / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(attachment)
        request_path = root / "request.json"
        request_path.write_text(
            json.dumps(request, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        return {
            "request_file": request_path,
            "request": request,
            "source": source,
            "baseline": baseline,
            "out": root / "Caldova-RP-r1",
            "receipt": root / "Caldova-RP-r1.receipt.json",
            "package": package,
            "profile": profile,
        }
