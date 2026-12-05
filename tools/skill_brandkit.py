#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Build/check the offline documentation reference, never customer/native branding."""
from __future__ import annotations

import argparse
import html
import json
import math
import os
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path
from types import ModuleType
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fe_lib import (  # noqa: E402
    ROOT, frontmatter, load_module, maturity_errors, maturity_fields,
    quoted_metadata_errors, sha256_bytes,
)

NATIVE = {
    "frontier-envisioning": "Rocket",
    "frontier-context-discovery": "DocumentSearch",
    "frontier-blueprint": "Organization",
    "frontier-solution-design": "BranchFork",
    "frontier-agent-identity": "PaintBrush",
    "frontier-value-case": "DataTrending",
    "frontier-process": "DataUsage",
    "frontier-agent-factory": "Box",
    "frontier-user-experience": "DesignIdeas",
}
GLYPHS = dict(zip(NATIVE, (
    "rocket", "database-search", "organization", "plug-connected", "contact-card",
    "data-trending", "task-list-ltr", "bot-add", "person-chat",
), strict=True))
SCRIPTS = "plugin/skills/frontier-agent-identity/kit/scripts"
GLYPH_PATH = f"{SCRIPTS}/glyphs/glyphs.json"
UPSTREAM = "https://github.com/microsoft/fluentui-system-icons"
NOTICE = """MIT License

Copyright (c) 2020 Microsoft Corporation

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
OPTIONAL = {"frontier-process", "frontier-agent-factory", "frontier-user-experience"}
LIMIT = 262144


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def _safe_path(path: Path) -> Path:
    """Inspect every existing ancestor without resolving away links/reparse points."""
    if ".." in path.parts:
        raise ValueError("path traversal is not permitted")
    path = path.absolute()
    for entry in (*reversed(path.parents), path):
        try:
            info = entry.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"symlink/reparse path refused: {entry.name}")
        if entry != path and not stat.S_ISDIR(info.st_mode):
            raise ValueError(f"non-directory parent refused: {entry.name}")
    return path


def _read(path: Path) -> bytes:
    path = _safe_path(path)
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > LIMIT:
        raise ValueError(f"nonregular/oversize input refused: {path.name}")
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError(f"oversize input refused: {path.name}")
    return data


def _object(value: Any, label: str) -> dict:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    return value


def skill_metadata(text: str, name: str, version: str) -> dict:
    if (not isinstance(text, str) or not isinstance(name, str) or name not in NATIVE
            or not isinstance(version, str) or version not in {"1.12.1", "1.12.2"}):
        raise ValueError("unsupported skill metadata input/version")
    block = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if block is None:
        raise ValueError(f"{name}: frontmatter missing")
    metadata = re.findall(r"(?ms)^metadata:\s*\n(.*?)(?=^\S|\Z)", block[1])
    if len(metadata) != 1:
        raise ValueError(f"{name}: exactly one owned metadata block required")
    for field in ("version", "maturity", "optional", "requires_preview_ack", "icon"):
        if len(re.findall(rf"(?m)^  {field}:", metadata[0])) != 1:
            raise ValueError(f"{name}: exactly one metadata {field} required")
    if len(re.findall(r"(?m)^name:", block[1])) != 1:
        raise ValueError(f"{name}: exactly one name required")
    fields = frontmatter(text)
    if fields.get("name") != name or fields.get("metadata.version") != version:
        raise ValueError(f"{name}: source name/version differs")
    result = maturity_fields(fields)
    errors = quoted_metadata_errors(text) + maturity_errors(name, dict(result, version=version))
    if result.get("optional") is not (name in OPTIONAL):
        errors.append(f"{name}: optionality differs from the nine-skill contract")
    # Shared frontmatter intentionally omits icons; extract this one owned string.
    icon = re.findall(r"(?m)^  icon:[ \t]*([^\r\n]*)\r?$", metadata[0])[0].strip()
    if len(icon) >= 2 and icon[0] == icon[-1] and icon[0] in "\"'":
        icon = icon[1:-1]
    if icon != NATIVE[name]:
        errors.append(f"{name}: native icon differs")
    if errors:
        raise ValueError("; ".join(errors))
    return dict(result, native_icon=icon)


def _trusted_raster(root: Path) -> ModuleType:
    relative = f"{SCRIPTS}/raster.py"
    # Alternate data roots cannot supply executable helpers. Only repository code runs.
    if _read(root / relative) != _read(ROOT / relative):
        raise ValueError("raster helper differs from the trusted repository helper")
    return load_module(ROOT / relative, "skill_reference_raster")


def render_assets(lib: dict, root: Path = ROOT) -> dict[str, bytes]:
    lib = _object(lib, "glyph library")
    if lib.get("schema") != "agent-glyphs/1.0" or type(lib.get("viewBox")) is not int or lib["viewBox"] != 24:
        raise ValueError("glyph library schema/grid differs")
    sources = _object(lib.get("sources"), "glyph sources")
    fluent = _object(sources.get("fluent"), "Fluent source")
    if fluent.get("license") != "MIT" or fluent.get("url") != UPSTREAM:
        raise ValueError("Fluent source/license is not verified MIT")
    glyphs = _object(lib.get("glyphs"), "glyph records")
    raster = _trusted_raster(root)
    validated = {}
    for name, key in GLYPHS.items():
        glyph = _object(glyphs.get(key), f"glyph {key}")
        paths = glyph.get("filled")
        if glyph.get("source") != "fluent" or not isinstance(paths, list) or not 1 <= len(paths) <= 16:
            raise ValueError(f"{key}: verified Fluent filled paths required")
        coverages = []
        for path in paths:
            if (not isinstance(path, str) or not path.strip() or len(path) > 16384
                    or re.fullmatch(r"[MmLlHhVvCcSsQqTtAaZz0-9eE+.,\s-]+", path) is None):
                raise ValueError(f"{key}: unsafe/empty/oversize path data")
            try:
                segments = raster.parse_path(path)
                if not segments or segments[0][0] != "M":
                    raise ValueError("path must begin with moveto")
                for segment in segments:
                    if any(not math.isfinite(value) or abs(value) > 10000 for value in segment[1:]):
                        raise ValueError("nonfinite/out-of-bounds path coordinates")
                polys = raster.flatten(path, transform=(4.0, 4.0, 48.0, 48.0))
                coverage = raster.fill_coverage(polys, 192, 192)
                if not any(value > 0 for value in coverage):
                    raise ValueError("path has no visible filled coverage")
            except ValueError as error:
                raise ValueError(f"{key}: invalid numerical path: {error}") from error
            coverages.append(coverage)
        validated[name] = (paths, coverages)
    assets = {}
    for name, (paths, coverages) in validated.items():
        canvas = raster.Canvas(192, 192, "#FFFFFF")
        for coverage in coverages:
            canvas.blend(coverage, "#000000")
        svg_paths = "".join(f'<path d="{html.escape(path, quote=True)}"/>' for path in paths)
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">'
            f"<title>{html.escape(name)} reference illustration</title>"
            '<rect width="192" height="192" fill="#FFFFFF"/>'
            f'<g transform="translate(48 48) scale(4)" fill="#000000">{svg_paths}</g></svg>\n'
        )
        assets[f"assets/{name}.svg"] = svg.encode("utf-8")
        assets[f"assets/{name}.png"] = canvas.png()
    for suffix in (".svg", ".png"):
        if len({data for name, data in assets.items() if name.endswith(suffix)}) != 9:
            raise ValueError(f"nine distinct {suffix} references required")
    return assets


def _catalogue(assets: bool = False) -> bytes:
    prefix = "../" if assets else ""
    wiki = "../../wiki" if assets else "../wiki"
    title = "Skill reference assets" if assets else "Nine-skill documentation reference"
    text = f"""# {title}

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI-assisted generator |
| Status | Reference; not brand approval or runtime acceptance |
| Scope | Nine documentation illustrations outside the plugin |
| References | [Wiki]({wiki}/README.md), [Manifest]({prefix}manifest.json), [Full MIT notice]({prefix}fluent-license.txt), [Assets]({"README.md" if assets else "assets/README.md"}) |

Neutral documentation illustrations: black filled glyphs on white 192 × 192
tiles, not a corporate palette or logo, customer identity kit, custom runtime
icon loader or Entra provisioning. Native Cowork metadata stays unchanged.
FinOps is source-only and absent from these nine registered-skill references.
The manifest records the inspected base, not assets in that historical commit.

Microsoft Fluent UI System Icons are MIT-licensed: Copyright (c) 2020 Microsoft
Corporation. Glyph retrieval was 2026-10-28; the upstream full licence was
observed on 2026-12-05. Retain the [complete notice]({prefix}fluent-license.txt).
[Upstream]({UPSTREAM}) · [Licence]({UPSTREAM}/blob/main/LICENSE).
Rendering uses the unchanged trusted standard-library Identity raster helper,
24-unit source grid, scale 4 and offset 48; no customer palette or wordmark.

Native keys and documentation glyphs are deliberately separate. DocumentSearch,
BranchFork, PaintBrush, DataUsage, Box and DesignIdeas have different illustrative
mappings below, not substitutions in native metadata. Factory uses Fluent
bot-add, never the Frontier-original box. Rocket, Organization and DataTrending
retain their concept through a named Fluent glyph; no unknown-icon fallback.

| Skill / semantic mapping | Native key (unchanged) | Documentation glyph | SVG | Actual PNG |
|---|---|---|---|---|
"""
    meanings = (
        "Start and orchestrate", "Cited information lookup", "Organisation model",
        "Architecture and interfaces", "Identity profile/card", "Value and trends",
        "Process steps", "Agent starter handover", "Role and conversation experience",
    )
    asset_prefix = "" if assets else "assets/"
    for (name, native), meaning in zip(NATIVE.items(), meanings, strict=True):
        text += (
            f"| [{name}]({wiki}/skills/{name}.md) — {meaning} | `{native}` | `{GLYPHS[name]}` | "
            f"[SVG]({asset_prefix}{name}.svg) | "
            f"![{name} reference illustration]({asset_prefix}{name}.png) |\n"
        )
    if assets:
        text += "\n[Reference catalogue](../README.md) · [Manifest](../manifest.json) · [Full notice](../fluent-license.txt)\n"
    return text.encode("utf-8")


def expected_files(root: Path = ROOT) -> dict[str, bytes]:
    root = _safe_path(root)
    source_paths = (
        GLYPH_PATH, f"{SCRIPTS}/raster.py", f"{SCRIPTS}/identity_lib.py",
        "tools/fe_lib.py", "plugin/package/manifest.json",
        *(f"plugin/skills/{name}/SKILL.md" for name in NATIVE),
    )
    inputs = {relative: _read(root / relative) for relative in source_paths}
    product = _object(json.loads(inputs["plugin/package/manifest.json"]), "product manifest")
    version = product.get("version")
    if not isinstance(version, str) or version not in {"1.12.1", "1.12.2"}:
        raise ValueError("product version is not the finite 1.12.1/1.12.2 source")
    registered = product.get("agentSkills")
    if (not isinstance(registered, list) or len(registered) != 9
            or any(not isinstance(row, dict) or set(row) != {"folder"} for row in registered)
            or [row["folder"] for row in registered] != [f"skills/{name}" for name in NATIVE]):
        raise ValueError("product must register exactly the nine native skill folders")
    metadata = {
        name: skill_metadata(inputs[f"plugin/skills/{name}/SKILL.md"].decode("utf-8"), name, version)
        for name in NATIVE
    }
    lib = _object(json.loads(inputs[GLYPH_PATH]), "glyph library")
    files = render_assets(lib, root)
    manifest = {
        "schema": "frontier-skill-brandkit/1.0", "version": version,
        "source_baseline": {
            "revision": "a1479f5792877ed06ebbe69d50797b026b69caa2",
            "role": "inspected base; no claim these generated assets existed in that commit",
        },
        "sources": {relative: sha256_bytes(data) for relative, data in inputs.items()},
        "license": {
            "spdx": "MIT", "copyright": "Copyright (c) 2020 Microsoft Corporation",
            "upstream_url": UPSTREAM, "license_url": f"{UPSTREAM}/blob/main/LICENSE",
            "observed": "2026-12-05", "glyph_retrieval": "2026-10-28",
            "path": "fluent-license.txt", "sha256": sha256_bytes(NOTICE.encode("utf-8")),
        },
        "render": {
            "method": "trusted-stdlib-raster", "style": "filled", "size": 192,
            "viewBox": 24, "scale": 4, "offset": 48,
            "foreground": "#000000", "background": "#FFFFFF",
        },
        "skills": [],
    }
    for name in NATIVE:
        row = dict(name=name, glyph=GLYPHS[name], source=f"plugin/skills/{name}/SKILL.md", **metadata[name])
        for kind in ("svg", "png"):
            path = f"assets/{name}.{kind}"
            row[kind] = {"path": path, "sha256": sha256_bytes(files[path]), "bytes": len(files[path])}
        manifest["skills"].append(row)
    files.update({
        "manifest.json": json_bytes(manifest), "fluent-license.txt": NOTICE.encode("utf-8"),
        "README.md": _catalogue(), "assets/README.md": _catalogue(assets=True),
    })
    return files


def _output_errors(out: Path, expected: dict[str, bytes]) -> list[str]:
    out = _safe_path(out)
    if not out.is_dir():
        return ["brandkit output directory is missing"]
    files = {}
    directories = set()
    for parent, dirs, names in os.walk(out, followlinks=False):
        for name in dirs:
            path = _safe_path(Path(parent) / name)
            directories.add(path.relative_to(out).as_posix())
        for name in names:
            path = Path(parent) / name
            files[path.relative_to(out).as_posix()] = _read(path)
    errors = []
    if directories != {"assets"}:
        errors.append("brandkit directory inventory differs")
    for name in sorted(expected.keys() - files.keys()):
        errors.append(f"missing brandkit file: {name}")
    for name in sorted(files.keys() - expected.keys()):
        errors.append(f"unexpected brandkit file: {name}")
    for name in sorted(files.keys() & expected.keys()):
        if files[name] != expected[name]:
            errors.append(f"brandkit bytes/hash differ: {name}")
    return errors


def build(root: Path, out: Path) -> None:
    out = _safe_path(out)
    if out.exists():
        raise ValueError(f"brandkit output exists: {out.name}")
    expected = expected_files(root)  # All source/metadata/path validation precedes any output.
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".brandkit-", dir=out.parent) as temporary:
        stage = Path(temporary)
        (stage / "assets").mkdir()
        for relative, data in expected.items():
            with (stage / relative).open("xb") as stream:
                stream.write(data)
        errors = _output_errors(stage, expected)
        if errors:
            raise ValueError("; ".join(errors))
        # Reserve exclusively, including against a destination created during staging.
        # Only our own reserved directory may be rolled back on publication failure.
        try:
            out.mkdir()
        except FileExistsError as error:
            raise ValueError(f"brandkit output exists: {out.name}") from error
        try:
            for entry in stage.iterdir():
                entry.rename(out / entry.name)
        except OSError:
            shutil.rmtree(out)
            raise


def check(root: Path, out: Path) -> list[str]:
    try:
        return _output_errors(out, expected_files(root))
    except (OSError, ValueError) as error:
        return [f"brandkit check refused: {error}"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "docs/brandkit")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.check:
            errors = check(ROOT, args.out)
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            print("brandkit check: 22 files verified; no files rewritten")
        else:
            build(ROOT, args.out)
            print("brandkit built: nine reference pairs and full MIT notice")
    except (OSError, ValueError) as error:
        print(f"brandkit refused: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
