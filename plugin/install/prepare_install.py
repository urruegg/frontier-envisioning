#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Read-only Frontier Envisioning package and whole-draft Cowork preflight.

Usage:
  python install/prepare_install.py --root <actual extracted root>
         --installed <read-only installed skills root>
  python install/prepare_install.py --root <actual extracted root>
         --staged-root <actual working directory> --installed <read-only installed root>

The explicit --root is mandatory and never substituted. Package mode checks
typed inventories, finite release profiles, names, versions, maturity, every
recursive file/hash and the 20-files-besides-root-SKILL.md budget. It emits no
save calls. Staged mode rechecks the package and all selected direct children
working/<name> against those recorded hashes before emitting any flat save
guidance. Unrelated working siblings and quarantined packages are not drafts.
Symlink/reparse paths, caches, temporary files and tree escapes are rejected.

stdout schema frontier-cowork-preflight/1.0 distinguishes package/staged
verification, exact installed inventory equality and migration blockers for
Frontier-owned folders absent from the selected finite profile.
Neither phase verifies installation or OneDrive sync; actual staging, host
saves/receipts and sync are outside Python. Equal installed versions mean
reinstall advice, not save success or Preview acknowledgement. Migration
blockers withhold every copy/save call and require human action; Python never
removes or migrates an installed folder.

Exit 0 = requested preflight passed; 1 = invalid bytes/schema/tree/staging;
2 = CLI usage or the explicit root's install inventory is absent. Expected
filesystem/JSON/validation errors are reported with phase/path reasons;
unexpected programming errors propagate. Standard library, offline, reads
only: no writes, environment/credential reads, network or host calls.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

PLUGIN = "frontier-envisioning"
DEFAULT_INSTALLED = "/mnt/user-config/skills"
RELEASE_SKILLS_1100 = frozenset("skills/" + name for name in (
    "frontier-envisioning",
    "frontier-context-discovery",
    "frontier-blueprint",
    "frontier-solution-design",
    "frontier-agent-identity",
    "frontier-value-case",
    "frontier-finops",
    "frontier-process",
))
RETAINED_SOURCE_1100 = frozenset()
RELEASE_SKILLS_1101 = RELEASE_SKILLS_1100
RETAINED_SOURCE_1101 = RETAINED_SOURCE_1100
RELEASE_SKILLS_1110 = frozenset("skills/" + name for name in (
    "frontier-envisioning",
    "frontier-context-discovery",
    "frontier-blueprint",
    "frontier-solution-design",
    "frontier-agent-identity",
    "frontier-value-case",
    "frontier-process",
    "frontier-agent-factory",
))
RETAINED_SOURCE_1110 = frozenset({"skills/frontier-finops"})
RELEASE_SKILLS_1111 = RELEASE_SKILLS_1110
RETAINED_SOURCE_1111 = RETAINED_SOURCE_1110
RELEASE_SKILLS_1120 = RELEASE_SKILLS_1111 | frozenset({"skills/frontier-user-experience"})
RETAINED_SOURCE_1120 = RETAINED_SOURCE_1111
RELEASE_SKILLS_1121 = RELEASE_SKILLS_1120
RETAINED_SOURCE_1121 = RETAINED_SOURCE_1120
RELEASE_SKILLS_1122 = RELEASE_SKILLS_1121
RETAINED_SOURCE_1122 = RETAINED_SOURCE_1121
RELEASE_SKILLS_1130 = RELEASE_SKILLS_1122 | frozenset({"skills/frontier-workspace"})
RETAINED_SOURCE_1130 = RETAINED_SOURCE_1122
RELEASE_SKILLS_200 = (
    RELEASE_SKILLS_1130 - {"skills/frontier-agent-factory"}
    | {"skills/frontier-software-factory"}
)
RETAINED_SOURCE_200 = RETAINED_SOURCE_1130
FINITE_SKILLS = {
    "1.10.0": (RELEASE_SKILLS_1100, RETAINED_SOURCE_1100),
    "1.10.1": (RELEASE_SKILLS_1101, RETAINED_SOURCE_1101),
    "1.11.0": (RELEASE_SKILLS_1110, RETAINED_SOURCE_1110),
    "1.11.1": (RELEASE_SKILLS_1111, RETAINED_SOURCE_1111),
    "1.12.0": (RELEASE_SKILLS_1120, RETAINED_SOURCE_1120),
    "1.12.1": (RELEASE_SKILLS_1121, RETAINED_SOURCE_1121),
    "1.12.2": (RELEASE_SKILLS_1122, RETAINED_SOURCE_1122),
    "1.13.0": (RELEASE_SKILLS_1130, RETAINED_SOURCE_1130),
    "2.0.0": (RELEASE_SKILLS_200, RETAINED_SOURCE_200),
}
VERSION_PATTERN = re.compile(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}")
NAME_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def frontmatter(p: Path) -> dict:
    text = p.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    out: dict = {}
    if not m:
        return out
    block = m.group(1)
    nm = re.search(r"(?m)^name:\s*(\S+)\s*$", block)
    if nm:
        out["name"] = nm.group(1).strip("'\"")
    ver = re.search(r"(?m)^\s+version:\s*['\"]?([0-9][\w.\-]*)['\"]?\s*$", block)
    if ver:
        out["version"] = ver.group(1)
    metadata = False
    for line in block.splitlines():
        if line and not line[0].isspace():
            metadata = line.startswith("metadata:")
        elif metadata:
            field = re.match(r"^\s+(maturity|optional|requires_preview_ack):\s*(.*?)\s*$", line)
            if field:
                value = field[2].strip("'\"")
                out[field[1]] = value == "true" if value in {"true", "false"} else value
    return out


def valid_relative(relative: object) -> bool:
    return (
        isinstance(relative, str) and bool(relative)
        and "\\" not in relative and ":" not in relative
        and all(part not in {"", ".", ".."} for part in relative.split("/"))
    )


def checked_stat(path: Path) -> os.stat_result:
    value = path.lstat()
    if stat.S_ISLNK(value.st_mode) or getattr(value, "st_file_attributes", 0) & 0x400:
        raise ValueError(f"{path}: symlink/reparse paths are not allowed")
    return value


def checked_directory(path: Path) -> Path:
    """Check the actual directory and every ancestor before resolving it."""
    path = path.absolute()
    if ".." in path.parts:
        raise ValueError(f"{path}: parent traversal is not allowed")
    for parent in (*reversed(path.parents), path):
        if not stat.S_ISDIR(checked_stat(parent).st_mode):
            raise ValueError(f"{parent}: expected a directory")
    return path.resolve()


def checked_child(root: Path, relative: str) -> Path:
    """Return an exact-named regular file; never follow a link or reparse point."""
    if not valid_relative(relative):
        raise ValueError(f"{relative!r}: invalid relative forward-slash path")
    current = checked_directory(root)
    parts = relative.split("/")
    for index, part in enumerate(parts):
        names = {child.name for child in current.iterdir()}
        if part not in names:
            if any(name.casefold() == part.casefold() for name in names):
                raise ValueError(f"{current / part}: wrong-case name; exact spelling required")
            raise FileNotFoundError(f"{current / part}: missing")
        current = current / part
        mode = checked_stat(current).st_mode
        if not (stat.S_ISREG(mode) if index == len(parts) - 1 else stat.S_ISDIR(mode)):
            raise ValueError(f"{current}: expected a regular file or parent directory")
    return current


def tree_hashes(base: Path) -> dict[str, str]:
    """Hash every actual recursive regular file, including caches; skip nothing."""
    base = checked_directory(base)
    hashes: dict[str, str] = {}

    def visit(directory: Path) -> None:
        for path in sorted(directory.iterdir()):
            relative = path.relative_to(base).as_posix()
            if not valid_relative(relative):
                raise ValueError(f"{path}: invalid relative forward-slash path")
            mode = checked_stat(path).st_mode
            if stat.S_ISDIR(mode):
                visit(path)
            elif stat.S_ISREG(mode):
                hashes[relative] = sha256(path)
            else:
                raise ValueError(f"{path}: expected a regular file or directory")

    visit(base)
    return hashes


def cache_or_temporary(relative: str) -> bool:
    parts = relative.casefold().split("/")
    return (
        any(part in {"__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache",
                     ".cache", ".git", ".venv", ".ds_store", "build", "dist"} for part in parts)
        or parts[-1].endswith(("~", ".pyc", ".pyo", ".tmp", ".temp", ".swp", ".swo", ".bak", ".new"))
    )


def inventory_differences(actual: dict[str, str], expected: dict[str, str], label: str) -> list[str]:
    problems = []
    for relative in sorted(expected.keys() - actual.keys()):
        problems.append(f"{label}/{relative}: missing recorded file")
    for relative in sorted(actual.keys() - expected.keys()):
        problems.append(f"{label}/{relative}: extra file not part of the release")
    for relative in sorted(actual.keys() & expected.keys()):
        if actual[relative] != expected[relative]:
            problems.append(f"{label}/{relative}: differs from the released file (checksum)")
    return problems


def skill_file_errors(base: Path, files: object, label: str, *, budget: bool = True) -> list[str]:
    """Validate all expected entries before any tree reads, then check actual bytes."""
    if not isinstance(files, dict):
        return [f"{label}: files inventory must be an object"]
    problems = []
    expected: dict[str, str] = {}
    if "SKILL.md" not in files:
        problems.append(f"{label}: files inventory must include root SKILL.md")
    for relative, digest in files.items():
        if not valid_relative(relative):
            problems.append(f"{label}: invalid relative forward-slash path {relative!r}")
        elif not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
            problems.append(f"{label}/{relative}: expected canonical lowercase SHA-256")
        else:
            expected[relative] = digest
    if problems:
        return problems
    try:
        actual = tree_hashes(base)
    except (OSError, ValueError) as error:
        return [f"{label}: cannot read regular file tree: {error}"]
    extras = len(actual) - int("SKILL.md" in actual)
    identity_profile = {
        "kit/config/naming-profile.json",
        "kit/config/naming-profile.schema.json",
        "kit/scripts/naming_profile.py",
    }
    exact_identity_profile = (
        base.name == "frontier-agent-identity"
        and identity_profile <= actual.keys()
        and identity_profile <= expected.keys()
        and actual.keys() == expected.keys()
    )
    software_factory_b1 = {
        "examples/caldova-capability-baseline.json",
        "references/capability-baseline-contract.md",
        "references/capability-baseline.schema.json",
        "scripts/capability_baseline.py",
    }
    try:
        exact_software_factory_2 = (
            base.name == "frontier-software-factory"
            and frontmatter(checked_child(base, "SKILL.md")).get("version") == "2.0.0"
            and software_factory_b1 <= actual.keys()
            and software_factory_b1 <= expected.keys()
            and actual.keys() == expected.keys()
        )
    except (OSError, ValueError):
        exact_software_factory_2 = False
    file_limit = 23 if exact_identity_profile or exact_software_factory_2 else 20
    if budget and extras > file_limit:
        problems.append(f"{label}: {extras} files besides root SKILL.md exceed the limit of {file_limit} "
                        f"({len(actual)} total files)")
    for relative in sorted(actual.keys() | expected.keys()):
        if cache_or_temporary(relative):
            problems.append(f"{label}/{relative}: cache/temporary file is not a shipped input")
    problems.extend(inventory_differences(actual, expected, label))
    return problems


def compare_installed(
    installed_root: Path, name: str, version: str, files: dict[str, str]
) -> tuple[str, str | None, bool | None, list[str]]:
    """Read metadata and every file; absent, different and unknown are distinct."""
    base = installed_root / name
    installed_version = None
    try:
        try:
            installed_root = checked_directory(installed_root)
        except FileNotFoundError:
            return "new", None, False, [f"{base}: installed skill is absent"]
        names = {path.name for path in installed_root.iterdir()}
        if name not in names:
            if any(other.casefold() == name.casefold() for other in names):
                raise ValueError(f"{base}: installed skill has wrong-case name")
            return "new", None, False, [f"{base}: installed skill is absent"]
        base = installed_root / name
        fields = frontmatter(checked_child(base, "SKILL.md"))
        candidate = fields.get("version")
        if fields.get("name") != name or not isinstance(candidate, str) or not VERSION_PATTERN.fullmatch(candidate):
            raise ValueError(f"{base}/SKILL.md: invalid installed name/version metadata")
        installed_version = candidate
        actual = tree_hashes(base)
        problems = inventory_differences(actual, files, str(base))
        if installed_version != version:
            problems.insert(0, f"{base}: installed version {installed_version} differs from package {version}")
        return ("reinstall" if installed_version == version else "update",
                installed_version, not problems, problems)
    except (OSError, ValueError) as error:
        return "unknown", installed_version, None, [f"{base}: installed state unreadable/invalid: {error}"]


def unsupported_inventory_version(version: object) -> bool:
    """Preserve legacy profiles; named finite distributions never inherit forward."""
    return (
        isinstance(version, str) and VERSION_PATTERN.fullmatch(version) is not None
        # Canonical digit strings compare numerically by length, then spelling.
        and tuple((len(part), part) for part in version.split(".")) >= (
            (1, "1"), (2, "10"), (1, "0"),
        )
        and version not in FINITE_SKILLS
    )


def skill_inventory_errors(
    version: str, registered: list[str], disk: list[str], *, source_tree: bool
) -> list[str]:
    if not all(isinstance(value, str) for value in [*registered, *disk]):
        return ["skill inventory folders must be strings"]
    listed, present = set(registered), set(disk)
    if version not in FINITE_SKILLS:
        if unsupported_inventory_version(version):
            return ["unsupported finite skill inventory version"]
        if not source_tree:
            return []
        expected, expected_disk = present, present
    else:
        expected, retained = FINITE_SKILLS[version]
        expected_disk = expected | retained if source_tree else expected
    problems = []
    if len(registered) != len(listed):
        problems.append("duplicate registered skill folder")
    for folder in sorted(expected - listed):
        problems.append(f"{folder} is not listed in manifest agentSkills")
    for folder in sorted(listed - expected):
        problems.append(f"{folder} is not a distributed skill for {version}")
    for folder in sorted(expected_disk - present):
        problems.append(f"{folder} is missing from the expected skill tree")
    for folder in sorted(present - expected_disk):
        problems.append(f"{folder} is unexpected in the skill tree")
    return problems


def installed_migration_report(installed_root: Path, version: str) -> list[dict]:
    """Report installed Frontier skills absent from the selected finite profile."""
    if version not in FINITE_SKILLS:
        return []
    expected = {Path(folder).name for folder in FINITE_SKILLS[version][0]}
    try:
        root = checked_directory(installed_root)
    except FileNotFoundError:
        return []
    except (OSError, ValueError) as error:
        return [{
            "name": "installed-root",
            "status": "requires_human_migration",
            "installed_version": None,
            "installed_equal": None,
            "installed_problems": [f"{installed_root}: installed root unreadable/invalid: {error}"],
            "target_version": version,
            "action": (
                "A person must inspect the installed root and restore safe read access or explicitly "
                f"migrate it for the finite {version} profile; this preflight never deletes it."
            ),
        }]
    rows = []
    try:
        entries = sorted(root.iterdir())
    except (OSError, ValueError) as error:
        return [{
            "name": "installed-root",
            "status": "requires_human_migration",
            "installed_version": None,
            "installed_equal": None,
            "installed_problems": [f"{installed_root}: installed root unreadable/invalid: {error}"],
            "target_version": version,
            "action": (
                "A person must inspect the installed root and restore safe read access or explicitly "
                f"migrate it for the finite {version} profile; this preflight never deletes it."
            ),
        }]
    for base in entries:
        if not base.name.casefold().startswith("frontier-"):
            continue
        try:
            if not stat.S_ISDIR(checked_stat(base).st_mode):
                continue
        except (OSError, ValueError) as error:
            rows.append({
                "name": base.name,
                "status": "requires_human_migration",
                "installed_version": None,
                "installed_equal": None,
                "installed_problems": [f"{base}: installed state unreadable/invalid: {error}"],
                "target_version": version,
                "action": (
                    "A person must inspect and explicitly migrate or remove this installed Frontier path "
                    f"before completing installation of the finite {version} profile; this preflight never deletes it."
                ),
            })
            continue
        if base.name in expected:
            continue
        installed_version = None
        problems = []
        try:
            fields = frontmatter(checked_child(base, "SKILL.md"))
            installed_version = fields.get("version")
            if fields.get("name") != base.name or not isinstance(installed_version, str):
                problems.append(f"{base}/SKILL.md: invalid installed Frontier skill name/version metadata")
            tree_hashes(base)
        except (OSError, ValueError) as error:
            problems.append(f"{base}: installed state unreadable/invalid: {error}")
        rows.append({
            "name": base.name,
            "status": "requires_human_migration",
            "installed_version": installed_version,
            "installed_equal": None,
            "installed_problems": problems,
            "target_version": version,
            "action": (
                "A person must inspect and explicitly migrate or remove this installed Frontier folder "
                f"before completing installation of the finite {version} profile; this preflight never deletes it."
            ),
        })
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True, help="folder the package was extracted to, e.g. working/frontier-plugin")
    ap.add_argument("--installed", default=DEFAULT_INSTALLED, help="the user's installed skills folder (read-only)")
    ap.add_argument("--staged-root", help="actual directory named working holding whole selected skill drafts")
    a = ap.parse_args(argv)
    result = {
        "schema": "frontier-cowork-preflight/1.0",
        "phase": "staged" if a.staged_root is not None else "package",
        "plugin": PLUGIN, "display_name": None, "version": None,
        "verified": False, "package_verified": False, "staged_verified": False,
        "installation": "not-verified", "onedrive_sync": "not-verified",
        "problems": [], "skills": [], "copy_calls": [], "preview_notice": "",
        "installed_migrations": [], "legacy_installed": [],
        "migration_required": False, "blockers": [],
        "after_install": "Do not install: resolve the reported preflight problems using the original release ZIP.",
    }
    problems: list[str] = result["problems"]
    try:
        root = checked_directory(Path(a.root))
        plan_file = checked_child(root, "install/plugin-install.json")
    except FileNotFoundError as error:
        problems.append(f"package {a.root}/install/plugin-install.json: not found; extract the whole ZIP: {error}")
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 2
    except (OSError, ValueError) as error:
        problems.append(f"package {a.root}: invalid/unreadable root or inventory: {error}")
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 1
    try:
        spec = json.loads(plan_file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        problems.append(f"package {plan_file}: unreadable or invalid JSON: {error}")
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 1
    if not isinstance(spec, dict):
        problems.append(f"package {plan_file}: installer inventory must be an object")
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 1
    result.update({key: spec.get(key) for key in ("plugin", "display_name", "version")})
    version = spec.get("version")
    rows = spec.get("skills")
    if spec.get("plugin") != PLUGIN:
        problems.append(f"package {plan_file}: this installer is for {PLUGIN}, not {spec.get('plugin')!r}")
    if not isinstance(version, str) or not VERSION_PATTERN.fullmatch(version):
        problems.append(f"package {plan_file}: version must be canonical X.Y.Z")
    elif unsupported_inventory_version(version):
        problems.append("unsupported finite skill inventory version")
    if not isinstance(rows, list) or not rows or not all(isinstance(row, dict) for row in rows):
        problems.append(f"package {plan_file}: installer skills must be a nonempty list of objects")
    if ("schema" in spec or isinstance(version, str) and version in FINITE_SKILLS) and (
        spec.get("schema") != "frontier-plugin-install/1.0"
    ):
        problems.append(f"package {plan_file}: unsupported installer inventory schema")
    prompts = spec.get("start_prompts", [])
    if not isinstance(prompts, list) or not all(isinstance(prompt, str) for prompt in prompts):
        problems.append(f"package {plan_file}: start_prompts must be a list of strings")
    if problems:
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 1

    if version in FINITE_SKILLS:
        try:
            skill_root = checked_directory(root / "skills")
            disk = []
            for path in sorted(skill_root.iterdir()):
                if stat.S_ISDIR(checked_stat(path).st_mode):
                    disk.append("skills/" + path.name)
                else:
                    problems.append(f"package {path}: unexpected file outside a skill folder")
            problems.extend(skill_inventory_errors(
                version, [row.get("folder") for row in rows], disk, source_tree=False
            ))
            manifest_file = checked_child(root, "manifest.json")
            manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
            if not isinstance(manifest, dict) or manifest.get("version") != version:
                problems.append("package manifest.json: release manifest version differs from the installer")
            else:
                entries = manifest.get("agentSkills")
                if not isinstance(entries, list) or not all(isinstance(row, dict) for row in entries):
                    problems.append("package manifest.json: agentSkills must be a list of objects")
                else:
                    problems.extend(skill_inventory_errors(
                        version, [row.get("folder") for row in entries], disk, source_tree=False
                    ))
        except (OSError, ValueError) as error:
            problems.append(f"package {root}: release manifest/skill tree missing or invalid: {error}")
        problems[:] = [reason if reason.startswith("package ") else f"package {root}: {reason}"
                       for reason in problems]

    installed_dir = Path(a.installed)
    skills_out: list[dict] = result["skills"]
    for sk in rows:
        name, folder, files = sk.get("name"), sk.get("folder"), sk.get("files")
        if not isinstance(name, str) or not NAME_PATTERN.fullmatch(name) or folder != f"skills/{name}":
            problems.append(f"package {root}: invalid skill name/folder {name!r}/{folder!r}")
            continue
        base = root / folder
        file_problems = skill_file_errors(base, files, f"package {base}")
        if file_problems:
            problems.extend(file_problems)
            continue
        try:
            fm = frontmatter(checked_child(root, f"{folder}/SKILL.md"))
        except (OSError, ValueError) as error:
            problems.append(f"package {base}/SKILL.md: unreadable/invalid: {error}")
            fm = {}
        if fm.get("name") != name:
            problems.append(f"package {base}/SKILL.md name {fm.get('name')!r} does not match {name!r}")
        if fm.get("version") != version:
            problems.append(f"package {base}/SKILL.md: version differs from package {version}")
        maturity = {}
        for key in ("maturity", "optional", "requires_preview_ack"):
            if key in sk:
                maturity[key] = sk[key]
                if key == "maturity" and sk[key] not in ("ga", "preview"):
                    problems.append(f"package {base}: unknown product maturity")
                elif key != "maturity" and type(sk[key]) is not bool:
                    problems.append(f"package {base}: {key} must be a boolean")
                if sk[key] != fm.get(key):
                    problems.append(f"package {base}: {key} metadata differs from SKILL.md")
        if name == "frontier-finops" and maturity != {
            "maturity": "preview", "optional": True, "requires_preview_ack": True,
        }:
            problems.append(f"package {base}: current FinOps must be optional Preview with acknowledgement required")
        if name in {"frontier-agent-factory", "frontier-software-factory"} and (
            maturity.get("maturity") != "preview"
            or maturity.get("optional") is not True
            or maturity.get("requires_preview_ack") is not False
        ):
            problems.append(f"package {base}: current Factory must be optional Preview without a cost acknowledgement gate")
        if name == "frontier-user-experience" and (
            maturity.get("maturity") != ("ga" if version in {"1.12.1", "1.12.2", "1.13.0", "2.0.0"} else "preview")
            or maturity.get("optional") is not True
            or maturity.get("requires_preview_ack") is not False
        ):
            problems.append(f"package {base}: current UX must retain its version's maturity, optionality and false financial acknowledgement")
        if name == "frontier-workspace" and (
            version not in {"1.13.0", "2.0.0"}
            or maturity.get("maturity") != "preview"
            or maturity.get("optional") is not True
            or maturity.get("requires_preview_ack") is not False
        ):
            problems.append(f"package {base}: Workspace must be optional Preview for its named version without a cost acknowledgement gate")
        if name not in {
            "frontier-finops", "frontier-agent-factory", "frontier-software-factory",
            "frontier-user-experience", "frontier-workspace",
        } and (
            maturity.get("maturity") != "ga"
            or type(maturity.get("optional")) is not bool
            or maturity.get("requires_preview_ack") is not False
        ):
            problems.append(f"package {base}: GA core must have explicit maturity and no Preview acknowledgement gate")
        if version in FINITE_SKILLS and name not in {
            "frontier-finops", "frontier-agent-factory", "frontier-software-factory",
            "frontier-user-experience", "frontier-workspace",
        }:
            if maturity.get("optional") is not (name == "frontier-process"):
                problems.append(f"package {base}: optional must be {name == 'frontier-process'}")
        status, inst_ver, equal, installed_problems = compare_installed(installed_dir, name, version, files)
        skills_out.append({"name": name, "source": None, "package_source": str(base),
                           "destination": f"skills/{name}", "files": len(files), "status": status,
                           "installed_version": inst_ver, "installed_equal": equal,
                           "installed_problems": installed_problems,
                           **maturity})

    result["installed_migrations"] = installed_migration_report(installed_dir, version)
    result["legacy_installed"] = [
        row for row in result["installed_migrations"]
        if row["name"] == "frontier-agent-factory"
    ]
    result["migration_required"] = bool(result["installed_migrations"])
    result["blockers"] = [
        (
            f"installed {row['name']}: requires human migration; it is absent from "
            f"the finite {version} profile"
            + (": " + "; ".join(row["installed_problems"]) if row["installed_problems"] else "")
        )
        for row in result["installed_migrations"]
    ]
    result["package_verified"] = not problems and bool(skills_out)
    if a.staged_root is not None and result["package_verified"]:
        try:
            given = Path(a.staged_root)
            if given.name != "working":
                raise ValueError(f"{given}: staged root must be named exactly working")
            working = checked_directory(given)
            if "working" not in {path.name for path in working.parent.iterdir()}:
                raise ValueError(f"{working}: staged root must be named exactly working")
            names = {path.name for path in working.iterdir()}
            for sk in rows:
                name = sk["name"]
                draft = working / name
                if name not in names:
                    problems.append(f"staged {draft}: missing exact direct child {name} (case-sensitive)")
                    continue
                draft = checked_directory(draft)
                if draft == root or draft in root.parents or root in draft.parents:
                    problems.append(f"staged {draft}: selected draft/package root overlap")
                    continue
                problems.extend(skill_file_errors(draft, sk["files"], f"staged {draft}"))
        except (OSError, ValueError) as error:
            problems.append(f"staged {a.staged_root}: invalid/unavailable draft directory: {error}")
        result["staged_verified"] = not problems
        if result["staged_verified"] and not result["migration_required"]:
            for sk in skills_out:
                sk["source"] = f'working/{sk["name"]}'
            result["copy_calls"] = [
                f'CopyArtifact(surface="user", source="{sk["source"]}", destination="{sk["destination"]}", '
                f'recursive=true, overwrite=true)  # expect copied={sk["files"]}'
                for sk in skills_out
            ]
    result["verified"] = result["package_verified"] and (
        a.staged_root is None or result["staged_verified"]
    ) and not result["migration_required"]
    notices = []
    if any(s.get("requires_preview_ack") is True for s in skills_out):
        notices.append(
            "Frontier FinOps is Preview; its grounding and model are not GA and need refinement. "
            "Installation is not acknowledgement of use; explicit acknowledgement is required before cost operations."
        )
    if any(s.get("name") == "frontier-software-factory" for s in skills_out):
        notices.append(
            "Software Factory is optional Preview, not GA. P1 Requirements Package export and P3 explicit legacy "
            "migration are active; legacy repository bootstrap remains unavailable pending an actual renamed "
            "receiver and T2 validation. Installation grants no source-transfer, review, repository, tenant or "
            "deployment permission. Actual Cowork validation is not performed."
        )
    elif any(s.get("name") == "frontier-agent-factory" for s in skills_out):
        notices.append(
            "Envisioning Agent Factory is optional Preview, not GA. Installation grants no source-transfer, "
            "review, repository, tenant or deployment permission. Actual Cowork validation is not performed."
        )
    if any(s.get("name") == "frontier-user-experience" for s in skills_out):
        ux_maturity = "ga" if version in {"1.12.1", "1.12.2", "1.13.0", "2.0.0"} else "preview"
        notices.append(
            f"User Experience is optional {'GA' if ux_maturity == 'ga' else 'Preview'}. "
            "GA is a product designation, not host or tenant acceptance. Model validation is not a complete showcase, "
            "tenant verification, sharing clearance or business-action permission."
        )
    if any(s.get("name") == "frontier-workspace" for s in skills_out):
        notices.append(
            "Workspace is optional Preview. Offline proposals do not create a host workspace, "
            "grant financial acknowledgement, certify access or permit sharing."
        )
    result["preview_notice"] = " ".join(notices)
    if result["migration_required"]:
        result["after_install"] = (
            "Do not save: package bytes may be valid, but installed Frontier skills outside "
            f"the finite {version} profile require explicit human migration or removal. "
            "This preflight never deletes or migrates installed folders, and installation "
            "and OneDrive sync are not verified."
        )
    elif result["verified"]:
        next_step = (
            "Package verified; authorised whole-draft staging and staged verification are required before any save. "
            if a.staged_root is None else
            "Package and staged whole drafts verified; use only actual authorised host saves. "
        )
        result["after_install"] = (
            next_step + "Installation and OneDrive sync are not verified. "
            "After actual host saves and verified sync, start a new Cowork chat and try: "
            + " | ".join(prompts)
        )
    print(json.dumps(result, ensure_ascii=False, indent=1))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
