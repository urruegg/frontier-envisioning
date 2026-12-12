#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Builds the Frontier Company Blueprint HTML and the agent identity kit together, in one step, and (with --value and
--finops) the business value case and the FinOps model.

Usage:
  python build_with_identity.py --data blueprint.json --out-dir <folder>
         [--brand brand.json | --theme <customer deck or template: .pptx .potx .docx .dotx .xlsx .thmx>]
         [--identity-config agent-identity.json --palette palette.json]
         [--prefix cal] [--po "D1=Sales,D2=Procurement"] [--envs DEV,TEST,PROD]
         [--audience internal|customer] [--html "<Customer> - Frontier Company Blueprint.html"]
         [--save-normalized blueprint.normalized.json] [--report build-report.json] [--no-png] [--no-identity]
         [--value value.json] [--finops finops.json]
         [--user-experience user-experience.json]

Steps (the identity steps run the frontier-agent-identity skill installed next to this skill):
  1. Brand: --brand as given, or the Office theme read from --theme; without either, the blueprint colours (flagged).
  2. Identity proposal: names, colours and glyphs seeded from the blueprint (skipped with --identity-config).
  3. Kit: names, icons per environment, cards, catalogue, scripts and pipelines; validated, tested and zipped.
  4. Blueprint: identity written into every agent; journey colours from the identity palette.
  5. Value and FinOps (when given): copied to <out-dir>/value-finops/, calculated (finops_calc.py, value_calc.py) and
     written into the blueprint (apply_finops.py, apply_value.py); the inputs are never changed.
  6. HTML: the blueprint with the Agent identity page below Agents, business value in Use cases and the FinOps page.
Prints a JSON summary. Customer builds certify private staged products before publication.
Requested customer components fail explicitly; the legacy internal identity fallback is retained.
"""
from __future__ import annotations

import argparse
import copy
import errno
import io
import importlib.util
import json
import os
import re
import stat
import subprocess  # nosec B404 - runs the plugin's own scripts with fixed arguments, never a shell
import sys
import tempfile
import unicodedata
import zipfile
from pathlib import Path
from contextlib import redirect_stdout

HERE = Path(__file__).resolve().parent
ID_SCRIPTS = HERE.parents[1] / "frontier-agent-identity" / "scripts"
FIN_SCRIPTS = HERE.parents[1] / "frontier-finops" / "scripts"
VAL_SCRIPTS = HERE.parents[1] / "frontier-value-case" / "scripts"
ONT_SCRIPTS = HERE.parents[1] / "frontier-process" / "scripts"


class IdentityError(Exception):
    pass


def run(script: Path, *args) -> tuple[int, str, str]:
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, str(script), *[str(x) for x in args]],  # nosec B603 - fixed local script, no shell
                       capture_output=True, text=True, check=False, env=env)
    return p.returncode, p.stdout, p.stderr


def summary_json(text: str):
    """The JSON object a script printed as its summary (the first '{' line that parses to the end)."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.lstrip().startswith("{"):
            try:
                return json.loads("\n".join(lines[i:]))
            except json.JSONDecodeError:
                continue
    return None


def slugify(s: str) -> str:
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("Ä", "Ae").replace("Ö", "Oe").replace("Ü", "Ue").replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "customer"


def identity_component(value):
    """Untrusted identity labels must be filename components, never paths."""
    if (not isinstance(value, str) or not value.strip() or value in {".", ".."}
            or any(c in '<>:"/\\|?*' or unicodedata.category(c) in {"Cc", "Cs"} for c in value)):
        raise IdentityError("Identity filenames require plain components without paths or control characters")
    return value


def identity_layout(a, out, short, slug):
    # Inspect supplied configuration before theme/seed/kit scripts run. The seed
    # command below pins the same documented 1.0.0 version explicitly.
    config = json.loads(Path(a.identity_config).read_text(encoding="utf-8")) if a.identity_config else None
    if config is not None and not isinstance(config, dict):
        raise IdentityError("Identity configuration must be an object")
    identity_component(short)
    identity_component(slug)
    version = identity_component(config.get("version", "1.0.0") if config is not None else "1.0.0")
    ver = identity_component(".".join(version.split(".")[:2]))
    kitname = identity_component(f"{slug}-agent-identity")
    bpiname = identity_component(f"{slug}-blueprint-identity.json")
    zipname = identity_component(f"{short} - agent identity package v{ver}")
    identity_component(zipname + ".zip")
    work = out / "identity"
    kit, bpi = work / kitname, work / bpiname
    files = [kit / "catalog.html", bpi, work / (zipname + ".zip")]
    targets = [work, kit, *files]
    if not a.identity_config:
        files += [work / "config/agent-identity.json", work / "config/palette.json", work / "config/seed-report.md"]
        targets += [work / "config", *files[-3:]]
    if a.theme and not a.brand:
        files.append(work / "brand.json")
        targets.append(files[-1])
    root = out.resolve()
    if any(not path.resolve().is_relative_to(root) for path in targets):
        raise IdentityError("Derived identity destination escapes its owned staging directory")
    inputs = [getattr(a, name, None) for name in ("data", "identity_config", "palette", "brand", "theme")]
    for source in (Path(p).resolve() for p in inputs if p):
        if source.is_relative_to(kit.resolve()) or any(source == target.resolve() for target in files):
            raise IdentityError("Derived identity destination aliases an input")
    return work, kit, bpi, zipname, config


def blueprint_library():
    spec = importlib.util.spec_from_file_location("wrapper_blueprint", HERE / "build_blueprint.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def blueprint_metadata(bp):
    meta = bp.get("meta", {})
    if not isinstance(meta, dict):
        raise ValueError("Blueprint metadata must be an object")
    return meta


def agent_finops_flags(a):
    """Forward only explicit current-invocation source/date/scope arguments."""
    if not (getattr(a, "agent_finops", None) or getattr(a, "agent_finops_review", None)):
        return []
    flags = []
    for path in getattr(a, "agent_finops", ()) or ():
        flags += ["--agent-finops", path]
    for path in getattr(a, "agent_finops_review", ()) or ():
        flags += ["--agent-finops-review", path]
    for flag, value in (("--as-of", getattr(a, "as_of", None)),
                        ("--customer-scope", getattr(a, "customer_scope", None))):
        if value is not None:
            flags += [flag, value]
    if getattr(a, "acknowledge_finops_preview", False) is True:
        flags.append("--acknowledge-finops-preview")
    return flags


def agent_finops_preflight(a, data, *, acknowledge_finops_preview=False):
    lib = blueprint_library()
    bp = lib.read_document(data)
    ux_path = getattr(a, "user_experience", None)
    a._ux_requested = ux_path is not None or "user_experience" in bp
    if ux_path is not None:
        if not isinstance(ux_path, str) or not ux_path.strip():
            raise ValueError("Requested user experience needs a nonempty model path")
        if "user_experience" in bp:
            raise ValueError("Ambiguous user experience sources; use embedded UX or --user-experience, not both")
        # Preserve the authored model, including falsey malformed values. Do not
        # validate raw agent names or scrub source ancestry before canonical IDs.
        lib.user_experience_library()
        bp["user_experience"] = lib.read_document(a.user_experience)
    blueprint_metadata(bp)
    bp = lib.software_factory_preflight(
        bp,
        allow_cached_board=True,
        audience=getattr(a, "audience", None)
        or str((bp.get("meta") or {}).get("audience", "internal")).lower(),
    )
    lib.validate_ontology_routes(bp)
    ontology = None
    if getattr(a, "ontology", None):
        ontology = lib.read_document(a.ontology)
        raw = dict(bp, ontology=ontology)
        lib.validate_ontology_routes(raw)
    baselines = getattr(a, "agent_finops", ()) or ()
    if getattr(a, "finops", None) and (baselines or "agent_finops" in bp):
        raise ValueError("ambiguous legacy/new financial sources: --finops and --agent-finops are mutually exclusive")
    common = {
        "baselines": baselines, "reviews": getattr(a, "agent_finops_review", ()) or (),
        "as_of": getattr(a, "as_of", None),
        "audience": getattr(a, "audience", None) or str((bp.get("meta") or {}).get("audience", "internal")).lower(),
        "customer_scope": getattr(a, "customer_scope", None),
        "acknowledge_finops_preview": acknowledge_finops_preview,
    }
    if baselines and getattr(a, "ontology", None) and acknowledge_finops_preview is True:
        original = copy.deepcopy(bp)
        original["ontology"] = ontology
        # Shared policy must see the ORIGINAL authored graph before the process
        # applier can drop an invalid consumer or reference. No output effects.
        lib.agent_finops_preflight(original, **common)
        bp = prepare_agent_ontology(bp, ontology)
    value = None
    if baselines and getattr(a, "value", None) and acknowledge_finops_preview is True:
        bp, value = prepare_agent_value(bp, lib.read_document(a.value))
    prepared = lib.agent_finops_preflight(bp, **common)
    if prepared is not None:
        prepared["value"] = value
    if a._ux_requested:
        # Core normalise detaches the UX-bearing source and normalises its base
        # first. The ordinary no-UX wrapper continues to receive its raw source.
        rep = lib.Report()
        bp = lib.normalise(prepared["blueprint"] if prepared is not None else bp, rep)
        if rep.errors:
            raise ValueError("Requested user experience Blueprint source validation refused")
        if prepared is not None:
            prepared["blueprint"] = bp
    return lib, bp, prepared


def value_library(name):
    path = VAL_SCRIPTS / f"{name}.py"
    if not path.is_file():
        raise ValueError("Requested value case requires frontier-value-case; install the skill next to frontier-blueprint")
    previous = sys.path[:]
    try:
        sys.path.insert(0, str(VAL_SCRIPTS))
        spec = importlib.util.spec_from_file_location(f"blueprint_{name}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path[:] = previous


def prepare_agent_value(bp, value):
    """Successor only: real ordinary value computation/application, before I/O."""
    calculator = value_library("value_calc")
    if calculator.has_finops_dependency(value):
        raise ValueError("Preview-derived value requires --finops with its legacy cost source; "
                         "new agent baselines cannot replace it")
    document = copy.deepcopy(value)
    applied = copy.deepcopy(bp)
    try:
        document["results"] = calculator.run(document, None, acknowledge_finops_preview=True)
        value_library("apply_value").apply(applied, document, acknowledge_finops_preview=True)
        json.dumps(document, allow_nan=False)
    except (ValueError, KeyError, TypeError):
        raise ValueError("Requested value preflight refused: invalid input or calculation") from None
    return applied, document


def prepare_agent_ontology(bp, ontology):
    if ontology.get("schema") != "frontier-ontology/1.0":
        raise ValueError("unsupported ontology source namespace")
    if not (ONT_SCRIPTS / "apply_ontology.py").is_file():
        raise ValueError("Requested ontology requires frontier-process; install it next to frontier-blueprint")
    previous = sys.path[:]
    try:
        sys.path.insert(0, str(ONT_SCRIPTS))
        spec = importlib.util.spec_from_file_location("finops_process_apply", ONT_SCRIPTS / "apply_ontology.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        rep = module.Rep()
        result = module.apply(copy.deepcopy(bp), copy.deepcopy(ontology), rep)
        if rep.errors:
            raise ValueError("Agent FinOps ontology source preflight refused: invalid process model")
        return result
    finally:
        sys.path[:] = previous


def agent_finops_destinations(out, prepared, audience):
    work = out / "agent-finops"
    names = []
    if audience != "customer":
        names += [f"source-{i:03}.json" for i in range(1, len(prepared["sources"]) + 1)]
        names += [f"review-{i:03}.json" for i in range(1, len(prepared["reviews"]) + 1)]
    for i in range(1, len(prepared["sources"]) + 1):
        names += [f"report-{i:03}.json", f"report-{i:03}.md"]
    return [work / name for name in names]


def write_agent_finops(out, prepared, view, audience):
    """Customer folders contain ONLY projected DTOs, never raw working sources."""
    lib = prepared["library"]
    documents = {}
    if audience != "customer":
        for kind, values in (("source", prepared["sources"]), ("review", prepared["reviews"])):
            for i, value in enumerate(values, 1):
                documents[f"{kind}-{i:03}.json"] = lib._json_text(value)
    for i, report in enumerate(view["records"], 1):
        documents[f"report-{i:03}.json"] = lib._json_text(report)
        documents[f"report-{i:03}.md"] = lib.render_markdown(report)
    work = out / "agent-finops"
    work.mkdir(parents=True, exist_ok=True)
    for name, text in documents.items():
        with (work / name).open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(text)


def successor_inputs(a):
    return [getattr(a, name, None) for name in (
        "data", "value", "ontology", "identity_config", "palette", "brand", "theme", "user_experience"
    )] + list(a.agent_finops) + list(a.agent_finops_review)


def snapshot_user_experience_inputs(a, lib, bp, private_work):
    """Pin all requested sources before building any component in private staging."""
    documents = {}
    for attribute in ("identity_config", "palette", "brand", "value", "finops", "ontology"):
        source = getattr(a, attribute, None)
        if source:
            documents[attribute] = json.dumps(lib.read_document(source), ensure_ascii=False, allow_nan=False).encode("utf-8")
    if a.theme:
        documents["theme"] = Path(a.theme).read_bytes()
    documents["data"] = json.dumps(bp, ensure_ascii=False, allow_nan=False).encode("utf-8")
    for attribute, content in documents.items():
        suffix = Path(a.theme).suffix if attribute == "theme" else ".json"
        path = private_work / (attribute + "-snapshot" + suffix)
        path.write_bytes(content)
        setattr(a, attribute, str(path))
    # The validated model is now embedded in the pinned Blueprint. Later value
    # preflights must not mistake the same invocation for two author sources.
    a.user_experience = None


def successor_output_preflight(a, inputs, html_name):
    """Reserve a new publication tree; source paths are always read-only."""
    out = Path(a.out_dir)
    if out.exists() and not out.is_dir():
        raise ValueError("Agent FinOps output directory is not available")
    if Path(html_name).name != html_name or html_name in {".", ".."}:
        raise ValueError("Blueprint HTML name must be a filename inside the new output directory")
    for source in (Path(p) for p in inputs if p):
        if source.resolve().is_relative_to(out.resolve()) or source.absolute().is_relative_to(out.absolute()):
            raise ValueError("Agent FinOps inputs must not be inside the reserved output directory")


def publish_successor(a, lib, private_work, summary, inputs):
    """Publish only after ALL components pass, with a complete collision plan.

    Raw source/identity/value intermediates never escape private working storage.
    Identity products were generated from a customer-projected seed; ordinary
    Blueprint intermediates are projected separately AFTER financial validation.
    """
    stage, out = private_work / "artifacts", Path(a.out_dir)
    customer = (summary.get("agent_finops") or {}).get("audience") == "customer"
    ux_requested = "user_experience" in summary
    value_copy = stage / "value-finops" / "value-source.json"
    plan = []
    for path in sorted(stage.rglob("*")):
        if not path.is_file() or (customer and path == value_copy):
            continue
        content = path.read_bytes()
        if customer and path.suffix == ".json":
            document = lib.read_document(path)
            if document.get("schema") == "frontier-blueprint/1.0":
                rep = lib.Report()
                document = lib.customer_version(document, rep)
                if rep.errors:
                    raise ValueError("Customer intermediate projection refused")
                content = (json.dumps(document, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        plan.append((out / path.relative_to(stage), content))
    for name, target in (("normalized.json", a.save_normalized), ("report.json", a.report)):
        if target:
            path = private_work / name
            document = lib.read_document(path)
            if name == "report.json":
                document["out"] = str(out / summary["html_name"])
                if a.save_normalized:
                    document["normalized"] = str(a.save_normalized)
                else:
                    document.pop("normalized", None)
            plan.append((Path(target), (json.dumps(document, ensure_ascii=False, indent=1) + "\n").encode("utf-8")))
    lib.agent_finops_output_paths(inputs, [path for path, _ in plan])
    for path, _ in plan:
        if path.exists() or any(parent.exists() and not parent.is_dir() for parent in path.parents):
            raise ValueError("Agent FinOps publication destination exists or is unavailable; select new outputs")
    # No public directories or files exist before the entire plan is validated.
    # UX requests reserve new outputs, never reuse a stale selected-label cache.
    # Publish receipts last. An OS failure leaves an explicit partial publication,
    # not a success or a rollback which deletes an arbitrary caller directory.
    if ux_requested:
        plan.sort(key=lambda item: 2 if a.report and item[0] == Path(a.report)
                  else 1 if item[0].name == "report.json" else 0)
    touching = False
    try:
        if ux_requested:
            out.mkdir(parents=True, exist_ok=False)
            touching = True
        for path, content in plan:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                touching = True
                stream.write(content)
            if ux_requested and path.read_bytes() != content:
                raise ValueError("Published UX component bytes differ")
    except (OSError, ValueError):
        if ux_requested and touching:
            raise CustomerPublicationIncomplete("UX publication incomplete; preserve target") from None
        raise

    def public_paths(value):
        if isinstance(value, dict):
            return {key: public_paths(child) for key, child in value.items()}
        if isinstance(value, list):
            return [public_paths(child) for child in value]
        if isinstance(value, str) and value.startswith(str(stage)):
            return str(out) + value[len(str(stage)):]
        return value

    summary = public_paths(summary)
    summary.pop("html_name", None)
    if customer:
        if summary.get("value_finops"):
            summary["value_finops"]["value"] = None
        if summary.get("value"):
            summary["value"].pop("out", None)
        if summary.get("identity"):
            missing = summary["identity"].get("without_identity")
            if isinstance(missing, list):
                summary["identity"]["without_identity"] = len(missing)
    print(json.dumps(summary, indent=1, ensure_ascii=False))


def blueprint_agent_ids(bp):
    ids = set()
    for domain in bp.get("domains", []):
        team = list(domain.get("agents", []))
        if isinstance(domain.get("orchestrator"), dict):
            team.append(domain["orchestrator"])
        ids.update(agent["id"] for agent in team if agent.get("id"))
        data = domain.get("data_agent")
        if isinstance(data, dict) and data.get("name"):
            ids.add(data.get("id") or f"{domain['id']}-DATA")
    return ids


def customer_actor_references(lib, bp, projected):
    """Ask the shared actor policy which exact IDs/names are restricted."""
    before, after = copy.deepcopy(bp), copy.deepcopy(projected)
    for document in (before, after):
        for domain in lib.as_list(document.get("domains")):
            data = domain.get("data_agent")
            if isinstance(data, dict) and data.get("name") and not data.get("id"):
                # The identity APIs use this existing implicit data-agent ID.
                data["id"] = f"{domain['id']}-DATA"
    refs = set()
    for domain in lib.as_list(before.get("domains")):
        team = [domain.get("orchestrator"), domain.get("data_agent"), *lib.as_list(domain.get("agents"))]
        for actor in team:
            if isinstance(actor, dict) and isinstance(actor.get("id"), str):
                refs.update(ref for ref in (actor["id"], actor.get("name")) if isinstance(ref, str) and ref)
    # A supported reference container lets the shared policy determine which
    # exact IDs/names are restricted; this is not a second actor policy.
    probe = after
    probe["use_cases"] = [{"agents": sorted(refs)}]
    lib.project_agent_references(before, probe, lib.Report())
    kept = {ref.casefold() for ref in probe["use_cases"][0]["agents"]}
    return {ref.casefold() for ref in refs if ref.casefold() not in kept}


def customer_identity_history(lib, bp, document):
    """Withhold whole restricted entries; never redact or invent history."""
    if "changelog" not in document:
        return
    history = document["changelog"]
    if not isinstance(history, list):
        raise ValueError("Identity history must be a list of entries")
    for entry in history:
        if (not isinstance(entry, dict)
                or any(not isinstance(entry.get(key), str) or not entry[key].strip()
                       for key in ("version", "date"))
                or not isinstance(entry.get("items"), list)
                or any(not isinstance(item, str) for item in entry["items"])):
            raise ValueError("Identity history entry is malformed")
    rep = lib.Report()
    projected = lib.customer_version(bp, rep)
    if rep.errors:
        raise ValueError("Customer history source projection refused")
    restricted = customer_actor_references(lib, bp, projected)
    for entry in history:
        text = "\n".join(entry["items"]).casefold()
        if any(re.search(r"(?<![\w-])" + re.escape(ref) + r"(?![\w-])", text) for ref in restricted):
            entry["internal"] = True
    # Also honour existing visibility/citation restrictions before checking
    # retained input citations. Restricted records are withheld as a whole.
    wrapper = {"evidence": bp.get("evidence", []), "history_input": {"changelog": history}}
    projected_history = lib.customer_version(wrapper, lib.Report())
    document["changelog"] = projected_history["history_input"]["changelog"]


def customer_identity_input(lib, bp, document):
    """Check actual identity citations, then reuse the Blueprint projection.

    Identity configuration has a root evidence REGISTER (id/title records);
    agent evidence and src/content_src are citations. Agent audience is a
    persona field, not the configuration's customer-sharing metadata.
    """
    if not isinstance(document, dict):
        raise ValueError("Identity input must be an object")
    safe = {e["id"] for e in bp.get("evidence", []) if e.get("visibility") == "customer"}
    private = {e["id"] for e in bp.get("evidence", []) if e.get("visibility") == "internal"}
    document = copy.deepcopy(document)
    if document.get("schema") == "frontier-agent-identity/1.0":
        if any(not isinstance(document.get(key, {}), dict) for key in ("customer", "source")):
            raise ValueError("Identity customer and source metadata must be objects")
        customer_identity_history(lib, bp, document)

    def check(value, *, root=False):
        if isinstance(value, dict):
            if "visibility" in value and value["visibility"] not in ("internal", "customer"):
                raise ValueError("Identity visibility is malformed")
            if "internal" in value and not isinstance(value["internal"], bool):
                raise ValueError("Identity internal flag is malformed")
            if value.get("internal") is True or value.get("visibility") == "internal":
                if root:
                    raise ValueError("Identity input is internal-only")
                return
            citations = {key: value[key] for key in ("src", "content_src") if key in value}
            register = []
            if "evidence" in value:
                for item in lib.as_list(value["evidence"]):
                    if isinstance(item, dict) and "id" in item and root:
                        if not isinstance(item["id"], str) or not item["id"].strip():
                            raise ValueError("Identity evidence register is malformed")
                        if item["id"] in private:
                            item["internal"] = True
                        register.append(item)
                    else:
                        citations.setdefault("evidence", []).append(item)
            error = lib.question_error(dict(citations, q="Identity citation"))
            if error:
                raise ValueError("Identity citations are malformed")
            refs = set(lib.src_ids(citations.get("src"))) | set(lib.src_ids(citations.get("content_src")))
            refs |= {item["source"] if isinstance(item, dict) else item
                     for item in citations.get("evidence", [])}
            if not refs <= safe:
                raise ValueError("Identity input needs customer-safe resolved citations")
            for key, child in value.items():
                if key == "internal_notes":
                    continue
                if key == "evidence" and register:
                    for item in register:
                        check(item)
                else:
                    check(child)
        elif isinstance(value, list):
            for child in value:
                check(child)

    check(document, root=True)
    rep = lib.Report()
    wrapper = {"meta": {"internal_terms": bp.get("meta", {}).get("internal_terms", [])},
               "evidence": bp.get("evidence", []), "identity_input": document}
    result = lib.customer_version(wrapper, rep).get("identity_input")
    if rep.errors or result is None:
        raise ValueError("Identity input cannot be projected")
    result["audience"] = "customer"
    return result


def prepare_customer_identity(a, lib, bp, private_work):
    rep = lib.Report()
    projected = lib.customer_version(copy.deepcopy(bp), rep)
    if rep.errors:
        raise ValueError("Customer blueprint projection refused")
    a._customer_history_blueprint = bp
    seed = private_work / "identity-seed.json"
    seed.write_text(json.dumps(projected, ensure_ascii=False, allow_nan=False), encoding="utf-8", newline="\n")
    schemas = {"identity_config": "frontier-agent-identity/1.0",
               "palette": "frontier-agent-palette/1.0", "brand": "frontier-brand/1.0"}
    for attribute, schema in schemas.items():
        source = getattr(a, attribute, None)
        if not source:
            continue
        document = lib.read_document(source)
        if document.get("schema") != schema:
            raise ValueError("Unsupported identity input schema")
        if attribute == "identity_config":
            agents = document.get("agents")
            if not isinstance(agents, list) or any(not isinstance(row, dict) for row in agents):
                raise ValueError("Identity configuration needs agent objects")
            allowed, original = blueprint_agent_ids(projected), blueprint_agent_ids(bp)
            # Drop known withheld agents BEFORE checking their private citations.
            # Flagged records are removed by customer_version itself.
            document["agents"] = [row for row in agents if row.get("id") not in original - allowed]
        document = customer_identity_input(lib, bp, document)
        if attribute == "identity_config":
            if any(row.get("id") not in original for row in document["agents"]):
                raise ValueError("Identity configuration references an unknown blueprint agent")
            if document.get("customer", {}).get("name") != projected["meta"].get("customer"):
                raise ValueError("Identity customer does not match the projected blueprint")
            source_metadata = document.setdefault("source", {})
            if source_metadata.get("blueprint") not in (None, projected["meta"].get("id")):
                raise ValueError("Identity blueprint reference does not match")
            source_metadata.update(blueprint=projected["meta"].get("id"), audience="customer")
        path = private_work / f"customer-{attribute}.json"
        path.write_text(json.dumps(document, ensure_ascii=False, allow_nan=False), encoding="utf-8", newline="\n")
        setattr(a, attribute, str(path))
    if a.theme and not a.brand:
        extracted = private_work / "theme-brand.json"
        code, _, _ = run(ID_SCRIPTS / "read_office_theme.py", a.theme, "--out", extracted,
                         "--customer", projected["meta"].get("customer", ""),
                         "--short", projected["meta"].get("short", "Customer"))
        if code:
            raise ValueError("Requested customer theme extraction failed")
        document = customer_identity_input(lib, bp, lib.read_document(extracted))
        if document.get("schema") != "frontier-brand/1.0":
            raise ValueError("Unsupported extracted brand schema")
        extracted.write_text(json.dumps(document, ensure_ascii=False, allow_nan=False),
                             encoding="utf-8", newline="\n")
        a.brand, a.theme = str(extracted), None
    return seed


def financial_blueprint_with_identity(lib, original, identity_data, private_work):
    """Copy ONLY projected identity onto original, authoritative financial ancestry."""
    raw = copy.deepcopy(original)
    projected = lib.read_document(identity_data)
    if "identity" in projected:
        raw["identity"] = copy.deepcopy(projected["identity"])
    public = {domain["id"]: domain for domain in projected.get("domains", [])}
    for domain in raw.get("domains", []):
        safe = public.get(domain["id"], {})
        team = {agent["id"]: agent for agent in safe.get("agents", [])}
        if isinstance(safe.get("orchestrator"), dict):
            team[safe["orchestrator"]["id"]] = safe["orchestrator"]
        for agent in list(domain.get("agents", [])) + (
                [domain["orchestrator"]] if isinstance(domain.get("orchestrator"), dict) else []):
            if "identity" in team.get(agent.get("id"), {}):
                agent["identity"] = copy.deepcopy(team[agent["id"]]["identity"])
        if isinstance(domain.get("data_agent"), dict) and "identity" in safe.get("data_agent", {}):
            domain["data_agent"]["identity"] = copy.deepcopy(safe["data_agent"]["identity"])
    path = private_work / "financial-blueprint-with-identity.json"
    path.write_text(json.dumps(raw, ensure_ascii=False, allow_nan=False), encoding="utf-8", newline="\n")
    return path


class CustomerPublicationIncomplete(ValueError):
    pass


class CustomerDirectoryProtection:
    """Publication-scoped directory handles, not a pathname-check fallback.

    Windows: CreateFileW OPEN_EXISTING, FILE_LIST_DIRECTORY, READ-only sharing,
    BACKUP_SEMANTICS | OPEN_REPARSE_POINT; FileAttributeTagInfo/FileIdInfo
    validate the actual handle (including 128-bit IDs for ReFS).
    POSIX: directory-FD-relative open/mkdir/stat with O_NOFOLLOW.
    """
    def __init__(self):
        self.directories = {}
        self.files = {}
        self.windows = os.name == "nt"
        if self.windows:
            import ctypes
            from ctypes import wintypes

            self.ctypes = ctypes

            class Attributes(ctypes.Structure):
                _fields_ = [("attributes", wintypes.DWORD), ("tag", wintypes.DWORD)]

            class Identity(ctypes.Structure):
                _fields_ = [("volume", ctypes.c_ulonglong), ("identifier", ctypes.c_ubyte * 16)]

            self.Attributes, self.Identity = Attributes, Identity
            try:
                dll = ctypes.WinDLL("kernel32", use_last_error=True)
                self.create = dll.CreateFileW
                self.information = dll.GetFileInformationByHandleEx
                self.close_handle = dll.CloseHandle
            except (AttributeError, OSError):
                raise OSError("Native Windows directory protection is unavailable") from None
            self.create.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                                    wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
            self.create.restype = wintypes.HANDLE
            self.information.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD]
            self.information.restype = wintypes.BOOL
            self.close_handle.argtypes = [wintypes.HANDLE]
            self.close_handle.restype = wintypes.BOOL
        elif (os.name != "posix" or not all(hasattr(os, key) for key in ("O_DIRECTORY", "O_NOFOLLOW"))
              or any(fn not in os.supports_dir_fd for fn in (os.open, os.mkdir, os.stat))
              or os.stat not in os.supports_follow_symlinks):
            raise OSError("Customer publication requires native directory protection")

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        error = None
        # Attempt EVERY close, even if an earlier close fails. Never delete a
        # destination to compensate for a failed close or incomplete publication.
        for handle, _ in reversed(list(self.directories.values())):
            try:
                self._close(handle)
            except OSError as failure:
                error = error or failure
        self.directories.clear()
        if error is not None:
            raise error

    def _close(self, handle):
        if self.windows:
            if not self.close_handle(handle):
                raise self.ctypes.WinError(self.ctypes.get_last_error())
        else:
            os.close(handle)

    def _windows_information(self, handle):
        attributes, identity = self.Attributes(), self.Identity()
        for kind, value in ((9, attributes), (18, identity)):
            if not self.information(handle, kind, self.ctypes.byref(value), self.ctypes.sizeof(value)):
                raise self.ctypes.WinError(self.ctypes.get_last_error())
        if (not attributes.attributes & 0x10 or attributes.attributes & 0x400
                or attributes.tag or not identity.volume or not any(identity.identifier)):
            raise OSError("Customer directory handle is reparse, incomplete or unsupported")
        return identity.volume, bytes(identity.identifier)

    def _directory(self, path):
        if self.windows:
            # FILE_LIST_DIRECTORY (ordinary ACL, not backup privileges).
            # Runtime-verified: metadata-only access 0/READ_ATTRIBUTES does NOT
            # enforce sharing against rename. LIST_DIRECTORY with READ-only
            # sharing denies delete/rename AND write-capable reparse mutation.
            handle = self.create(str(path), 1, 1, None, 3, 0x02000000 | 0x00200000, None)
            if handle == self.ctypes.c_void_p(-1).value:
                raise self.ctypes.WinError(self.ctypes.get_last_error())
            try:
                identity = self._windows_information(handle)
            except BaseException:
                self._close(handle)
                raise
        else:
            flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)
            if path.parent == path:
                handle = os.open(str(path), flags)
            else:
                handle = os.open(path.name, flags, dir_fd=self.directories[path.parent][0])
            try:
                info = os.fstat(handle)
                if not stat.S_ISDIR(info.st_mode) or not info.st_ino:
                    raise OSError("Customer directory handle is not a supported directory")
                identity = info.st_dev, info.st_ino
            except BaseException:
                self._close(handle)
                raise
        return handle, identity

    def directory(self, path, *, create=False, new=False, touching=None):
        path = Path(path).absolute()
        for current in reversed((path, *path.parents)):
            if current in self.directories:
                if new and current == path:
                    raise OSError("Customer publication directory already exists")
                continue
            try:
                handle, identity = self._directory(current)
            except OSError as error:
                missing = (getattr(error, "winerror", None) in (2, 3) if self.windows
                           else isinstance(error, FileNotFoundError))
                if not create or not missing or current.parent == current:
                    raise
                if not self.windows:
                    raise OSError("POSIX public directories require prepared atomic publication")
                if touching:
                    touching()
                current.mkdir()
                # Open the newly created object WITHOUT following a replacement
                # reparse point/link. Its already-pinned parent cannot redirect.
                handle, identity = self._directory(current)
            else:
                if new and current == path:
                    self._close(handle)
                    raise OSError("Customer publication directory already exists")
            self.directories[current] = handle, identity
        return self.directories[path][0]

    def write(self, path, content):
        path = Path(path).absolute()
        parent = self.directories[path.parent][0]
        if self.windows:
            # All lexical ancestors remain pinned through this ACTUAL Path.open.
            with path.open("xb") as stream:
                stream.write(content)
        else:
            fd = os.open(path.name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
                         | getattr(os, "O_CLOEXEC", 0), 0o666, dir_fd=parent)
            try:
                stream = os.fdopen(fd, "wb")
            except BaseException:
                os.close(fd)
                raise
            with stream:
                stream.write(content)
                info = os.fstat(stream.fileno())
                self.files[path] = info.st_dev, info.st_ino

    def verify(self):
        for path, (handle, identity) in self.directories.items():
            if self.windows:
                if self._windows_information(handle) != identity:
                    raise OSError("Customer directory identity changed")
            else:
                if path.parent == path:
                    info = os.stat(str(path), follow_symlinks=False)
                else:
                    info = os.stat(path.name, dir_fd=self.directories[path.parent][0], follow_symlinks=False)
                if not stat.S_ISDIR(info.st_mode) or (info.st_dev, info.st_ino) != identity:
                    raise OSError("Customer publication namespace changed")
        if not self.windows:
            for path, identity in self.files.items():
                info = os.stat(path.name, dir_fd=self.directories[path.parent][0], follow_symlinks=False)
                if not stat.S_ISREG(info.st_mode) or (info.st_dev, info.st_ino) != identity:
                    raise OSError("Customer publication file was replaced")


class CustomerPosixPublication:
    """Prepare complete branches privately; atomically publish held identities.

    The private root is owner-only storage, not isolation from other processes
    with the same UID. Missing public branches are never mkdir/open-adopted.
    No writes follow a branch's no-replace move, and no copy/rename fallback
    substitutes for unavailable native semantics or mismatched mount identity.
    """
    def __init__(self, protection, private_work, plan, out, touching):
        import ctypes

        if protection.windows or sys.platform != "linux":
            raise OSError("Native atomic customer publication is unavailable")
        self.p, self.touching = protection, touching
        self.private = Path(os.path.abspath(private_work))
        self.out = Path(os.path.abspath(out))
        self.plan = [(Path(os.path.abspath(path)), content) for path, content in plan]
        self.stage = self.private / "publication"
        self.branches, self.units = {}, []
        self.sealed = self.published = False
        private_fd = self.p.directory(self.private)
        info = os.fstat(private_fd)
        if info.st_uid != os.geteuid() or info.st_mode & 0o077:
            raise OSError("Trusted private customer storage is unavailable")
        try:
            self.libc = ctypes.CDLL(None, use_errno=True)
            self.rename = self.libc.renameat2
        except (AttributeError, OSError):
            raise OSError("Native atomic customer publication is unavailable") from None
        self.ctypes = ctypes
        self.rename.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int,
                                ctypes.c_char_p, ctypes.c_uint]
        self.rename.restype = ctypes.c_int

    def _move(self, source_fd, source, target_fd, target):
        self.ctypes.set_errno(0)
        if self.rename(source_fd, os.fsencode(source), target_fd, os.fsencode(target), 1) != 0:
            number = self.ctypes.get_errno() or errno.EIO
            raise OSError(number, "Native atomic customer publication failed")

    def _private_dir(self, path, mode=0o777):
        if self.sealed or not path.is_relative_to(self.stage):
            raise ValueError("Private export preparation is closed")
        parent_fd = self.p.directories[path.parent][0]
        os.mkdir(path.name, mode, dir_fd=parent_fd)
        self.p.directory(path)

    def _anchor(self, target):
        parent = target.parent
        for current in reversed((parent, *parent.parents)):
            if current == self.out:
                try:
                    os.stat(current.name, dir_fd=self.p.directories[current.parent][0],
                            follow_symlinks=False)
                except FileNotFoundError:
                    return current
                raise ValueError("Customer output must remain unused")
            try:
                self.p.directory(current)
            except FileNotFoundError:
                return current
        return None

    def prepare(self):
        if self.sealed:
            raise ValueError("Private export already prepared")
        targets = {path for path, _ in self.plan}
        if (len(targets) != len(self.plan)
                or any(parent in targets for path in targets for parent in path.parents)):
            raise ValueError("Customer output paths conflict")
        grouped = {}
        for path, content in self.plan:
            anchor = self._anchor(path)
            if anchor is None:
                self.units.append(("file", path, content))
            else:
                if anchor not in grouped:
                    grouped[anchor] = []
                    self.units.append(("branch", anchor, None))
                grouped[anchor].append((path, content))
        self._private_dir(self.stage, 0o700)
        for index, (anchor, entries) in enumerate(grouped.items()):
            source = self.stage / f"branch-{index:03}"
            self._private_dir(source)
            self.branches[anchor] = source
            for path, content in entries:
                target = source / path.relative_to(anchor)
                directory = source
                for name in target.relative_to(source).parts[:-1]:
                    directory /= name
                    if directory not in self.p.directories:
                        self._private_dir(directory)
                self.p.write(target, content)
        stage_fd = self.p.directories[self.stage][0]
        filesystem = self._filesystem(stage_fd)
        for _, target, _ in self.units:
            if self._filesystem(self.p.directories[target.parent][0]) != filesystem:
                raise OSError(errno.EXDEV, "Customer export requires the same filesystem")
        self._probe(stage_fd)
        self.p.verify()
        self.sealed = True

    def _filesystem(self, fd):
        try:
            text = Path(f"/proc/self/fdinfo/{fd}").read_text(encoding="ascii")
            values = [line.split(":", 1)[1].strip()
                      for line in text.splitlines() if line.startswith("mnt_id:")]
            if len(values) != 1 or not values[0].isdecimal() or int(values[0]) <= 0:
                raise ValueError("Incomplete native mount identity")
            return os.fstat(fd).st_dev, int(values[0])
        except (OSError, ValueError, UnicodeError):
            raise OSError("Native filesystem identity is unavailable") from None

    def _probe(self, fd):
        os.mkdir("probe-a", 0o700, dir_fd=fd)
        os.mkdir("probe-b", 0o700, dir_fd=fd)
        try:
            self._move(fd, "probe-a", fd, "probe-b")
        except FileExistsError:
            pass
        else:
            raise OSError("Native no-replace semantics are unavailable")
        self._move(fd, "probe-a", fd, "probe-c")

    def publish(self):
        if not self.sealed or self.published:
            raise ValueError("Customer export is not publishable")
        self.published = True
        for kind, target, content in self.units:
            self.p.verify()
            if kind == "file":
                self.touching()
                self.p.write(target, content)
            else:
                source = self.branches[target]
                self._move(self.p.directories[self.stage][0], source.name,
                           self.p.directories[target.parent][0], target.name)
                self.touching()
                # Preserve the held PRIVATE objects, never reopen public paths
                # to acquire fresh snapshots after publication.
                for cache in (self.p.directories, self.p.files):
                    moved = {}
                    for old, value in list(cache.items()):
                        if old.is_relative_to(source):
                            moved[target / old.relative_to(source)] = value
                            del cache[old]
                    cache.update(moved)
            self.p.verify()


def customer_destination_links(path):
    """Reject observable links/reparse points without resolving through them.

    Path checks are not atomic no-follow directory handles: another writer can
    still race the check and the OS call. Recheck each publication boundary and
    never infer ownership for automatic cleanup.
    """
    path = Path(path).absolute()
    for candidate in (path, *path.parents):
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("Customer destination links or reparse ancestors are not allowed")


def customer_output_preflight(a, inputs, html_name):
    out = Path(a.out_dir)
    targets = [out / html_name, a.save_normalized, a.report]
    for path in targets:
        if path:
            customer_destination_links(path)
    if out.exists() or out.is_symlink():
        raise ValueError("Customer output must be a new unused directory")
    identity_component(html_name)
    for source in (Path(p) for p in inputs if p):
        if source.resolve().is_relative_to(out.resolve()):
            raise ValueError("Customer output cannot contain an input")
    lib = blueprint_library()
    if getattr(a, "_ux_requested", False):
        ux = lib.user_experience_library()
        sources = [Path(source).resolve() for source in inputs if source]
        for target in [out, *(Path(path) for path in targets if path)]:
            ux.refuse_input_overlap(target.resolve(), sources)
    lib.agent_finops_output_paths(inputs, targets)
    if any(Path(p).exists() or Path(p).is_symlink() for p in targets if p):
        raise ValueError("Customer output destination already exists")


def customer_forbidden(bp, projected, *, lib=None):
    ids = customer_actor_references(lib or blueprint_library(), bp, projected)
    ids |= {e["id"] for e in bp.get("evidence", [])} - {e["id"] for e in projected.get("evidence", [])}

    def questions(document):
        rows = list(document.get("open_questions", []))
        for domain in document.get("domains", []):
            for values in domain.get("discovery", {}).values():
                rows.extend(values if isinstance(values, list) else [values])
        return {row["id"] for row in rows if isinstance(row, dict) and row.get("id")}

    ids |= questions(bp) - questions(projected)
    terms = [str(term) for term in bp.get("meta", {}).get("internal_terms", []) if str(term)]
    return sorted(ref.casefold() for ref in ids), terms


def check_customer_bytes(name, content, ids, terms, private_roots=()):
    """Secondary sentinel/reference check, not DLP or permission to share."""
    text = name + "\n" + content.decode("utf-8", errors="ignore")
    views = [text.casefold()]
    # Candidate HTML/JSON can contain JSON string literals, including escaped
    # separators and Unicode escapes. Decode for checking only; never rewrite.
    # HTML/JS quotes need not form a JSON document. Try every quoted start so
    # an unrelated earlier quote cannot consume an embedded JSON path literal.
    for match in re.finditer(r'(?=("(?:[^"\\]|\\.)*"))', text):
        try:
            views.append(json.loads(match.group(1)).casefold())
        except ValueError:
            continue
    if any(term.casefold() in view for view in views for term in terms):
        raise ValueError("Restricted customer content detected")
    if any(re.search(r"(?<![\w-])" + re.escape(ref.casefold()) + r"(?![\w-])", view)
           for view in views for ref in ids):
        raise ValueError("Restricted customer reference detected")
    roots = {re.sub(r"[\\/]+", "/", str(root).casefold()).rstrip("/") for root in private_roots}
    for view in views:
        canonical = re.sub(r"[\\/]+", "/", view)
        if any(re.search(re.escape(root) + r"(?![\w.-])", canonical) for root in roots):
            raise ValueError("Private staging path detected in customer artefact")


def customer_kit_paths(config):
    """Only the current kit builder's supporting files and generated products."""
    kit_source = ID_SCRIPTS.parent / "kit"
    paths = {p.relative_to(kit_source).as_posix() for folder in ("scripts", "pipelines")
             for p in (kit_source / folder).rglob("*")
             if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}
    paths.update({
        "config/agent-identity.schema.json", "config/agent-identity.json", "config/palette.json",
        "config/naming-profile.json", "config/naming-profile.schema.json",
        "brand/palette.css", "README.md", "CHANGELOG.md", "THIRD-PARTY-NOTICES.md", "catalog.html",
        "github/instructions/agent-identity.instructions.md",
        "docs/naming-convention.md", "docs/color-schema.md", "docs/icons-and-visuals.md",
        "docs/harness-integration.md", "docs/evidence.md", "docs/agent-identity-catalog.md",
    })
    for name in ("agent-family", "mvp-identity-sheet", "colour-schema"):
        paths.update(f"visuals/{name}.{extension}" for extension in ("svg", "png"))
    suffixes = {""} | {"-" + identity_component(env["name"]).lower() for env in config["environments"]}
    for agent in config["agents"]:
        folder = "agents/" + identity_component(agent["derived"]["slug"]) + "/identity/"
        paths.update(folder + name for name in ("identity.json", "outline.svg", "outline-32.png", "card.svg", "card.png"))
        for suffix in suffixes:
            paths.update(folder + name for name in (
                f"icon{suffix}.svg", f"color-192{suffix}.png", f"color-32{suffix}.png"))
    return paths


def publish_customer(a, lib, private_work, summary, original, inputs):
    """Certify ALL candidate bytes in private storage, then write exclusively.

    The existing projection is the primary policy. ZIP/tree consistency and
    restricted sentinel scans are secondary certification checks. No public
    pathname ownership is inferred, and no automatic public cleanup is safe.
    """
    stage, out = private_work / "artifacts", Path(a.out_dir)
    rep = lib.Report()
    projected = lib.customer_version(copy.deepcopy(original), rep)
    if rep.errors:
        raise ValueError("Customer projection refused")
    allowed = blueprint_agent_ids(projected)
    ids, terms = customer_forbidden(original, projected, lib=lib)
    private_roots = (private_work.absolute(), private_work.resolve())
    html_name = summary["html_name"]
    customer_output_preflight(a, inputs, html_name)
    files = {}
    for path in sorted(stage.rglob("*")):
        info = path.lstat()
        if path.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("Customer candidate links are not allowed")
        name = path.relative_to(stage).as_posix()
        check_customer_bytes(name, b"", ids, terms, private_roots)
        if stat.S_ISREG(info.st_mode):
            files[name] = path.read_bytes()
        elif not stat.S_ISDIR(info.st_mode):
            raise ValueError("Customer candidate must be a regular file")
    if html_name not in files:
        raise ValueError("Customer HTML is missing")

    def json_bytes(document):
        return (json.dumps(document, ensure_ascii=False, allow_nan=False, indent=1) + "\n").encode("utf-8")

    def blueprint_bytes(content, *, already_customer=False):
        document = json.loads(content)
        if not isinstance(document, dict) or document.get("schema") != "frontier-blueprint/1.0":
            raise ValueError("Unsupported customer Blueprint artefact")
        if already_customer and blueprint_metadata(document).get("audience") != "customer":
            raise ValueError("Customer Blueprint metadata is inconsistent")
        # The derivative DTO was produced AFTER authoritative source checks.
        # customer_version deliberately refuses to treat it as a new source.
        view = document.pop("agent_finops", None)
        ux_present = "user_experience" in document
        ux_view = document.pop("user_experience", None)
        if view is not None and (not isinstance(view, dict) or view.get("audience") != "customer"):
            raise ValueError("Customer financial projection metadata is inconsistent")
        report = lib.Report()
        document = lib.customer_version(document, report)
        if report.errors:
            raise ValueError("Customer intermediate projection refused")
        if view is not None:
            document["agent_finops"] = view
        if ux_present:
            # A staged DTO is not a new author source. Re-certify it against the
            # ORIGINAL graph and this genuinely projected base, not its scrubbed
            # citations. Never reintroduce raw UX into an identity/value copy.
            if "user_experience" not in original:
                raise ValueError("Unexpected customer user experience")
            ux = lib.user_experience_library()
            expected = ux.project_customer(original["user_experience"], original, document)
            retained_matches = expected is not None and ux_view == expected
            authored_matches = ux_view == original["user_experience"]
            if not (retained_matches or (not already_customer and authored_matches)):
                raise ValueError("Customer user experience projection is inconsistent")
            if expected is not None:
                document["user_experience"] = expected
        if not blueprint_agent_ids(document) <= allowed:
            raise ValueError("Customer Blueprint references an unknown agent")
        return json_bytes(document)

    def config_check(content):
        document = json.loads(content)
        if customer_identity_input(lib, original, document) != document:
            raise ValueError("Customer identity configuration is not fully projected")
        if (document.get("schema") != "frontier-agent-identity/1.0"
                or document.get("audience") != "customer"
                or document.get("source", {}).get("audience") != "customer"
                or document.get("source", {}).get("blueprint") != projected["meta"].get("id")
                or document.get("customer", {}).get("name") != projected["meta"].get("customer")
                or not {row["id"] for row in document["agents"]} <= allowed):
            raise ValueError("Customer identity metadata or references are inconsistent")
        return document

    if "user_experience" in summary:
        # Certify the actual embedded DTO as well as the JSON sidecar. A copied
        # private label or a stale selection must not escape in otherwise valid
        # HTML simply because it has no longer got a private evidence citation.
        embedded = re.findall(rb'^<script type="application/json" id="bp-data">(.*?)</script>',
                              files[html_name], re.S | re.M)
        if len(embedded) != 1:
            raise ValueError("Customer Blueprint embedded data is missing or ambiguous")
        document = json.loads(embedded[0])
        if (("user_experience" in document) != ("user_experience" in projected)
                or document.get("user_experience") != projected.get("user_experience")):
            raise ValueError("Customer HTML user experience projection is inconsistent")
        blueprint_bytes(embedded[0], already_customer=True)

    products = {html_name}
    identity = summary.get("identity")
    if identity:
        kit = Path(identity["kit"]).relative_to(stage).as_posix()
        archive_name = Path(identity["zip"]).relative_to(stage).as_posix()
        bpi = Path(identity["blueprint_data"]).relative_to(stage).as_posix()
        # Paths from the real current layout, not arbitrary auxiliary subtrees.
        if (kit != f"identity/{slugify(projected['meta'].get('short') or projected['meta']['customer'].split()[0])}-agent-identity"
                or Path(archive_name).parent.as_posix() != "identity"
                or Path(bpi).parent.as_posix() != "identity"):
            raise ValueError("Customer identity layout is inconsistent")
        identity_component(Path(archive_name).name)
        config_name = kit + "/config/agent-identity.json"
        cfg = config_check(files[config_name])
        expected = customer_kit_paths(cfg)
        kit_files = {name[len(kit) + 1:]: content for name, content in files.items() if name.startswith(kit + "/")}
        if not set(kit_files) <= expected:
            raise ValueError("Unknown customer kit auxiliary file")
        for name, content in kit_files.items():
            if name.endswith("/identity/identity.json"):
                record = json.loads(content)
                checked = customer_identity_input(lib, original, record)
                # In an agent record this field means personas, not clearance.
                if "audience" in record:
                    checked["audience"] = record["audience"]
                else:
                    checked.pop("audience", None)
                if checked != record or record.get("id") not in allowed:
                    raise ValueError("Customer identity record references an unknown agent")
        palette = json.loads(kit_files["config/palette.json"])
        if (customer_identity_input(lib, original, palette) != palette
                or palette.get("schema") != "frontier-agent-palette/1.0" or palette.get("audience") != "customer"):
            raise ValueError("Customer palette metadata is inconsistent")
        with zipfile.ZipFile(io.BytesIO(files[archive_name])) as archive:
            if archive.testzip() is not None:
                raise ValueError("Customer identity ZIP is corrupt")
            names = set()
            for member in archive.infolist():
                name = member.filename
                if (member.is_dir() or "\\" in name or ":" in name
                        or any(part in ("", ".", "..") for part in name.split("/"))
                        or stat.S_ISLNK(member.external_attr >> 16)
                        or name.casefold() in names):
                    raise ValueError("Customer identity ZIP member is unsafe")
                names.add(name.casefold())
                prefix = Path(kit).name + "/"
                relative = name.removeprefix(prefix)
                if not name.startswith(prefix) or relative not in kit_files:
                    raise ValueError("Customer identity ZIP layout is inconsistent")
                content = archive.read(member)
                check_customer_bytes(name, content, ids, terms, private_roots)
                if content != kit_files[relative]:
                    raise ValueError("Customer identity ZIP differs from the certified kit")
            if names != {(Path(kit).name + "/" + name).casefold() for name in kit_files}:
                raise ValueError("Customer identity ZIP is incomplete")
        files[bpi] = blueprint_bytes(files[bpi], already_customer=True)
        if json.loads(files[bpi]).get("identity", {}).get("package") != Path(archive_name).name:
            raise ValueError("Customer Blueprint identity package reference is inconsistent")
        products.update(name for name in files if name.startswith(kit + "/"))
        products.update((archive_name, bpi))
        # Seed/config/brand working auxiliaries are known but never published.
        auxiliaries = {"identity/config/agent-identity.json", "identity/config/palette.json",
                       "identity/config/seed-report.md", "identity/brand.json"}
    else:
        auxiliaries = set()
    value = summary.get("value_finops")
    if value:
        auxiliaries.update(Path(value[key]).relative_to(stage).as_posix()
                           for key in ("value", "finops") if value.get(key))
        name = "value-finops/blueprint-value-finops.json"
        files[name] = blueprint_bytes(files[name])
        products.add(name)
    if summary.get("ontology"):
        for name in ("ontology.normalized.json", "ontology.ttl", "ontology.md",
                     "data-agents.md", "data-products.md", "blueprint-ontology.json"):
            path = "ontology/" + name
            if path in files:
                if name == "blueprint-ontology.json":
                    files[path] = blueprint_bytes(files[path], already_customer="user_experience" not in summary)
                products.add(path)
    if summary.get("agent_finops"):
        for index in range(1, summary["agent_finops"]["records"] + 1):
            products.update(f"agent-finops/report-{index:03}.{ext}" for ext in ("json", "md"))
    if "user_experience" in summary:
        ux_report = lib.user_experience_report(projected, "customer")
        if summary["user_experience"] != ux_report:
            raise ValueError("Customer user experience report is inconsistent")
        name = "user-experience/report.json"
        if json.loads(files[name]) != ux_report:
            raise ValueError("Customer user experience completion report is inconsistent")
        products.add(name)
        if "user_experience" in projected:
            name = "user-experience/user-experience.normalized.json"
            if json.loads(files[name]) != projected["user_experience"]:
                raise ValueError("Customer user experience sidecar is inconsistent")
            products.add(name)
    if set(files) - products - auxiliaries:
        raise ValueError("Unknown customer staging auxiliary file")
    # Unknown empty directories also fail, rather than being silently ignored.
    known_directories = {parent.as_posix() for name in products | auxiliaries
                         for parent in Path(name).parents if parent.as_posix() != "."}
    for path in stage.rglob("*"):
        if path.is_dir() and path.relative_to(stage).as_posix() not in known_directories:
            raise ValueError("Unknown customer staging directory")
    plan = [(out / name, files[name]) for name in sorted(products)]
    if a.save_normalized:
        plan.append((Path(a.save_normalized), blueprint_bytes(
            (private_work / "normalized.json").read_bytes(), already_customer=True)))
    notice = ("Customer projection validated; sharing approval is separate. "
              "Customer history is projected; original retained internally")
    if a.report:
        report_document = {
            "status": "ok", "audience": "customer", "out": str(out / html_name), "notice": notice,
        }
        if "user_experience" in summary:
            report_document.pop("out")
            report_document["user_experience"] = summary["user_experience"]
        plan.append((Path(a.report), json_bytes(report_document)))
    public = {"html": html_name if "user_experience" in summary else str(out / html_name),
              "audience": "customer", "identity": None,
              "blueprint": {"status": "ok", "audience": "customer"}, "notes": [notice]}
    if identity:
        public["identity"] = {key: identity[key] for key in ("agents", "matched", "tests", "seeded")}
        public["identity"]["validation"] = {
            key: len(identity["validation"].get(key, [])) for key in ("errors", "warnings")}
        public["identity"].update(kit=kit, zip=archive_name, catalogue=kit + "/catalog.html", blueprint_data=bpi)
    if summary.get("agent_finops"):
        public["agent_finops"] = summary["agent_finops"]
    if "user_experience" in summary:
        public["user_experience"] = summary["user_experience"]
    if value:
        public["value_finops"] = {"folder": "value-finops", "value": None, "finops": None}
        public["value"] = {"status": "ok"}
    receipt = json.dumps(public, indent=1, ensure_ascii=False, allow_nan=False)
    check_customer_bytes("receipt", receipt.encode("utf-8"), ids, terms, private_roots)
    lib.agent_finops_output_paths(inputs, [path for path, _ in plan])
    if "user_experience" in summary:
        plan.sort(key=lambda item: 2 if a.report and item[0] == Path(a.report)
                  else 1 if item[0].name == "report.json" else 0)
    for path, content in plan:
        check_customer_bytes(str(path), content, ids, terms, private_roots)
        customer_destination_links(path)
        if path.exists() or path.is_symlink():
            raise ValueError("Customer publication destination already exists")
    touched_public_output = False

    def touching():
        nonlocal touched_public_output
        touched_public_output = True

    try:
        with CustomerDirectoryProtection() as protection:
            if protection.windows:
                # Obtain all existing ancestor pins BEFORE the first mutation.
                # Missing directories are created later, relative to pinned parents.
                for path, _ in plan:
                    parent = Path(path).absolute().parent
                    while not parent.exists():
                        parent = parent.parent
                    protection.directory(parent)
                protection.directory(out, create=True, new=True, touching=touching)
                for path, content in plan:
                    protection.directory(Path(path).parent, create=True, touching=touching)
                    touching()
                    protection.write(path, content)
            else:
                publication = CustomerPosixPublication(protection, private_work, plan, out, touching)
                publication.prepare()
                publication.publish()
            protection.verify()
        # The receipt is emitted only AFTER successful protected writes,
        # namespace verification AND all directory-handle cleanup.
    except (OSError, ValueError):
        if touched_public_output:
            raise CustomerPublicationIncomplete("Customer publication incomplete; cleanup incomplete") from None
        raise ValueError("Customer publication refused before output writes") from None
    print(receipt)


def build_identity(a, out: Path, short: str, slug: str, summary: dict, *,
                   seed_data: Path | None = None,
                   naming_profile: Path | None = None) -> Path:
    if not (ID_SCRIPTS / "make_kit.py").is_file():
        raise IdentityError("the frontier-agent-identity skill is not installed next to frontier-blueprint")
    work, kit, bpi, zipname, config = identity_layout(a, out, short, slug)
    work.mkdir(parents=True, exist_ok=True)
    brand = Path(a.brand) if a.brand else None
    if a.theme and not brand:
        brand = work / "brand.json"
        code, _, err = run(ID_SCRIPTS / "read_office_theme.py", a.theme, "--out", brand, "--short", short)
        if code:
            summary["notes"].append(f"Office theme not read ({err.strip()[-200:]}); journey colours come from the blueprint")
            brand = None
    if a.identity_config:
        if not a.palette:
            raise IdentityError("--identity-config needs --palette")
        cfg, pal, seeded = Path(a.identity_config), Path(a.palette), False
    else:
        cdir = work / "config"
        args = ["--blueprint", seed_data or a.data, "--out-dir", cdir, "--version", "1.0.0"]
        if naming_profile is not None:
            args += ["--naming-profile", naming_profile]
        for flag, value in (("--brand", brand), ("--prefix", a.prefix), ("--po", a.po), ("--envs", a.envs)):
            if value:
                args += [flag, value]
        code, so, err = run(ID_SCRIPTS / "seed_identity.py", *args)
        if code:
            raise IdentityError("seeding the identity failed: " + (err.strip() or so.strip())[-300:])
        cfg, pal, seeded = cdir / "agent-identity.json", cdir / "palette.json", True
        summary["seed_report"] = str(cdir / "seed-report.md")
        if not brand:
            summary["notes"].append("No brand file: journey colours come from the blueprint. Collect the customer's Office theme and build again.")
    if config is None:
        config = json.loads(cfg.read_text(encoding="utf-8"))
    if seed_data is not None:
        lib = blueprint_library()
        history_source = getattr(a, "_customer_history_blueprint", None) or lib.read_document(seed_data)
        config = customer_identity_input(lib, history_source, config)
        config["audience"] = "customer"
        config.setdefault("source", {})["audience"] = "customer"
        cfg.write_text(json.dumps(config, ensure_ascii=False, allow_nan=False), encoding="utf-8", newline="\n")
        palette = json.loads(pal.read_text(encoding="utf-8"))
        palette["audience"] = "customer"
        pal.write_text(json.dumps(palette, ensure_ascii=False, allow_nan=False), encoding="utf-8", newline="\n")
    # Recheck the actual seed output before invoking the next script.
    identity_component(config.get("version", "1.0.0"))
    args = ["--config", cfg, "--palette", pal, "--out", kit, "--zip", zipname]
    if naming_profile is not None:
        args += ["--naming-profile", naming_profile]
    if a.no_png:
        args += ["--no-png"]
    code, so, err = run(ID_SCRIPTS / "make_kit.py", *args)
    res = summary_json(so) or {}
    if code or (res.get("validation") or {}).get("errors"):
        raise IdentityError("the identity kit did not validate: " + json.dumps(res.get("validation") or err.strip()[-300:])[:400])
    code, so, err = run(ID_SCRIPTS / "apply_identity.py", "--blueprint", seed_data or a.data, "--kit", kit, "--out", bpi,
                        "--colours", "--package", zipname + ".zip")
    if code:
        raise IdentityError("writing the identity into the blueprint failed: " + err.strip()[-300:])
    applied = summary_json(so) or {}
    summary["identity"] = {"kit": str(kit), "zip": (res.get("zip") or {}).get("path"), "catalogue": str(kit / "catalog.html"),
                           "agents": res.get("agents"), "validation": res.get("validation"), "tests": res.get("tests"),
                           "png": res.get("png"), "matched": applied.get("matched"), "without_identity": applied.get("without_identity"),
                           "seeded": seeded, "status": config.get("status"), "blueprint_data": str(bpi)}
    return bpi


def preview_preflight(a, data: Path, *, acknowledge_finops_preview: bool = False) -> dict | None:
    """Refuse before identity, output directories or model copies are created."""
    fin = None
    if a.finops:
        helper_path = FIN_SCRIPTS / "finops_preview.py"
        if not helper_path.is_file():
            raise ValueError("Requested Preview requires frontier-finops/scripts/finops_preview.py; "
                             "install the optional frontier-finops skill next to frontier-blueprint")
        spec = importlib.util.spec_from_file_location("blueprint_finops_preview", helper_path)
        helper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(helper)
        helper.require_preview_ack(acknowledge_finops_preview)
        for name in ("finops_calc.py", "apply_finops.py"):
            if not (FIN_SCRIPTS / name).is_file():
                raise ValueError(f"Requested Preview requires frontier-finops/scripts/{name}; reinstall the optional skill")
        fin = json.loads(Path(a.finops).read_text(encoding="utf-8"))
        if not isinstance(fin, dict):
            raise ValueError("finops input must be an object")
        preview = helper.preview_metadata(acknowledge_finops_preview, operation="blueprint-chain",
                                          finops=fin, inherited=fin.get("finops_preview", {}))
    else:
        preview = None
    if a.value:
        # Value owns legacy dependency detection. Loading value does not load
        # FinOps unless that particular value/blueprint actually consumes it.
        value_module = value_library("value_calc")
        value = json.loads(Path(a.value).read_text(encoding="utf-8"))
        preview = value_module.preview_for(
            value, fin=fin, blueprint=json.loads(data.read_text(encoding="utf-8")),
            acknowledge_finops_preview=acknowledge_finops_preview, operation="blueprint-chain")
        if fin is None and value_module.has_finops_dependency(value):
            raise ValueError("Preview-derived value requires --finops with its source cost model; "
                             "acknowledgement alone cannot replace the missing source")
    return preview


def build_value_finops(a, data: Path, out: Path, summary: dict,
                       *, acknowledge_finops_preview: bool = False) -> Path:
    """Calculates the FinOps model and the value case on copies and writes both into the blueprint data."""
    import shutil
    agent_finops_preflight(a, data, acknowledge_finops_preview=acknowledge_finops_preview)
    preview = preview_preflight(a, data, acknowledge_finops_preview=acknowledge_finops_preview)
    flags = ["--acknowledge-finops-preview"] if preview else []
    work = out / "value-finops"
    work.mkdir(parents=True, exist_ok=True)
    fin = val = None
    if a.finops:
        fin = work / Path(a.finops).name
        shutil.copyfile(a.finops, fin)
    if a.value:
        if not (VAL_SCRIPTS / "value_calc.py").is_file():
            raise ValueError("Requested value case requires frontier-value-case next to frontier-blueprint")
        else:
            val = work / Path(a.value).name
            shutil.copyfile(a.value, val)
    if fin:
        code, so, err = run(FIN_SCRIPTS / "finops_calc.py", "--finops", fin, *(["--value", val] if val else []), *flags)
        summary["finops"] = summary_json(so) or {"status": "failed", "detail": err.strip()[-400:]}
        if code:
            raise ValueError("FinOps model not calculated: " + (err.strip() or so.strip()))
    if val:
        code, so, err = run(VAL_SCRIPTS / "value_calc.py", "--value", val, *(["--finops", fin] if fin else []), *flags)
        summary["value"] = summary_json(so) or {"status": "failed", "detail": err.strip()[-400:]}
        if code:
            raise ValueError("Requested value case not calculated: " + (err.strip() or so.strip()))
    current, target = data, work / "blueprint-value-finops.json"
    if fin:
        code, _, err = run(FIN_SCRIPTS / "apply_finops.py", "--blueprint", current, "--finops", fin, *(["--value", val] if val else []), "--out", target, *flags)
        if code:
            raise ValueError("FinOps model not applied: " + err.strip())
        else:
            current = target
    if val:
        code, _, err = run(VAL_SCRIPTS / "apply_value.py", "--blueprint", current, "--value", val, "--out", target, *flags)
        if code:
            raise ValueError("Requested value case not applied: " + err.strip())
        else:
            current = target
    summary["value_finops"] = {"folder": str(work), "value": str(val) if val else None, "finops": str(fin) if fin else None}
    if preview:
        summary["finops_preview"] = preview
    return current


def build_ontology(a, data: Path, out: Path, summary: dict, *, preapplied: bool = False) -> Path:
    """Build requested process artifacts without invoking value or FinOps."""
    if not (ONT_SCRIPTS / "apply_ontology.py").is_file():
        summary["notes"].append("Ontology left out: frontier-process is not installed next to frontier-blueprint")
        summary["ontology"] = {"status": "failed"}
        return data
    work = out / "ontology"
    audience = a.audience or str((json.loads(data.read_text(encoding="utf-8")).get("meta") or {}).get("audience") or "internal")
    code, so, err = run(ONT_SCRIPTS / "build_ontology.py", "--ontology", a.ontology, "--blueprint", data,
                        "--out-dir", work, "--audience", audience)
    res = summary_json(so) or {"status": "failed", "detail": err.strip()[-400:]}
    summary["ontology"] = {"folder": str(work), "status": res.get("status"), "stats": res.get("stats"),
                           "errors": res.get("errors"), "warnings": res.get("warnings") or []}
    if code:
        summary["notes"].append("Ontology not built: see ontology.errors and warnings")
        return data
    if preapplied:
        # The detached raw ontology was already applied and source-validated in
        # preflight. Keep that ancestry for final financial projection; replacing
        # it with customer-scrubbed ontology here would launder private citations.
        # The standalone process artifacts above still use the requested audience.
        return data
    if getattr(a, "_ux_requested", False) and audience == "customer":
        # Standalone ontology products above are projected. Its apply intermediate
        # must retain the original sources until final UX ancestry projection.
        target = work / "blueprint-ontology.json"
        code, _, _ = run(ONT_SCRIPTS / "apply_ontology.py", "--blueprint", data,
                         "--ontology", a.ontology, "--out", target)
        if code:
            summary["ontology"]["status"] = "failed"
        return target if not code else data
    target = work / "blueprint-ontology.json"
    with tempfile.TemporaryDirectory() as directory:
        if audience == "customer":
            # The apply intermediate is also an exported JSON file. Project its
            # blueprint source now, not only when the final HTML is rendered.
            projected = Path(directory) / "customer-blueprint.json"
            code, _, err = run(HERE / "build_blueprint.py", "--data", data, "--audience", "customer",
                                "--save-normalized", projected, "--no-product-icons", *agent_finops_flags(a))
            if code:
                summary["ontology"]["status"] = "failed"
                summary["notes"].append("Customer blueprint projection failed: " + err.strip()[-300:])
                return data
            data = projected
        code, _, err = run(ONT_SCRIPTS / "apply_ontology.py", "--blueprint", data,
                            "--ontology", work / "ontology.normalized.json", "--out", target)
    if code:
        summary["ontology"]["status"] = "failed"
        summary["notes"].append("Ontology not applied: " + err.strip()[-300:])
        return data
    return target


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True, help="blueprint JSON")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--brand", help="brand file (read_office_theme.py output or hand-made)")
    ap.add_argument("--theme", help="customer-authored Office file to read the theme colours from")
    ap.add_argument("--identity-config", help="reviewed agent-identity.json (skips seeding)")
    ap.add_argument("--palette", help="palette.json that belongs to --identity-config")
    ap.add_argument("--prefix", help="Power Platform publisher prefix for the proposal")
    ap.add_argument("--po", help='PO token per journey, e.g. "D1=Sales,D2=Procurement"')
    ap.add_argument("--envs", help="ordered environments, production last (default DEV,TEST,PROD)")
    ap.add_argument("--audience", choices=("internal", "customer"))
    ap.add_argument("--html", help="file name of the blueprint HTML")
    ap.add_argument("--save-normalized", help="passed to build_blueprint.py: the canonical blueprint JSON for the next version")
    ap.add_argument("--report", help="passed to build_blueprint.py: build report JSON")
    ap.add_argument("--no-png", action="store_true", help="skip PNG copies of cards and visuals")
    ap.add_argument("--no-identity", action="store_true", help="build the blueprint without the identity kit")
    ap.add_argument("--value", help="value case (frontier-value/1.0): business value in Use cases and the matrix")
    ap.add_argument("--finops", help="FinOps model (frontier-finops/1.0): the FinOps page")
    ap.add_argument("--acknowledge-finops-preview", action="store_true", help="explicit caller assertion for this one action chain, not approval")
    ap.add_argument("--ontology", help="process ontology (frontier-ontology/1.0): local model, Turtle and design artifacts")
    ap.add_argument("--user-experience", help="optional selected UX model (frontier-user-experience/1.0); not a code generator")
    blueprint_library().agent_finops_arguments(ap)
    a = ap.parse_args(argv)
    customer = a.audience == "customer"
    ux_requested = a.user_experience is not None
    try:
        lib, bp, successor = agent_finops_preflight(
            a, Path(a.data), acknowledge_finops_preview=a.acknowledge_finops_preview)
        ux_requested = a._ux_requested
        meta = blueprint_metadata(bp)
        audience = a.audience or str(meta.get("audience", "internal")).lower()
        customer = audience == "customer"
        if a.value or a.finops:
            preview_preflight(a, Path(a.data), acknowledge_finops_preview=a.acknowledge_finops_preview)
        short = str(meta.get("short") or str(meta.get("customer") or "Customer").split(" ")[0])
        html_name = a.html or f"{short} - Frontier Company Blueprint.html"
        inputs = successor_inputs(a) + [a.finops]
        if customer:
            customer_output_preflight(a, inputs, html_name)
            a.audience = "customer"
        elif ux_requested:
            # Reuse the new-destination boundary, also for internal UX requests.
            customer_output_preflight(a, inputs, html_name)
            lib.agent_finops_output_paths(inputs, [
                Path(a.out_dir) / html_name, a.save_normalized, a.report,
                Path(a.out_dir) / "user-experience/user-experience.normalized.json",
                Path(a.out_dir) / "user-experience/report.json",
                *(agent_finops_destinations(Path(a.out_dir), successor, audience) if successor else []),
            ])
        elif successor:
            html = Path(a.out_dir) / html_name
            destinations = agent_finops_destinations(Path(a.out_dir), successor, audience)
            successor_output_preflight(a, inputs, html_name)
            lib.agent_finops_output_paths(inputs,
                                         [html, a.save_normalized, a.report, *destinations])
            if any(path.exists() for path in destinations):
                raise ValueError("Agent FinOps output exists; select a new output directory")
        publication = copy.copy(a)
    except (OSError, ValueError, KeyError, TypeError, UnicodeError, IdentityError, OverflowError) as exc:
        if ux_requested or getattr(a, "_ux_requested", False):
            return blueprint_library().user_experience_error(exc)
        print("ERROR: Customer build failed; no success receipt; inspect target" if customer
              else f"ERROR: {exc}", file=sys.stderr)
        return 2
    try:
        with tempfile.TemporaryDirectory() as directory:
            private_work = Path(directory)
            if ux_requested:
                snapshot_user_experience_inputs(a, lib, bp, private_work)
            if successor or customer or ux_requested:
                output = io.StringIO()
                with redirect_stdout(output):
                    code = build(a, bp, successor, lib, private_work)
                if code:
                    raise ValueError("Requested staged component failed")
                summary = summary_json(output.getvalue())
                if not isinstance(summary, dict):
                    raise ValueError("Staged component summary is missing")
                if customer:
                    original = successor["blueprint"] if successor else bp
                    publish_customer(publication, lib, private_work, summary, original, inputs)
                else:
                    publish_successor(publication, lib, private_work, summary, inputs)
                return 0
            return build(a, bp, successor, lib, private_work)
    except CustomerPublicationIncomplete:
        print("ERROR: UX publication incomplete; no success receipt; preserve target/select new directory"
              if ux_requested else
              "ERROR: Customer publication incomplete; cleanup incomplete; preserve target/select new directory",
              file=sys.stderr)
        return 2
    except (OSError, ValueError, KeyError, TypeError, UnicodeError, IdentityError, zipfile.BadZipFile, OverflowError) as error:
        if ux_requested:
            return lib.user_experience_error(error)
        if customer:
            print("ERROR: Customer build failed; no success receipt; inspect target", file=sys.stderr)
            return 2
        if not successor:
            raise
        print("ERROR: Agent FinOps output operation refused; no financial permission", file=sys.stderr)
        return 2


def build(a, bp, successor, lib, private_work):
    meta = blueprint_metadata(bp)
    customer = (a.audience or str(meta.get("audience", "internal")).lower()) == "customer"
    ux_requested = getattr(a, "_ux_requested", False)
    staged = bool(successor) or customer or ux_requested
    out = private_work / "artifacts" if staged else Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    short = str(meta.get("short") or str(meta.get("customer") or "Customer").split(" ")[0])
    html = out / (a.html or f"{short} - Frontier Company Blueprint.html")
    summary = {"html": str(html), "identity": None, "notes": []}
    data = Path(a.data)
    if successor:
        data = private_work / "blueprint-source.json"
        data.write_text(json.dumps(successor["blueprint"], ensure_ascii=False), encoding="utf-8", newline="\n")
        # Identity seeding/apply also uses the detached, cache-free source.
        a.data = str(data)
        # Pin this invocation to the inputs that passed preflight. Original
        # paths are not read again after side effects begin. Raw customer
        # working sources exist only in the private temporary directory.
        for attribute, kind, documents in (("agent_finops", "source", successor["sources"]),
                                           ("agent_finops_review", "review", successor["reviews"])):
            paths = []
            for i, document in enumerate(documents, 1):
                path = private_work / f"{kind}-{i:03}.json"
                successor["library"]._write_exclusive(path, document)
                paths.append(str(path))
            setattr(a, attribute, paths)
        if a.ontology:
            path = private_work / "ontology-source.json"
            successor["library"]._write_exclusive(path, successor["blueprint"]["ontology"])
            a.ontology = str(path)
        if a.value:
            path = private_work / "value-source.json"
            successor["library"]._write_exclusive(path, successor["value"])
            a.value = str(path)
    original = successor["blueprint"] if successor else bp
    naming_profile = None
    if isinstance(bp.get("software_factory"), dict):
        naming_profile = private_work / "software-factory-naming-profile.json"
        naming_profile.write_text(
            json.dumps(
                bp["software_factory"]["profile"],
                ensure_ascii=False,
                allow_nan=False,
                indent=2,
            ) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    seed_data = None
    if customer:
        seed_data = prepare_customer_identity(a, lib, original, private_work)
        data = seed_data
        a.data = str(data)
        if not successor:
            for attribute in ("value", "finops", "ontology"):
                source = getattr(a, attribute, None)
                if source:
                    path = private_work / f"{attribute}-source.json"
                    path.write_text(json.dumps(lib.read_document(source), ensure_ascii=False, allow_nan=False),
                                    encoding="utf-8", newline="\n")
                    setattr(a, attribute, str(path))
    if not a.no_identity:
        try:
            data = build_identity(
                a,
                out,
                short,
                slugify(short),
                summary,
                seed_data=seed_data,
                naming_profile=naming_profile,
            )
        except IdentityError as exc:
            if staged:
                raise ValueError("Requested identity component failed; no artifacts published") from None
            summary["notes"].append(f"Identity kit not built: {exc}. The blueprint was built without identity.")
    if customer and (successor or a.value or a.finops or a.ontology or ux_requested):
        # Identity was derived ONLY from public agents. Financial validation,
        # receipts and process projection still need original rates, evidence,
        # privacy flags and ancestry.
        data = financial_blueprint_with_identity(lib, original, data, private_work)
        a.data = str(data)
    if a.value or a.finops:
        try:
            data = build_value_finops(a, Path(data), out, summary,
                                      acknowledge_finops_preview=a.acknowledge_finops_preview)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            if customer:
                raise ValueError("Requested customer value/FinOps component failed") from None
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
    if a.ontology:
        data = build_ontology(a, Path(data), out, summary, preapplied=bool(successor))
        if summary["ontology"]["status"] == "failed":
            if staged:
                raise ValueError("Requested ontology component failed")
            print(json.dumps(summary, indent=1, ensure_ascii=False))
            return 1
    args = ["--data", data, "--out", html] + (["--audience", a.audience] if a.audience else [])
    normalized = private_work / "normalized.json" if staged else a.save_normalized
    report = private_work / "report.json" if staged else a.report
    for flag, value in (("--save-normalized", normalized), ("--report", report)):
        if value:
            args += [flag, value]
    args += agent_finops_flags(a)
    code, so, err = run(HERE / "build_blueprint.py", *args)
    if staged and code:
        raise ValueError("Staged final Blueprint source validation/build refused")
    if ux_requested:
        final = lib.read_document(normalized)
        ux_report = lib.read_document(report)["user_experience"]
        if ux_report != lib.user_experience_report(final, "customer" if customer else "internal"):
            raise ValueError("Final user experience report is inconsistent")
        work = out / "user-experience"
        work.mkdir()
        if "user_experience" in final:
            (work / "user-experience.normalized.json").write_text(
                json.dumps(final["user_experience"], ensure_ascii=False, allow_nan=False, indent=1) + "\n",
                encoding="utf-8", newline="\n")
        (work / "report.json").write_text(json.dumps(ux_report, ensure_ascii=False, allow_nan=False, indent=1) + "\n",
                                         encoding="utf-8", newline="\n")
        summary["user_experience"] = ux_report
    if successor:
        try:
            final = lib.read_document(normalized)
            write_agent_finops(out, successor, final["agent_finops"], final["agent_finops"]["audience"])
        except (OSError, ValueError, KeyError, TypeError, UnicodeError):
            raise ValueError("Agent FinOps projected reports not written; no financial permission") from None
        summary["agent_finops"] = {"status": "partial", "maturity": "Preview",
                                  "records": len(final["agent_finops"]["records"]), "financial_permission": False,
                                  "audience": final["agent_finops"]["audience"]}
    if staged:
        summary["html_name"] = html.name
    if customer:
        summary["audience"] = "customer"
    summary["blueprint"] = summary_json(so) or {"status": "failed", "detail": err.strip()[-600:]}
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    return 0 if code == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
