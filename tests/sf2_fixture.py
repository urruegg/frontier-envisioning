# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Fresh synthetic Requirements Package contract fixtures for SF2 tests."""
from __future__ import annotations

import copy
import hashlib
import json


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
        return {
            "role": "Synthetic business reviewer",
            "date": "2026-12-11T12:00:00Z",
            "disposition": disposition,
            "evidence": "synthetic-only",
            "rp_id": package["rp_id"],
            "rp_revision": package["revision"],
            "scope": package["handover_scope"],
            "material_inventory_sha256": hashlib.sha256(raw).hexdigest(),
        }
