#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Create a NEW deterministic authored UX draft from a normalised blueprint."""
import argparse
from contextlib import ExitStack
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
        raise UXError("usage: supply the documented fixed arguments", code="USAGE")


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def model_extent(model):
    """Describe only the supplied audience-safe model, never its original extent."""
    if model is None:
        return {
            "scope": "unavailable", "counts": None, "gaps": None, "selected_surfaces": None,
            "warnings": ["UX content was withheld for customer sharing; original scope and gaps are unavailable."],
        }
    records = model["roles"] + model["scenarios"] + model["surface_recommendations"]
    gaps = list(dict.fromkeys([
        *model["meta"].get("gaps", []),
        *(gap for record in records for gap in record["gaps"]),
    ]))
    actions = sum(len(scenario["actions"]) for scenario in model["scenarios"])
    warnings = [limitation for profile in model["host_profiles"] for limitation in profile["limitations"]]
    if any(record["provenance"] == "hypothesis" for record in records):
        warnings.append("Retained hypotheses and named gaps still require evidence and owner review.")
    if model["scenarios"] and not actions:
        warnings.append("No actions are authored for these scenarios; none have been inferred.")
    return {
        "scope": "retained",
        "counts": {
            "roles": len(model["roles"]), "scenarios": len(model["scenarios"]), "actions": actions,
            "surface_recommendations": len(model["surface_recommendations"]),
            "host_profiles": len(model["host_profiles"]), "gaps": len(gaps),
        },
        "gaps": gaps,
        "selected_surfaces": sorted({row["surface"] for row in model["surface_recommendations"]
                                     if row["decision"] == "selected"}),
        "warnings": list(dict.fromkeys(warnings)),
    }


def plain_path(value, *, missing=False):
    """Reject links/reparse points, device paths, aliases and nonordinary parents."""
    raw = os.fspath(value)
    path = Path(raw).absolute()
    if ("\x00" in raw or raw.replace("\\", "/").startswith("//") or ".." in path.parts
            or any(":" in p or p.endswith((" ", ".")) for p in path.parts[1:])):
        raise UXError("path: use an ordinary local path", code="PATH_REFUSED")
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
            raise UXError("path: links and nonordinary file types are not supported", code="PATH_REFUSED")
    return path


def output_path(value, inputs):
    path = plain_path(value, missing=True)
    key = path.as_posix().casefold()
    for source in inputs:
        other = source.as_posix().casefold()
        if key == other or key.startswith(other + "/") or other.startswith(key + "/"):
            raise UXError("output: must not overlap an input", code="OUTPUT_REFUSED")
    if os.path.lexists(path):
        raise UXError("output: destination already exists; choose a NEW destination", code="OUTPUT_REFUSED")
    return path


def read_json(value):
    path = plain_path(value)
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode):
        raise UXError("input: expected an ordinary JSON file", code="PATH_REFUSED")

    def unique(pairs):
        result = {}
        for key, item in pairs:
            if key in result:
                raise UXError("input: duplicate JSON keys", code="INVALID_JSON")
            result[key] = item
        return result

    def finite(_value):
        raise UXError("input: nonfinite JSON", code="INVALID_JSON")

    with path.open("rb") as stream:
        if not os.path.samestat(info, os.fstat(stream.fileno())):
            raise UXError("input: file changed during validation", code="IO_ERROR")
        document = json.loads(stream.read().decode("utf-8-sig"), object_pairs_hook=unique, parse_constant=finite)
    if not isinstance(document, dict):
        raise UXError("input: expected a JSON object", code="INVALID_JSON")
    return path, document


DIAGNOSTICS = {
    "INVALID_MODEL": ("validation", "UX model validation refused",
                      "Correct schema fields, types, selection and named gaps in an internal working copy."),
    "PERSONA_BINDING": ("binding", "UX persona binding refused",
                        "Correct exact domain ID plus persona role against the original normalised blueprint; "
                        "resolve missing or duplicate matches explicitly and preserve authored UX IDs."),
    "BLUEPRINT_REFERENCE": ("reference", "UX canonical reference refused",
                            "Correct canonical blueprint, role, journey, use-case, agent and evidence references "
                            "against the original inputs; do not substitute another entity."),
    "ACTION_CONFIRMATION_REQUIRED": ("action-confirmation", "UX change proposal needs confirmation",
                                     "Author requires_confirmation=true for a propose-change action, or revise "
                                     "the proposed action; this is design data, not consent or execution."),
    "INVALID_JSON": ("input", "UX JSON input refused",
                     "Use UTF-8 JSON objects with unique keys and finite values; preserve the original input."),
    "IO_ERROR": ("input/output", "UX input/output operation refused",
                 "Check file availability, stable inputs and local filesystem support; preserve previous outputs."),
    "PATH_REFUSED": ("path", "UX path refused",
                     "Use ordinary local files and an existing parent directory, without links, reparse points or aliases."),
    "OUTPUT_REFUSED": ("output", "UX output destination refused",
                       "Choose a new destination outside all inputs; do not reuse or overwrite existing files or directories."),
    "USAGE": ("usage", "UX arguments refused",
              "Use --help for the documented fixed arguments; no force, live or consent bypass is supported."),
    "DEPENDENCY_UNAVAILABLE": ("dependency", "UX dependency unavailable",
                               "Install the frontier-blueprint sibling and frontier-process when process content is requested."),
    "PUBLICATION_INCOMPLETE": ("publication", "UX publication incomplete; partial data has no success receipt",
                               "Preserve the reserved partial directory for inspection; choose a new destination."),
    "BLUEPRINT_PROJECTION_REFUSED": ("projection", "UX Blueprint source projection refused",
                                     "Review original Blueprint financial/process source validation; preserve "
                                     "provenance and existing refusals. No financial permission is granted."),
    "CUSTOMER_TEXT_REFUSED": ("privacy", "UX customer text refused",
                              "Review sharing of restricted terms, local paths and copied withheld text in an internal working copy."),
}


def failure(error):
    # Only the allowlisted code selects output. Never echo exception strings,
    # IDs, schema error paths, filenames or caller-supplied diagnostic metadata.
    if isinstance(error, PublicationError):
        code = "PUBLICATION_INCOMPLETE"
    elif isinstance(error, DependencyError):
        code = "DEPENDENCY_UNAVAILABLE"
    elif isinstance(error, (json.JSONDecodeError, UnicodeError)):
        code = "INVALID_JSON"
    elif isinstance(error, OSError):
        code = "IO_ERROR"
    else:
        code = error.code if error.code in DIAGNOSTICS else "INVALID_MODEL"
    category, message, guidance = DIAGNOSTICS[code]
    details = {"status": "error", "category": category, "code": code, "error": message, "guidance": guidance}
    if code == "PUBLICATION_INCOMPLETE":
        details.update(publication_status="incomplete", success_receipt=False)
    print(json.dumps(details))
    print(f"{code}: {message}. {guidance}", file=sys.stderr)
    return 2


class DependencyError(UXError):
    """A requested installed sibling capability is unavailable."""


class PublicationError(UXError):
    """Reservation succeeded, but data/receipt publication did not complete."""


def publish_paths(products, inputs, *, report=None):
    """Stage a complete standalone plan, then link NEW files; the report is last.

    Unlike a directory bundle, these are existing Blueprint CLI destinations.
    No existing file is replaced, and no caller directory is rolled back.
    """
    plan = [(Path(path).absolute(), raw) for path, raw in products]
    sources = [Path(path).absolute() for path in inputs]
    source_keys = [path.as_posix().casefold() for path in sources]
    keys = [path.as_posix().casefold() for path, _ in plan]
    if len(keys) != len(set(keys)) or any(
        key.startswith(other + "/") for key in keys for other in keys if key != other
    ):
        raise UXError("output: overlapping destinations", code="OUTPUT_REFUSED")

    def fresh(path):
        key = path.as_posix().casefold()
        if any(key == other or key.startswith(other + "/") or other.startswith(key + "/")
               for other in source_keys):
            raise UXError("output: overlaps an input", code="OUTPUT_REFUSED")
        if os.path.lexists(path):
            raise UXError("output: choose NEW destinations", code="OUTPUT_REFUSED")
        ancestor = path.parent
        while not os.path.lexists(ancestor):
            ancestor = ancestor.parent
        if not plain_path(ancestor).is_dir():
            raise UXError("output: parent is not a directory", code="PATH_REFUSED")
        return ancestor

    def verify(path, staged, raw):
        plain_path(path)
        if not os.path.samestat(path.stat(), staged.stat()) or path.read_bytes() != raw:
            raise UXError("output: completed file changed", code="IO_ERROR")

    # Validate the WHOLE plan before even creating private staging directories.
    ancestors = [fresh(path) for path, _ in plan]
    report_path = Path(report).absolute() if report is not None else None
    published = []
    try:
        with ExitStack() as stack:
            staged = []
            for index, ((path, raw), ancestor) in enumerate(zip(plan, ancestors)):
                # Stage on the destination filesystem for an atomic hard link.
                directory = stack.enter_context(tempfile.TemporaryDirectory(prefix=".ux-", dir=ancestor))
                complete = Path(directory) / f"{index:04}.part"
                complete.write_bytes(raw)
                staged.append((path, complete, raw))
            for path, _, _ in staged:
                fresh(path)  # Recheck the entire plan after all staging succeeds.
            staged.sort(key=lambda item: item[0] == report_path)
            for path, complete, raw in staged:
                if path == report_path:
                    for item in published:
                        verify(*item)
                path.parent.mkdir(parents=True, exist_ok=True)
                output_path(path, sources)
                os.link(complete, path)  # Exclusive, complete bytes; never replace.
                published.append((path, complete, raw))
                verify(path, complete, raw)
            for item in published:
                verify(*item)
    except (OSError, UXError) as error:
        if published:
            raise PublicationError("publication incomplete") from error
        if isinstance(error, UXError):
            raise
        raise UXError("output: staging/publication refused", code="IO_ERROR") from error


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
            try:
                identity = destination.stat()
                # The receipt is the last exclusive atomic link, never a promise
                # made before all data files are present.
                for name in sorted(products, key=lambda name: (name == "report.json", name)):
                    plain_path(destination)
                    if not os.path.samestat(identity, destination.stat()):
                        raise UXError("output: reserved directory changed")
                    os.link(stage / name, destination / name)
            except (OSError, UXError) as error:
                raise PublicationError("publication incomplete") from error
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
    summary = model_extent(draft)
    summary["scope"] = "draft"
    summary["warnings"].append("New authored draft only; no user surface selection or permission grant is inferred.")
    print(json.dumps({**summary, "status": "draft", "missing": {
        "scope": "Confirm use cases, agents and user surface selection.",
        "actions": "Author proposed actions; none inferred.",
        "permissions": "Owner review of integration requirements is missing; no grants inferred.",
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
