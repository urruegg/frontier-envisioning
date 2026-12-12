# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Innovation Hub canon blocks for a Frontier Company Blueprint (shared by seed_blueprint.py and build_blueprint.py).

add_canon(bp, defaults) adds what is missing and never overwrites what the blueprint already has:
  * the Software Factory reference lane (a domain with kind "factory") and method block (lifecycle, steps, pyramid and controls)
  * optional profile phases and roles without generated agents or Coding Agent assignments
  * architecture.landing_zone (CAF design areas, WAF, CAF and Responsible AI principles) with one zone per business journey
  * canon architecture decisions (ADR-F01 ...) that are not in the blueprint yet
  * it_readiness (preparation items, readiness checks, workstation checks, questions, decisions)
  * feedback_loop: Microsoft's digital feedback loop for the Overview (engage customers, empower employees,
    optimize operations, transform products around Microsoft IQ), with each business journey mapped to one area
    and the signals, actions and outcomes taken from the journey's systems, agents and KPIs
Returns the list of what was added.

fill_feedback_loop(bp, defaults) completes an existing loop: a quadrant linked to journeys gets the signals, actions,
outcomes and use cases it does not have yet from those journeys (used by build_blueprint.py on every build).
"""
from __future__ import annotations

import copy
import importlib.util
import json
import re
from pathlib import Path


def _business(domains):
    return [d for d in domains if isinstance(d, dict) and d.get("kind") != "factory"]


def factory_domain(bp: dict):
    for d in bp.get("domains") or []:
        if isinstance(d, dict) and d.get("kind") == "factory":
            return d
    return None


def _norm(t) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(t or "").lower()).strip()


def _validated_naming_profile(profile):
    """Validate a supplied optional SF2 profile with N1's canonical consumer."""
    if profile is None:
        return None
    if isinstance(profile, (str, Path)):
        profile = json.loads(Path(profile).read_text(encoding="utf-8"))
    module_path = (
        Path(__file__).resolve().parents[2]
        / "frontier-agent-identity"
        / "kit"
        / "scripts"
        / "naming_profile.py"
    )
    try:
        spec = importlib.util.spec_from_file_location(
            "blueprint_sf2_naming_profile",
            module_path,
        )
        if spec is None or spec.loader is None:
            raise ValueError("naming profile validator is unavailable")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except (OSError, ImportError) as exc:
        raise ValueError(f"naming profile validator is unavailable: {exc}") from exc
    return module.validate_profile(profile)


def _reference_factory(dfl, profile):
    """Return the method lane without generated agent or phase assignments."""
    canon = copy.deepcopy(dfl)
    journey = canon.get("journey")
    if isinstance(journey, dict):
        journey.pop("orchestrator", None)
        journey.pop("personas", None)
        journey["agents"] = []
        if profile is not None:
            journey["stages"] = [
                {"id": phase["id"], "name": phase["label"]}
                for phase in profile["phases"]
            ]
    for step in canon.get("steps") or []:
        if isinstance(step, dict):
            step.pop("agent", None)
    canon["phases"] = []
    canon["roles"] = []
    if profile is not None:
        canon["naming_profile"] = {
            "profile_id": profile["profile_id"],
            "revision": profile["revision"],
        }
        canon["method"] = {
            "phases": copy.deepcopy(profile["phases"]),
            "roles": copy.deepcopy(profile["roles"]),
        }
    else:
        canon.pop("naming_profile", None)
        canon.pop("method", None)
    return canon


def _fill_missing(target, source):
    """Copy only absent mapping fields, preserving authored values."""
    if not isinstance(target, dict) or not isinstance(source, dict):
        return 0
    changed = 0
    for key, value in source.items():
        if key not in target:
            target[key] = copy.deepcopy(value)
            changed += 1
        elif isinstance(target[key], dict) and isinstance(value, dict):
            changed += _fill_missing(target[key], value)
    return changed


def _next_factory_id(domains, suffixes=()):
    used = {
        row.get("id")
        for domain in domains
        if isinstance(domain, dict)
        for row in (
            [domain]
            + ([domain["orchestrator"]] if isinstance(domain.get("orchestrator"), dict) else [])
            + list(domain.get("agents") or [])
        )
        if isinstance(row, dict)
    }
    n = len(domains) + 1
    while (
        f"D{n}" in used
        or any(f"D{n}{suffix}" in used for suffix in suffixes)
    ):
        n += 1
    return f"D{n}"


def _replace_exact(value, replacements):
    if isinstance(value, dict):
        for key, item in value.items():
            value[key] = _replace_exact(item, replacements)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            value[index] = _replace_exact(item, replacements)
    elif isinstance(value, str):
        return replacements.get(value, value)
    return value


def _all_agent_ids(domains):
    return {
        row.get("id")
        for domain in domains
        if isinstance(domain, dict)
        for row in (
            ([domain["orchestrator"]] if isinstance(domain.get("orchestrator"), dict) else [])
            + list(domain.get("agents") or [])
        )
        if isinstance(row, dict) and row.get("id")
    }


def _factory_id_map(domain, new_id, domains, old_id=None):
    old_id = old_id or domain.get("id")
    mapping = {}
    if old_id and old_id != new_id:
        mapping[old_id] = new_id
    prefix = (old_id + "-") if old_id else None
    dependent = [domain.get("orchestrator")] + list(domain.get("agents") or [])
    occupied = _all_agent_ids(domains)
    local = {
        agent.get("id")
        for agent in dependent
        if isinstance(agent, dict) and agent.get("id")
    }
    next_agent = 1
    assigned = {}
    seen = set()
    local_counts = {}
    for agent in dependent:
        if isinstance(agent, dict) and agent.get("id"):
            local_counts[agent["id"]] = local_counts.get(agent["id"], 0) + 1

    def fresh():
        nonlocal next_agent
        while True:
            candidate = f"{new_id}-A{next_agent:02d}"
            next_agent += 1
            if candidate not in occupied:
                return candidate

    for agent in dependent:
        if not isinstance(agent, dict) or not isinstance(agent.get("id"), str):
            continue
        old_agent_id = agent["id"]
        replacement = None
        if prefix and old_agent_id.startswith(prefix):
            replacement = new_id + old_agent_id[len(old_id):]
            if replacement in occupied and replacement != old_agent_id:
                replacement = fresh()
        elif sum(
            row.get("id") == old_agent_id
            for candidate in domains
            if isinstance(candidate, dict)
            for row in (
                ([candidate["orchestrator"]]
                 if isinstance(candidate.get("orchestrator"), dict) else [])
                + list(candidate.get("agents") or [])
            )
            if isinstance(row, dict)
        ) > 1:
            replacement = fresh()
        elif local_counts[old_agent_id] > 1 and old_agent_id in seen:
            replacement = fresh()
        if replacement and replacement != old_agent_id:
            mapping.setdefault(old_agent_id, replacement)
            assigned[id(agent)] = replacement
            occupied.add(replacement)
            local.add(replacement)
        seen.add(old_agent_id)
    return mapping, assigned


def _factory_agent_collision(domain, domains):
    other_ids = _all_agent_ids([
        candidate
        for candidate in domains
        if isinstance(candidate, dict) and candidate is not domain
    ])
    local = _all_agent_ids([domain])
    dependent = (
        ([domain["orchestrator"]] if isinstance(domain.get("orchestrator"), dict) else [])
        + list(domain.get("agents") or [])
    )
    ids = [row.get("id") for row in dependent if isinstance(row, dict) and row.get("id")]
    return bool(local & other_ids) or len(ids) != len(set(ids))


def _merge_factory_pair(bp, dfl, profile):
    """Restore the factory domain/block pair without overwriting authored values."""
    domains = bp.setdefault("domains", [])
    existing_domain = factory_domain(bp)
    raw_block = bp.get("factory")
    existing_block = raw_block if isinstance(raw_block, dict) else None
    canonical = _reference_factory(dfl, profile)
    canonical_journey = canonical.pop("journey")
    binding = canonical.get("naming_profile")
    if profile is not None and existing_block is not None:
        authored_binding = existing_block.get("naming_profile")
        if authored_binding is not None and authored_binding != binding:
            raise ValueError("naming profile binding conflict")
        authored_method = existing_block.get("method")
        if authored_method is not None and not isinstance(authored_method, dict):
            raise ValueError("naming profile method must be an object")

    id_map = {}
    id_assignments = {}
    if existing_domain is not None:
        domain = existing_domain
        domain_id = domain.get("id")
        occupied = {
            row.get("id")
            for row in domains
            if isinstance(row, dict) and row is not domain
        }
        if not domain_id:
            requested_id = (
                existing_block.get("journey")
                if existing_block and existing_block.get("journey")
                else None
            )
            domain_id = (
                requested_id
                if requested_id and requested_id not in occupied
                else _next_factory_id(domains)
            )
            id_map, id_assignments = _factory_id_map(
                domain, domain_id, domains, requested_id,
            )
            domain["id"] = domain_id
        elif domain_id in occupied:
            suffixes = [
                row["id"][len(domain_id):]
                for row in [domain.get("orchestrator")] + list(domain.get("agents") or [])
                if (
                    isinstance(row, dict)
                    and isinstance(row.get("id"), str)
                    and row["id"].startswith(domain_id + "-")
                )
            ]
            fresh_id = _next_factory_id(domains, suffixes)
            id_map, id_assignments = _factory_id_map(domain, fresh_id, domains)
            domain_id = fresh_id
            domain["id"] = domain_id
        elif _factory_agent_collision(domain, domains):
            id_map, id_assignments = _factory_id_map(domain, domain_id, domains)
    else:
        requested_id = (
            existing_block.get("journey")
            if existing_block and existing_block.get("journey")
            else _next_factory_id(domains)
        )
        if any(
            isinstance(row, dict)
            and row.get("id") == requested_id
            and row.get("kind") != "factory"
            for row in domains
        ):
            raise ValueError(
                f"factory journey {requested_id} conflicts with a business domain",
            )
        domain = copy.deepcopy(canonical_journey)
        domain["id"] = requested_id
        domain.setdefault("use_cases", [])
        domains.append(domain)
        domain_id = requested_id

    if existing_block is None:
        block = canonical
        bp["factory"] = block
        block_changed = True
    else:
        block = existing_block
        before = copy.deepcopy(block)
        _fill_missing(block, canonical)
        block_changed = block != before

    if block.get("journey") != domain_id:
        block["journey"] = domain_id
        block_changed = True

    if id_map or id_assignments:
        existing_map = block.get("id_map")
        if existing_map is None:
            existing_map = {}
        elif not isinstance(existing_map, dict):
            raise ValueError("factory id_map must be an object")
        for old_id, new_id in id_map.items():
            if old_id in existing_map and existing_map[old_id] != new_id:
                raise ValueError("factory id_map conflict")
        _replace_exact(domain, id_map)
        _replace_exact(block, id_map)
        for agent in [domain.get("orchestrator")] + list(domain.get("agents") or []):
            if isinstance(agent, dict) and id(agent) in id_assignments:
                agent["id"] = id_assignments[id(agent)]
        existing_map.update(id_map)
        if existing_map or block.get("id_map") is not None:
            block["id_map"] = existing_map
        block_changed = True

    if existing_domain is None and existing_block is not None:
        return [f"factory domain {domain_id}"]
    if existing_domain is not None and existing_block is None:
        return [f"factory block {domain_id}"]
    if existing_domain is None and existing_block is None:
        return [f"factory journey {domain_id}"]
    if existing_domain is not None and existing_block is not None and block_changed:
        return [f"factory reference {domain_id}"]
    return []


def add_canon(
    bp: dict,
    dfl: dict,
    parts=("factory", "landing_zone", "adrs", "it_readiness", "feedback_loop", "risks"),
    naming_profile=None,
) -> list:
    added = []
    domains = bp.setdefault("domains", [])
    profile = None
    if "factory" in parts and naming_profile is not None:
        profile = _validated_naming_profile(naming_profile)
    if "factory" in parts and dfl.get("factory"):
        added.extend(_merge_factory_pair(bp, dfl["factory"], profile))
    arch = bp.setdefault("architecture", {})
    if "landing_zone" in parts and dfl.get("landing_zone") and not isinstance(arch.get("landing_zone"), dict):
        lz = copy.deepcopy(dfl["landing_zone"])
        mvp_domains = {u.get("domain") for u in bp.get("use_cases") or [] if isinstance(u, dict) and u.get("mvp")}
        for d in _business(domains):
            for u in d.get("use_cases") or []:
                if isinstance(u, dict) and u.get("mvp"):
                    mvp_domains.add(d.get("id"))
        lz["lz"] = [{"id": f"F{i + 1}", "domain": d.get("id"), "stages": {"DEV": "next" if d.get("id") in mvp_domains else "later", "TEST": "later", "PROD": "later"},
                     "classes": ["public", "internal"], "mvp": d.get("id") in mvp_domains}
                    for i, d in enumerate(_business(domains))]
        arch["landing_zone"] = lz
        added.append("landing zone")
    if "adrs" in parts and dfl.get("adr_canon"):
        have = {x.get("id") for x in arch.get("decisions") or [] if isinstance(x, dict)}
        titles = {_norm(x.get("title")) for x in arch.get("decisions") or [] if isinstance(x, dict)}
        # a canon decision is skipped when the blueprint already has it by id or by title (customer wording wins)
        new = [copy.deepcopy(x) for x in dfl["adr_canon"] if x.get("id") not in have and _norm(x.get("title")) not in titles]
        if new:
            arch["decisions"] = list(arch.get("decisions") or []) + new
            added.append(f"{len(new)} canon decisions")
    if "it_readiness" in parts and dfl.get("it_readiness") and not isinstance(bp.get("it_readiness"), dict):
        bp["it_readiness"] = copy.deepcopy(dfl["it_readiness"])
        added.append("IT readiness")
    if "feedback_loop" in parts and dfl.get("feedback_loop") and not isinstance(bp.get("feedback_loop"), dict):
        bp["feedback_loop"] = feedback_loop(bp, dfl)
        added.append("digital feedback loop")
    if "risks" in parts and dfl.get("risk_canon"):
        reg = bp.get("risks")
        if isinstance(reg, list):
            reg = {"items": reg}
        if not isinstance(reg, dict):
            reg = {}
        have = {x.get("id") for x in reg.get("items") or [] if isinstance(x, dict)}
        titles = {_norm(x.get("title")) for x in reg.get("items") or [] if isinstance(x, dict)}
        new = [copy.deepcopy(x) for x in dfl["risk_canon"] if x.get("id") not in have and _norm(x.get("title")) not in titles]
        if new:
            reg["items"] = list(reg.get("items") or []) + new
            bp["risks"] = reg
            added.append(f"{len(new)} canon risks")
    if isinstance(bp.get("factory"), dict) and dfl.get("factory", {}).get("board") and not isinstance(bp["factory"].get("board"), dict):
        bp["factory"]["board"] = copy.deepcopy(dfl["factory"]["board"])
    return added


# ---------------- digital feedback loop (Overview) ----------------
PILLARS = ("engage_customers", "optimize_operations", "empower_employees", "transform_products")


def _rules(rules) -> list:
    return [r for r in rules or [] if isinstance(r, (list, tuple)) and len(r) == 2]


def _match(text, rules, default=None):
    for pat, key in rules:
        try:
            if re.search(pat, str(text or ""), re.I):
                return key
        except re.error:
            continue
    return default


def _jtext(d: dict) -> str:
    return " ".join(str(d.get(k) or "") for k in ("name", "short_name", "journey_name", "journey_tagline", "function"))


def _derive(q: dict, doms: list, iq_rules: list, approval) -> None:
    """Fill what the quadrant does not have yet from its journeys: systems -> signals (with the Microsoft IQ layer),
    lead or MVP agents -> actions, KPIs -> outcomes, MVP use cases -> use_cases. Never overwrites."""
    if not doms:
        return
    if not q.get("signals"):
        sig = []
        for d in doms:
            for name in [x for x in d.get("systems") or [] if isinstance(x, str) and x.strip()][:4]:
                sig.append({"text": f"{name} ({d.get('short_name') or d.get('name')})", "iq": [_match(name, iq_rules, "fabric")]})
        if sig:
            q["signals"] = sig[:6]
    if not q.get("actions"):
        act = []
        for d in doms:
            team = [a for a in [d.get("orchestrator")] + list(d.get("agents") or []) if isinstance(a, dict) and (a.get("name") or a.get("id"))]
            pick = [a for a in team if a.get("mvp")] or team[1:2] or team[:1]
            seam = d.get("approval_seam") if isinstance(d.get("approval_seam"), str) else approval
            for a in pick[:2]:
                act.append({k: v for k, v in {"text": str(a.get("capability") or a.get("mission") or a.get("name")),
                                               "agents": [a.get("id") or a.get("name")], "approval": seam}.items() if v})
        if act:
            q["actions"] = act[:4]
    if not q.get("outcomes"):
        out = []
        for d in doms:
            for k in [x for x in d.get("kpis") or [] if isinstance(x, dict) and x.get("kpi")][:2]:
                out.append({k2: v for k2, v in {"text": str(k.get("definition") or k["kpi"]), "kpi": k["kpi"], "journey": d.get("id"),
                                                 "src": k.get("src")}.items() if v})
        if out:
            q["outcomes"] = out[:4]
    if not q.get("use_cases"):
        ucs = [u.get("id") for d in doms for u in d.get("use_cases") or [] if isinstance(u, dict) and u.get("id") and u.get("mvp")]
        if ucs:
            q["use_cases"] = ucs[:4]


def feedback_loop(bp: dict, dfl: dict) -> dict:
    """A customer-specific starting point: the canon loop with every business journey mapped to one of the four areas."""
    fl = copy.deepcopy(dfl["feedback_loop"])
    prules, irules = _rules(fl.pop("pillar_rules", None)), _rules(fl.pop("iq_rules", None))
    quads = {q.get("pillar"): q for q in fl.get("quadrants") or [] if isinstance(q, dict) and q.get("pillar") in PILLARS}
    for d in _business(bp.get("domains") or []):
        if not d.get("id"):
            continue
        q = quads.get(_match(_jtext(d), prules, "optimize_operations"))
        if q is not None:
            q.setdefault("journeys", []).append(d["id"])
    approval = bp.get("approval_seam") if isinstance(bp.get("approval_seam"), str) else None
    for q in quads.values():
        doms = [d for d in _business(bp.get("domains") or []) if d.get("id") in (q.get("journeys") or [])]
        if doms:
            # journey-specific content replaces the generic lists
            for k in ("signals", "actions", "outcomes"):
                q.pop(k, None)
            _derive(q, doms, irules, approval)
            for k, v in (("signals", "signal"), ("actions", "action"), ("outcomes", "outcome")):
                if not q.get(k):
                    q[k] = copy.deepcopy(next((x.get(k) for x in dfl["feedback_loop"].get("quadrants") or [] if x.get("pillar") == q.get("pillar")), []))
                elif k != "signals":
                    q.pop(v, None)  # the card shows the first item instead of the generic line
    fl["derived"] = True
    return fl


def fill_feedback_loop(bp: dict, dfl: dict) -> int:
    """Complete an existing loop from the journeys it links (build time). Returns the number of quadrants completed."""
    fl = bp.get("feedback_loop")
    if not isinstance(fl, dict) or not isinstance(dfl.get("feedback_loop"), dict):
        return 0
    irules = _rules(dfl["feedback_loop"].get("iq_rules"))
    approval = bp.get("approval_seam") if isinstance(bp.get("approval_seam"), str) else None
    by_id = {d.get("id"): d for d in _business(bp.get("domains") or []) if d.get("id")}
    n = 0
    for q in fl.get("quadrants") or []:
        if not isinstance(q, dict):
            continue
        doms = [by_id[j] for j in q.get("journeys") or [] if j in by_id]
        before = {k: bool(q.get(k)) for k in ("signals", "actions", "outcomes", "use_cases")}
        _derive(q, doms, irules, approval)
        if any(bool(q.get(k)) != v for k, v in before.items()):
            n += 1
    return n


def load_defaults(path) -> dict:
    with open(path, encoding="utf-8-sig") as fh:
        return json.load(fh)
