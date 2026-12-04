# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Offline UX business data; no renderer, invocation or permission grants."""
import copy
import hashlib
import json
import re
from datetime import date
from urllib.parse import urlsplit

SCHEMA = "frontier-user-experience/1.0"
SURFACES = frozenset({"m365-copilot", "teams", "react-control-plane", "ios-native"})
CHAT_SURFACES = frozenset({"m365-copilot", "teams"})


class UXError(ValueError):
    """Malformed UX data; code selects a static CLI diagnostic, never private text."""

    def __init__(self, message, *, code="INVALID_MODEL"):
        super().__init__(message)
        self.code = code


def _object(value, path):
    if not isinstance(value, dict):
        raise UXError(f"{path}: expected an object")
    return value


def _shape(value, required, path, optional=()):
    _object(value, path)
    if set(value) - set(required) - set(optional) or set(required) - set(value):
        raise UXError(f"{path}: missing required or unknown fields")


def _list(value, path):
    if not isinstance(value, list):
        raise UXError(f"{path}: expected a list")
    return value


def _text(value, path):
    if not isinstance(value, str) or not value.strip():
        raise UXError(f"{path}: expected non-empty plain text")
    if re.search(r"</?[A-Za-z][^>]*>|[\x00-\x08\x0b\x0c\x0e-\x1f]", value):
        raise UXError(f"{path}: HTML and control characters are not business text")
    return value


def _identifier(value, path):
    _text(value, path)
    if value != value.strip():
        raise UXError(f"{path}: identifier must not have surrounding whitespace")
    return value


def _strings(value, path, *, unique=False):
    _list(value, path)
    for item in value:
        _text(item, path)
    if unique and len(set(value)) != len(value):
        raise UXError(f"{path}: duplicate reference", code="BLUEPRINT_REFERENCE")
    return value


def _enum(value, allowed, path):
    _text(value, path)
    if value not in allowed:
        raise UXError(f"{path}: unsupported value {value!r}")


def _index(rows, path, key="id"):
    result = {}
    for row in _list(rows, path):
        _object(row, path)
        identifier = _identifier(row.get(key), f"{path}.{key}")
        if identifier in result:
            raise UXError(f"{path}: duplicate {key} {identifier!r}", code="BLUEPRINT_REFERENCE")
        result[identifier] = row
    return result


def _sources(record, evidence, path):
    for source in _strings(record.get("src"), f"{path}.src", unique=True):
        if source not in evidence:
            raise UXError(f"{path}: unknown evidence {source!r}", code="BLUEPRINT_REFERENCE")


def _provenance(record, evidence, path):
    _sources(record, evidence, path)
    _enum(record.get("provenance"), {"evidence", "hypothesis"}, f"{path}.provenance")
    _strings(record.get("gaps"), f"{path}.gaps")
    if record["provenance"] == "evidence" and not record["src"]:
        raise UXError(f"{path}: evidence-backed record needs src")
    if record["provenance"] == "hypothesis" and not record["gaps"]:
        raise UXError(f"{path}: hypothesis needs named gaps")


def _blueprint_indexes(blueprint):
    """Use only canonical source identities, never name/index fallbacks."""
    _object(blueprint, "blueprint")
    meta = _object(blueprint.get("meta"), "blueprint.meta")
    _identifier(meta.get("id"), "blueprint.meta.id")
    journeys = _index(blueprint.get("domains"), "blueprint.domains")
    evidence = _index(blueprint.get("evidence"), "blueprint.evidence")
    agents, use_cases, personas = {}, {}, {}
    for journey_id, journey in journeys.items():
        for persona in _list(journey.get("personas", []), f"{journey_id}.personas"):
            _object(persona, f"{journey_id}.persona")
            role = _text(persona.get("role"), f"{journey_id}.persona.role")
            personas.setdefault((journey_id, role), []).append(persona)
        team = list(_list(journey.get("agents", []), f"{journey_id}.agents"))
        for key in ("orchestrator", "data_agent"):
            if journey.get(key) is not None:
                agent = _object(journey[key], f"{journey_id}.{key}")
                # Core data-agent concepts do not necessarily have normalised IDs.
                if key == "orchestrator" or "id" in agent:
                    team.append(agent)
        for agent_id, agent in _index(team, f"{journey_id}.agents").items():
            if agent_id in agents:
                raise UXError(f"blueprint: duplicate agent id {agent_id!r}", code="BLUEPRINT_REFERENCE")
            agents[agent_id] = (journey_id, agent)
        for uc_id, uc in _index(journey.get("use_cases", []), f"{journey_id}.use_cases").items():
            if uc_id in use_cases:
                raise UXError(f"blueprint: duplicate use case id {uc_id!r}", code="BLUEPRINT_REFERENCE")
            if uc.get("domain") != journey_id:
                raise UXError(f"blueprint: use case {uc_id!r} belongs to another journey", code="BLUEPRINT_REFERENCE")
            use_cases[uc_id] = (journey_id, uc)
    for uc_id, uc in _index(blueprint.get("use_cases", []), "blueprint.use_cases").items():
        _identifier(uc.get("domain"), f"blueprint.use_cases.{uc_id}.domain")
        if uc_id in use_cases or uc.get("domain") not in journeys:
            raise UXError(f"blueprint: duplicate or cross-linked use case {uc_id!r}", code="BLUEPRINT_REFERENCE")
        use_cases[uc_id] = (uc["domain"], uc)
    return journeys, evidence, agents, use_cases, personas


def normalise(model: dict, blueprint: dict, *, publish: bool) -> dict:
    """Return a detached canonical model; raise UXError on invalid input."""
    if type(publish) is not bool:
        raise UXError("publish: expected a boolean")
    journeys, evidence, agents, use_cases, personas = _blueprint_indexes(blueprint)
    _shape(model, ("schema", "meta", "roles", "scenarios", "surface_recommendations", "host_profiles"), "model")
    if model["schema"] != SCHEMA:
        raise UXError("model.schema: unsupported schema")
    meta = model["meta"]
    _shape(meta, ("blueprint_id", "title", "version", "audience"), "meta", ("gaps",))
    for key in ("blueprint_id", "title", "version"):
        _text(meta[key], f"meta.{key}")
    if meta["blueprint_id"] != blueprint["meta"]["id"]:
        raise UXError("meta.blueprint_id: wrong blueprint", code="BLUEPRINT_REFERENCE")
    _enum(meta["audience"], {"internal", "customer"}, "meta.audience")
    if "audience" in blueprint["meta"] and meta["audience"] != blueprint["meta"]["audience"]:
        raise UXError("meta.audience: must match the build-controlled blueprint audience")
    if "gaps" in meta:
        _strings(meta["gaps"], "meta.gaps")
    roles = _index(model["roles"], "roles")
    scenarios = _index(model["scenarios"], "scenarios")
    selections = _index(model["surface_recommendations"], "surface_recommendations")
    for role_id, role in roles.items():
        path = f"role {role_id}"
        _shape(role, ("id", "label", "persona_bindings", "src", "provenance", "gaps"), path)
        _text(role["label"], f"{path}.label")
        _provenance(role, evidence, path)
        bindings = _list(role["persona_bindings"], f"{path}.persona_bindings")
        if not bindings:
            raise UXError(f"{path}: persona binding required", code="PERSONA_BINDING")
        seen = set()
        for binding in bindings:
            _shape(binding, ("journey_id", "persona_role"), f"{path}.persona binding")
            pair = tuple(_text(binding[k], f"{path}.persona binding.{k}")
                         for k in ("journey_id", "persona_role"))
            if pair in seen or len(personas.get(pair, [])) != 1:
                raise UXError(f"{path}: persona binding {pair!r} must resolve exactly once", code="PERSONA_BINDING")
            seen.add(pair)
    for scenario_id, scenario in scenarios.items():
        path = f"scenario {scenario_id}"
        _shape(scenario, (
            "id", "role_id", "journey_id", "use_case_ids", "agent_ids", "title", "goal",
            "recommendation", "actions", "src", "provenance", "gaps",
        ), path)
        _provenance(scenario, evidence, path)
        for key in ("role_id", "journey_id", "title", "goal"):
            _text(scenario[key], f"{path}.{key}")
        role = roles.get(scenario["role_id"])
        journey_id = scenario["journey_id"]
        if role is None or journey_id not in journeys or not any(
            b["journey_id"] == journey_id for b in role["persona_bindings"]
        ):
            raise UXError(f"{path}: unknown or cross-linked role/journey", code="BLUEPRINT_REFERENCE")
        for key, index in (("use_case_ids", use_cases), ("agent_ids", agents)):
            for ref in _strings(scenario[key], f"{path}.{key}", unique=True):
                if ref not in index or index[ref][0] != journey_id:
                    raise UXError(f"{path}: unknown or cross-journey {key} reference {ref!r}", code="BLUEPRINT_REFERENCE")
        if (not scenario["use_case_ids"] or not scenario["agent_ids"]) and not scenario["gaps"]:
            raise UXError(f"{path}: incomplete scope needs named gaps")
        recommendation = scenario["recommendation"]
        _shape(recommendation, ("summary", "why", "src"), f"{path}.recommendation")
        for key in ("summary", "why"):
            _text(recommendation[key], f"{path}.recommendation.{key}")
        _sources(recommendation, evidence, f"{path}.recommendation")
        actions = _index(scenario["actions"], f"{path}.actions")
        for action_id, action in actions.items():
            apath = f"{path}.action {action_id}"
            _shape(action, (
                "id", "label", "kind", "description", "agent_id", "permission_requirements",
                "requires_confirmation", "primary", "src",
            ), apath, ("proposed_tool",))
            for key in ("label", "description", "agent_id"):
                _text(action[key], f"{apath}.{key}")
            _enum(action["kind"], {"inspect", "propose-change"}, f"{apath}.kind")
            for key in ("requires_confirmation", "primary"):
                if type(action[key]) is not bool:
                    raise UXError(f"{apath}.{key}: expected a boolean")
            if action["kind"] == "propose-change" and action["requires_confirmation"] is not True:
                raise UXError(f"{apath}: propose-change requires confirmation", code="ACTION_CONFIRMATION_REQUIRED")
            if action["agent_id"] not in scenario["agent_ids"]:
                raise UXError(f"{apath}: agent must participate in this scenario", code="BLUEPRINT_REFERENCE")
            _strings(action["permission_requirements"], f"{apath}.permission_requirements")
            _sources(action, evidence, apath)
            if "proposed_tool" in action:
                _text(action["proposed_tool"], f"{apath}.proposed_tool")
                if re.search(r"\b[\w+.-]+://", action["proposed_tool"]):
                    raise UXError(f"{apath}: proposed_tool is explanatory text, not an invocation URL")
    profiles = _index(model["host_profiles"], "host_profiles", key="surface")
    for surface, profile in profiles.items():
        _shape(profile, ("surface", "support", "checked_on", "sources", "limitations"), f"profile {surface}")
        _enum(surface, SURFACES, "profile.surface")
        _enum(profile["support"], {"documented", "preview", "design-target"}, f"profile {surface}.support")
        day = _text(profile["checked_on"], f"profile {surface}.checked_on")
        try:
            if date.fromisoformat(day).isoformat() != day:
                raise ValueError("non-canonical date")
        except ValueError as exc:
            raise UXError(f"profile {surface}: checked_on must be an ISO calendar date") from exc
        sources = _list(profile["sources"], f"profile {surface}.sources")
        if not sources:
            raise UXError(f"profile {surface}: dated host guidance needs HTTPS sources")
        for source in sources:
            _shape(source, ("title", "url"), f"profile {surface}.source")
            _text(source["title"], f"profile {surface}.source.title")
            url = _text(source["url"], f"profile {surface}.source.url")
            try:
                parsed = urlsplit(url)
                _ = parsed.port  # urlsplit validates port syntax/range on access.
                valid = (parsed.scheme == "https" and parsed.hostname and parsed.username is None
                         and parsed.password is None and not re.search(r"\s", url))
            except ValueError as exc:
                raise UXError(f"profile {surface}: invalid source URL") from exc
            if not valid:
                raise UXError(f"profile {surface}: source URL must be HTTPS without credentials")
        _strings(profile["limitations"], f"profile {surface}.limitations")
    pairs, selected = set(), []
    for selection_id, selection in selections.items():
        path = f"surface recommendation {selection_id}"
        _shape(selection, (
            "id", "scenario_id", "surface", "rationale", "decision", "src", "provenance", "gaps",
        ), path)
        _text(selection["scenario_id"], f"{path}.scenario_id")
        _text(selection["rationale"], f"{path}.rationale")
        _enum(selection["surface"], SURFACES, f"{path}.surface")
        _enum(selection["decision"], {"proposed", "selected", "declined"}, f"{path}.decision")
        _provenance(selection, evidence, path)
        scenario = scenarios.get(selection["scenario_id"])
        pair = (selection["scenario_id"], selection["surface"])
        if scenario is None or pair in pairs:
            raise UXError(f"{path}: unknown scenario or duplicate scenario/surface pair", code="BLUEPRINT_REFERENCE")
        pairs.add(pair)
        if selection["decision"] == "selected":
            selected.append(selection)
            if selection["surface"] in CHAT_SURFACES and sum(
                action["primary"] for action in scenario["actions"]
            ) > 2:
                raise UXError(f"{path}: selected chat preview has more than two primary actions")
            if publish and (not scenario["use_case_ids"] or not scenario["agent_ids"]
                            or selection["surface"] not in profiles):
                raise UXError(f"{path}: selected scenario needs use cases, agents and a host profile", code="BLUEPRINT_REFERENCE")
    if publish and not selected:
        raise UXError("publish: at least one valid selected scenario/surface is required")
    if not publish and (not roles or not scenarios) and not meta.get("gaps"):
        raise UXError("draft: missing usable roles/scenarios needs explicit meta.gaps")
    return copy.deepcopy(model)


def _draft_id(prefix, *identity):
    digest = hashlib.sha256(json.dumps(identity, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
    return f"{prefix}-{digest.hexdigest()[:20]}"


def seed_draft(blueprint: dict) -> dict:
    """Return a deterministic new draft; never assert actual user selection."""
    _, evidence, _, _, personas = _blueprint_indexes(blueprint)
    blueprint_id = blueprint["meta"]["id"]
    model = {
        "schema": SCHEMA,
        "meta": {
            "blueprint_id": blueprint_id, "title": "User experience draft", "version": "0.1",
            "audience": blueprint["meta"].get("audience", "internal"),
            "gaps": ["New draft only. User surface selection, actions and permissions are not supplied."],
        },
        "roles": [], "scenarios": [], "surface_recommendations": [], "host_profiles": [],
    }
    for (journey_id, label), matches in sorted(personas.items()):
        if len(matches) != 1:
            raise UXError(f"seed: persona binding {(journey_id, label)!r} must resolve exactly once", code="PERSONA_BINDING")
        persona = matches[0]
        # Do not treat unsourced prose as sourced goals or infer sources from another persona.
        if "src" not in persona:
            continue
        _sources(persona, evidence, f"persona binding {(journey_id, label)!r}")
        if not persona["src"]:
            continue
        role_id = _draft_id("UXR", blueprint_id, journey_id, label)
        model["roles"].append({
            "id": role_id, "label": label,
            "persona_bindings": [{"journey_id": journey_id, "persona_role": label}],
            "src": list(persona["src"]), "provenance": "evidence", "gaps": [],
        })
        if "goal" not in persona:
            continue
        goal = _text(persona["goal"], "seed persona.goal")
        help_text = _text(persona.get("help", goal), "seed persona.help")
        pain = _text(persona.get("pain", goal), "seed persona.pain")
        model["scenarios"].append({
            "id": _draft_id("UXS", blueprint_id, journey_id, label),
            "role_id": role_id, "journey_id": journey_id, "use_case_ids": [], "agent_ids": [],
            "title": f"{label}: {goal}", "goal": goal,
            "recommendation": {"summary": help_text, "why": pain, "src": list(persona["src"])},
            "actions": [], "src": list(persona["src"]), "provenance": "hypothesis",
            "gaps": [
                "Confirm scenario scope, use cases, participating agents and surfaces with the user.",
                "Actions and integration permission requirements are not authored.",
            ],
        })
    if not model["scenarios"]:
        model["meta"]["gaps"].append("No usable sourced persona goal; author the missing role/scenario evidence.")
    return normalise(model, blueprint, publish=False)
