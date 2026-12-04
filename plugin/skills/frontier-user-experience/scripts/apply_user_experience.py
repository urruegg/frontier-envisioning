#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Validate authored UX against the original blueprint and emit a detached audience bundle."""
import copy
import importlib.util
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seed_user_experience import (  # noqa: E402
    DependencyError, Parser, encoded, failure, model_extent, output_path, publish_files,
    publish_paths as publish_paths, read_json, refuse_input_overlap as refuse_input_overlap,
)
from user_experience_lib import UXError, normalise  # noqa: E402
from user_experience_projection import project_customer, validate_customer_text  # noqa: E402


def blueprint_library():
    """Use the installed sibling, not repository tools or a reimplemented core scrub."""
    path = Path(__file__).resolve().parents[2] / "frontier-blueprint/scripts/build_blueprint.py"
    if not path.is_file():
        raise DependencyError("dependency: installed frontier-blueprint is required")
    previous = sys.path[:]
    try:
        sys.path.insert(0, str(path.parent))
        spec = importlib.util.spec_from_file_location("ux_blueprint", path)
        module = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(module)
        except ModuleNotFoundError as error:
            raise DependencyError("dependency: installed frontier-blueprint is incomplete") from error
    finally:
        sys.path[:] = previous
    return module


def apply(model, original, audience, core):
    """Validate first, detach the core-only base, project, then attach retained UX."""
    checked = normalise(model, original, publish=True)
    base = copy.deepcopy(original)
    base.pop("user_experience", None)  # Do not re-enter Task 3's future UX hook.
    report = core.Report()
    if isinstance(base.get("ontology"), dict) or base.get("ontology_feedback"):
        process = Path(core.__file__).resolve().parents[2] / "frontier-process/scripts/ontology_lib.py"
        if not process.is_file():
            raise DependencyError("dependency: requested frontier-process is unavailable")
    try:
        # Keep process/financial source refusals. No acknowledgement or new sources
        # can be supplied through these deliberately small UX model CLIs.
        core.agent_finops_preflight(base, audience=audience)
        if audience == "customer":
            base = core.customer_version(base, report)
    except ValueError as error:
        raise UXError("blueprint: source projection refused", code="BLUEPRINT_PROJECTION_REFUSED") from error
    if report.errors:
        raise UXError("blueprint: customer projection refused", code="BLUEPRINT_PROJECTION_REFUSED")
    base.setdefault("meta", {})["audience"] = audience
    if audience == "customer":
        retained = project_customer(checked, original, base)
    else:
        checked["meta"]["audience"] = audience
        retained = normalise(checked, base, publish=True)
    if retained is not None:
        base["user_experience"] = retained
    if audience == "customer":
        validate_customer_text(base, original, model=checked, projected_blueprint=base, retained=retained)
    summary = {"status": "ok", "audience": audience,
               "ux_status": "withheld" if retained is None else "retained",
               **model_extent(retained)}
    return base, retained, summary


def main(argv=None) -> int:
    parser = Parser(description=__doc__, allow_abbrev=False)
    for name in ("blueprint", "model", "out-dir"):
        parser.add_argument("--" + name, required=True)
    parser.add_argument("--audience", required=True, choices=("internal", "customer"))
    try:
        args = parser.parse_args(argv)
        bp_path, original = read_json(args.blueprint)
        model_path, model = read_json(args.model)
        inputs = [bp_path, model_path]
        out = output_path(args.out_dir, inputs)
        base, retained, summary = apply(model, original, args.audience, blueprint_library())
        products = {"blueprint.json": encoded(base)}
        if retained is not None:
            products["user-experience.normalized.json"] = encoded(retained)
        products["report.json"] = encoded(summary)
        publish_files(out, products, inputs, directory=True)
    except (OSError, UnicodeError, json.JSONDecodeError, UXError) as error:
        return failure(error)
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
