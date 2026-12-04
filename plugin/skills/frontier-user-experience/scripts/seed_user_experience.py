#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Create a NEW deterministic authored UX draft from a normalised blueprint."""
import argparse
import json
import os
from pathlib import Path
import stat
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from user_experience_lib import UXError, seed_draft  # noqa: E402


class Parser(argparse.ArgumentParser):
    def error(self, _message):
        raise UXError("usage: supply the documented fixed arguments")


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def plain_path(value, *, missing=False):
    """Reject links/reparse points, device paths, aliases and nonordinary parents."""
    raw = os.fspath(value)
    path = Path(raw).absolute()
    if ("\x00" in raw or raw.replace("\\", "/").startswith("//") or ".." in path.parts
            or any(":" in p or p.endswith((" ", ".")) for p in path.parts[1:])):
        raise UXError("path: use an ordinary local path")
    for current in [*reversed(path.parents), path]:
        try:
            info = current.lstat()
        except FileNotFoundError:
            if current == path and missing:
                return path
            raise
        if (stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400
                or (current != path and not stat.S_ISDIR(info.st_mode))
                or not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode))):
            raise UXError("path: links and nonordinary file types are not supported")
    return path


def output_path(value, inputs):
    path = plain_path(value, missing=True)
    key = path.as_posix().casefold()
    for source in inputs:
        other = source.as_posix().casefold()
        if key == other or key.startswith(other + "/") or other.startswith(key + "/"):
            raise UXError("output: must not overlap an input")
    if os.path.lexists(path):
        raise UXError("output: destination already exists; choose a NEW destination")
    return path


def read_json(value):
    path = plain_path(value)
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode):
        raise UXError("input: expected an ordinary JSON file")

    def unique(pairs):
        result = {}
        for key, item in pairs:
            if key in result:
                raise UXError("input: duplicate JSON keys")
            result[key] = item
        return result

    def finite(_value):
        raise UXError("input: nonfinite JSON")

    with path.open("rb") as stream:
        if not os.path.samestat(info, os.fstat(stream.fileno())):
            raise UXError("input: file changed during validation")
        document = json.loads(stream.read().decode("utf-8-sig"), object_pairs_hook=unique, parse_constant=finite)
    if not isinstance(document, dict):
        raise UXError("input: expected a JSON object")
    return path, document


def failure(error):
    # Never echo exception strings: OS errors, JSON and UX paths can contain private text.
    if isinstance(error, DependencyError):
        message = ("UX dependency unavailable; install the frontier-blueprint sibling and "
                   "frontier-process when process content is requested")
    else:
        category = "input/output" if isinstance(error, (OSError, UnicodeError)) else "validation"
        message = f"UX {category} refused; check inputs and select a new ordinary destination"
    print(json.dumps({"status": "error", "error": message}))
    print(message, file=sys.stderr)
    return 2


class DependencyError(UXError):
    """A requested installed sibling capability is unavailable."""


def publish_files(destination, products, inputs, *, directory):
    """Stage privately, then exclusively reserve a NEW output; never replace/rollback.

    Every file is atomically linked from complete private bytes. For a bundle,
    a later I/O failure may leave a reserved partial directory; it is not reused
    or recursively removed. Existing caller directories are never owned.
    """
    destination = output_path(destination, inputs)
    with tempfile.TemporaryDirectory(prefix=".ux-", dir=destination.parent) as temporary:
        stage = Path(temporary)
        for name, raw in products.items():
            (stage / name).write_bytes(raw)
        # Recheck the entire publication plan after staging and before reservation.
        output_path(destination, inputs)
        if directory:
            destination.mkdir(mode=0o700)
            identity = destination.stat()
            for name in products:
                plain_path(destination)
                if not os.path.samestat(identity, destination.stat()):
                    raise UXError("output: reserved directory changed")
                os.link(stage / name, destination / name)
        else:
            os.link(stage / next(iter(products)), destination)


def main(argv=None) -> int:
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--blueprint", required=True)
    parser.add_argument("--out", required=True)
    try:
        args = parser.parse_args(argv)
        source, blueprint = read_json(args.blueprint)
        out = output_path(args.out, [source])
        draft = seed_draft(blueprint)
        publish_files(out, {"draft.json": encoded(draft)}, [source], directory=False)
    except (OSError, UnicodeError, json.JSONDecodeError, UXError) as error:
        return failure(error)
    print(json.dumps({"status": "draft", "missing": {
        "scope": "Confirm use cases, agents and user surface selection.",
        "actions": "Author proposed actions; none inferred.",
        "permissions": "Owner review of integration requirements is missing; no grants inferred.",
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
