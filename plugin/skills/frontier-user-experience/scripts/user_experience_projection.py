# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Detached UX customer projection. Original ancestry is evaluated before scrubbing."""
import copy
import re

from user_experience_lib import UXError, _blueprint_indexes, normalise


def _references(record):
    """Include independent content ancestry, even when a child supplies public src."""
    refs = set()
    for key in ("src", "content_src"):
        value = record.get(key, [])
        if isinstance(value, str):
            value = re.split(r"[,\s]+", value.strip()) if value.strip() else []
        if not isinstance(value, list) or any(not isinstance(s, str) or not s for s in value):
            return None
        refs.update(value)
    evidence = record.get("evidence", [])
    if not isinstance(evidence, list):
        evidence = [evidence]
    for entry in evidence:
        source = entry.get("source") if isinstance(entry, dict) else entry
        if not isinstance(source, str) or not source:
            return None
        refs.add(source)
    return refs


def _public(record):
    return (record.get("internal", False) is False
            and record.get("visibility", "customer") == "customer")


def _safe_business(original, projected):
    """Least fixed point: unknown sources and source cycles never establish safety."""
    domains, evidence, agents, cases, personas = _blueprint_indexes(original)
    pd, pe, pa, pc, pp = _blueprint_indexes(projected)
    nodes, records = {}, {}

    def add(key, record, present, parents=(), view=None):
        refs = _references(record)
        projected_refs = _references(view) if view is not None else set()
        allowed = _public(record) and present and refs is not None and projected_refs is not None
        nodes[key] = (allowed, set(parents) | {
            ("source", sid) for sid in (refs or set()) | (projected_refs or set())
        })
        records[key] = record

    # Root evidence rows are definitions, not an inline list of citations.
    add(("root",), {k: v for k, v in original.items() if k != "evidence"}, _public(projected),
        view={k: v for k, v in projected.items() if k != "evidence"})
    add(("meta",), original["meta"], _public(projected["meta"]), [("root",)], projected["meta"])
    for sid, source in evidence.items():
        add(("source", sid), source, sid in pe and _public(pe[sid]), view=pe.get(sid))
    for did, domain in domains.items():
        add(("domain", did), domain, did in pd and _public(pd[did]), [("meta",)], pd.get(did))
    for pair, matches in personas.items():
        present = len(pp.get(pair, [])) == 1 and _public(pp[pair][0])
        add(("persona", *pair), matches[0], present, [("domain", pair[0])],
            pp[pair][0] if present else None)
    for aid, (did, agent) in agents.items():
        present = aid in pa and pa[aid][0] == did and _public(pa[aid][1])
        add(("agent", aid), agent, present, [("domain", did)], pa[aid][1] if present else None)
    for cid, (did, case) in cases.items():
        parents = [("domain", did)]
        # Core use cases can reference exact agent IDs or unambiguous canonical names.
        refs = case.get("agents", [])
        if not isinstance(refs, list):
            refs = [refs]
        for ref in refs:
            matches = [aid for aid, (owner, agent) in agents.items()
                       if owner == did and isinstance(ref, str)
                       and (ref == aid or ref.casefold() == str(agent.get("name", "")).casefold())]
            parents.append(("agent", matches[0]) if len(matches) == 1 else ("unresolved",))
        present = cid in pc and pc[cid][0] == did and _public(pc[cid][1])
        add(("case", cid), case, present, parents, pc[cid][1] if present else None)
    safe = set()
    while True:
        retained = safe | {key for key, (allowed, deps) in nodes.items() if allowed and deps <= safe}
        if retained == safe:
            return safe, records
        safe = retained


def _own_text(record):
    """Direct authored payload, not nested definitions or classification vocabulary."""
    excluded = {"src", "content_src", "visibility", "internal", "provenance", "schema",
                "kind", "decision", "surface", "support", "checked_on", "type"}
    values = set()
    for key, value in record.items():
        if key in excluded:
            continue
        if isinstance(value, str) and value.strip():
            values.add(value.casefold())
        elif isinstance(value, list):
            values.update(v.casefold() for v in value if isinstance(v, str) and v.strip())
    return values


def _model_text(model):
    values = set()
    for key in ("roles", "scenarios", "surface_recommendations"):
        for row in model.get(key, []):
            values.update(_own_text(row))
            if key == "scenarios":
                values.update(_own_text(row["recommendation"]))
                for action in row["actions"]:
                    values.update(_own_text(action))
    return values


def validate_customer_text(document, original_blueprint, *, model=None, projected_blueprint=None, retained=None):
    """Refuse local paths and the original restricted terms, including in UX metadata.

    This is a conservative publication guard, not semantic DLP or sharing consent.
    In particular, reattaching UX must not bypass core's original term refusal.
    """
    terms = original_blueprint["meta"].get("internal_terms", [])
    if not isinstance(terms, list):
        terms = [terms]
    terms = [str(term).casefold() for term in terms if str(term).strip()]
    withheld, public = set(), set()
    if model is not None:
        safe, records = _safe_business(original_blueprint, projected_blueprint)
        for key, record in records.items():
            if key[0] not in {"root", "meta"}:
                (public if key in safe else withheld).update(_own_text(record))
        withheld.update(_model_text(model))
        # Independently sourced public payload can legitimately share ordinary text.
        # Global metadata/host prose has no independent ancestry to excuse an echo.
        public.update(_model_text(retained or {}))
    private_text = [
        re.compile(r"(?<![\w-])" + re.escape(value) + r"(?![\w-])")
        for value in sorted(withheld - public)
    ]
    local_path = re.compile(
        # A closing placeholder in a relative identity template such as
        # bots/<schemaname>/bot.xml is not the start of an absolute POSIX path.
        r"\bfile://|(?<![\w+.-])[A-Za-z]:[\\/]|\\\\[^\\\s]+\\|(?<![\w:/>])/(?!/)[\w.-]+(?:/[^\s]*)?",
        re.IGNORECASE,
    )

    def check(value):
        if isinstance(value, dict):
            for key, child in value.items():
                check(key)
                check(child)
        elif isinstance(value, list):
            for child in value:
                check(child)
        elif isinstance(value, str) and (
            local_path.search(value) or any(term in value.casefold() for term in terms)
            or any(term.search(value.casefold()) for term in private_text)
        ):
            raise UXError("customer: restricted text or local path; author sharing review required",
                          code="CUSTOMER_TEXT_REFUSED")

    check(document)


def project_customer(model: dict, original_blueprint: dict, projected_blueprint: dict) -> dict | None:
    """Return a revalidated customer model or None when all selected UX is withheld.

    This function performs no I/O. It never uses scrubbed source lists to infer
    the original sharing boundary, and never substitutes another persona/action.
    """
    out = normalise(model, original_blueprint, publish=True)
    safe, _ = _safe_business(original_blueprint, projected_blueprint)

    def sources(record):
        return all(("source", sid) in safe for sid in record["src"])

    roles = {
        role["id"]: role for role in out["roles"]
        if sources(role) and all(("persona", b["journey_id"], b["persona_role"]) in safe
                                 for b in role["persona_bindings"])
    }
    scenarios = {}
    for scenario in out["scenarios"]:
        if (scenario["role_id"] not in roles or not sources(scenario)
                or not sources(scenario["recommendation"])
                or ("domain", scenario["journey_id"]) not in safe
                or any(("case", cid) not in safe for cid in scenario["use_case_ids"])
                or any(("agent", aid) not in safe for aid in scenario["agent_ids"])):
            continue
        scenario["actions"] = [
            action for action in scenario["actions"]
            if sources(action) and ("agent", action["agent_id"]) in safe
        ]
        scenarios[scenario["id"]] = scenario
    # Prune dependencies until only the selected, surviving graph remains.
    selections = [
        row for row in out["surface_recommendations"]
        if row["decision"] == "selected" and row["scenario_id"] in scenarios and sources(row)
    ]
    if not selections:
        return None  # Valid privacy result, not a publishable empty model.
    scenario_ids = {row["scenario_id"] for row in selections}
    out["scenarios"] = [s for sid, s in scenarios.items() if sid in scenario_ids]
    role_ids = {s["role_id"] for s in out["scenarios"]}
    out["roles"] = [role for rid, role in roles.items() if rid in role_ids]
    out["surface_recommendations"] = selections
    surfaces = {row["surface"] for row in selections}
    out["host_profiles"] = [p for p in out["host_profiles"] if p["surface"] in surfaces]
    out["meta"]["audience"] = "customer"
    blueprint = copy.deepcopy(projected_blueprint)
    blueprint["meta"]["audience"] = "customer"
    validate_customer_text(out, original_blueprint, model=model,
                           projected_blueprint=projected_blueprint, retained=out)
    return normalise(out, blueprint, publish=True)
