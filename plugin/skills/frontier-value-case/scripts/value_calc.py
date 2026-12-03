#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Calculates the value case (frontier-value/1.0) in CHF and writes the results into the file.

Usage:
  python value_calc.py --value value.json [--finops finops.json] [--out value.json]

Per use case and month: each lever's formula over the assumption register (the realisation factor sits in
the formula), the adoption ramp per quarter, and the run cost of the use case's agents from the FinOps
results (finops_calc.py first; variable costs follow the ramp). Views: budget (cash and revenue), economic
(budget plus realised capacity) and risk reduction, always separate; levers with "booked": false are shown,
never counted; levers that depend on a rejected assumption are left out. NPV at the discount rate (annual
discounting, build at year 0), ROI = NPV / PV cost, payback in months (undiscounted), break-even value of one
assumption. Sensitivity: every assumption at its low and high with the others at base (costs held at base);
the ten largest NPV swings become the workshop questions. Scenarios: weak and strong, each assumption at the
end that lowers or raises the NPV. Standard library only.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import sys
from pathlib import Path

from fv_expr import MissingInput, evaluate, names, register_of, resolve

CASH, CAPACITY, RISK = {"cash", "revenue"}, {"capacity"}, {"risk"}
CONF = {"high": 3, "medium": 2, "low": 1}
FINOPS_PREVIEW = Path(__file__).resolve().parents[2] / "frontier-finops/scripts/finops_preview.py"


def has_finops_dependency(doc) -> bool:
    """Known model/provenance markers, including legacy and forged GA artifacts."""
    if isinstance(doc, dict):
        if str(doc.get("schema", "")).startswith("frontier-finops/"):
            return True
        if "finops_preview" in doc or doc.get("finops"):
            return True
        if doc.get("agents_costed") or doc.get("cost_modelled") or doc.get("scope") == "finops":
            return True
        return any(has_finops_dependency(v) for key, v in doc.items() if key != "vars")
    if isinstance(doc, list):
        return any(has_finops_dependency(v) for v in doc)
    return False


def preview_helper():
    """Load the optional owner only at a requested/consumed Preview boundary."""
    if not FINOPS_PREVIEW.is_file():
        raise ValueError("Preview cost data requires frontier-finops/scripts/finops_preview.py; "
                         "install the optional frontier-finops skill next to frontier-value-case "
                         "or omit FinOps-derived inputs")
    spec = importlib.util.spec_from_file_location("frontier_finops_preview", FINOPS_PREVIEW)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    return helper


def preview_for(doc: dict, *, acknowledge_finops_preview: bool = False, fin=None,
                operation="consume-value", blueprint=None) -> dict | None:
    """Lazy optional boundary: a core value import/run never loads FinOps."""
    if not isinstance(doc, dict):
        raise ValueError("value input must be an object")
    is_finops_model = str(doc.get("schema", "")).startswith("frontier-finops/") or doc is fin
    if fin is None and is_finops_model:
        fin = doc
    if fin is None and not has_finops_dependency(doc) and not has_finops_dependency(blueprint):
        return None
    helper = preview_helper()
    helper.require_preview_ack(acknowledge_finops_preview)

    def markers(obj):
        if isinstance(obj, dict):
            if "finops_preview" in obj:
                yield obj["finops_preview"]
            for key, child in obj.items():
                if key not in {"finops_preview", "vars"}:
                    yield from markers(child)
        elif isinstance(obj, list):
            for child in obj:
                yield from markers(child)
    inherited = {}
    for marker in markers([(fin or {}).get("results"), doc.get("results"), fin, doc, blueprint]):
        # Validate every marker before mutations. Old acknowledgement is not used.
        helper.preview_metadata(acknowledge_finops_preview, operation=operation, inherited=marker)
        if not inherited.get("provenance") and marker.get("provenance"):
            inherited = marker
    if operation == "calculate-value" and fin is not None:
        inherited = helper.validate_finops_results(fin, value=doc, register=register_of(doc, fin),
                                                   acknowledge_finops_preview=acknowledge_finops_preview)
    if operation == "apply-value" and has_finops_dependency(doc):
        inherited = helper.validate_value_results(doc, blueprint=blueprint,
                                                  acknowledge_finops_preview=acknowledge_finops_preview)
    return helper.preview_metadata(acknowledge_finops_preview, operation=operation,
                                   finops=fin, value=None if is_finops_model else doc,
                                   blueprint=blueprint, inherited=inherited,
                                   consume_finops_results=fin is not None and operation != "feedback",
                                   consume_value_results=operation == "apply-value")


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def ramp_factor(ramp, m: int) -> float:
    if not ramp:
        return 1.0
    return float(ramp[min((m - 1) // 3, len(ramp) - 1)])


def deps_of(uc: dict, expr, register: dict) -> list:
    """Assumption ids behind a formula, following the use case's variables."""
    spec, seen, out, todo = uc.get("vars") or {}, set(), set(), list(names(expr))
    while todo:
        n = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        s = spec.get(n)
        if isinstance(s, str) and s in register:
            out.add(s)
        elif isinstance(s, str):
            todo += names(s)
    return sorted(out)


def uc_costs(uc: dict, fin_results: dict | None):
    """Return arithmetic coverage of the existing costs, not price or permission validation."""
    ids = uc.get("agents", [])
    if not isinstance(ids, list) or any(not isinstance(i, str) or not i for i in ids):
        raise ValueError("use case agents must be a list of nonempty ids")
    ids = list(dict.fromkeys(ids))
    components = ("fixed_month", "variable_month", "build")
    if fin_results is None:
        return None, None, None, [], {"status": "unavailable", "missing": [{"reason": "cost_model_unavailable"}]}
    if not isinstance(fin_results, dict) or not isinstance(fin_results.get("agents"), list):
        raise ValueError("cost results need an agents list")
    agents = {}
    for row in fin_results["agents"]:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"]:
            raise ValueError("cost agent needs a nonempty id")
        if row["id"] in agents:
            raise ValueError("duplicate cost agent id")
        agents[row["id"]] = row
    missing, modelled = [], []
    sums = [0.0, 0.0, 0.0]
    for aid in ids:
        row = agents.get(aid)
        if row is None:
            missing.append({"agent": aid, "reason": "agent_cost_unavailable"})
            continue
        absent = []
        for index, component in enumerate(components):
            value = row.get(component)
            if value is None:
                absent.append(component)
            elif isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                raise ValueError("cost components must be finite nonnegative numbers")
            else:
                sums[index] += value
        if absent:
            missing.append({"agent": aid, "reason": "cost_components_unresolved", "components": absent})
        else:
            modelled.append(aid)
    source_gaps = fin_results.get("missing", [])
    if not isinstance(source_gaps, list) or any(not isinstance(gap, dict) for gap in source_gaps):
        raise ValueError("cost result gaps must be a list of objects")
    for gap in source_gaps:
        if gap.get("agent") in ids:
            missing.append({"agent": gap["agent"], "reason": "source_cost_inputs_unresolved"})
            if gap["agent"] in modelled:
                modelled.remove(gap["agent"])
    basis = {"status": "incomplete" if missing else "complete", "missing": missing}
    if missing:
        return None, None, None, modelled, basis
    return *sums, modelled, basis


def uc_eval(uc: dict, register: dict, doc: dict, fin_results, scenario="base", overrides=None) -> dict:
    env = resolve(uc.get("vars") or {}, register, scenario, overrides)
    ramp = uc.get("adoption_ramp") or doc.get("adoption_ramp") or [1.0]
    horizon = int(doc.get("horizon_years", 3))
    rate = float(doc.get("discount_rate") or 0.0)
    levers = []
    for lv in uc.get("levers", []):
        deps = deps_of(uc, lv["formula"], register)
        rejected = any(str(register[i].get("status", "")).lower() == "rejected" for i in deps if not (overrides and i in overrides))
        monthly = 0.0 if rejected else evaluate(lv["formula"], env)
        levers.append({"id": lv.get("id"), "name": lv.get("name", ""), "driver": lv.get("driver", "efficiency"),
                       "category": lv.get("category", "capacity"), "formula": lv["formula"], "monthly": monthly,
                       "booked": bool(lv.get("booked", True)) and not rejected, "rejected": rejected,
                       "ramp": bool(lv.get("ramp", True)), "assumptions": deps, "note": lv.get("note", "")})
    fixed, var, build, modelled, basis = uc_costs(uc, fin_results)
    complete = basis["status"] == "complete"
    years = [{"budget": 0.0, "economic": 0.0, "risk": 0.0, "cost": 0.0 if complete else None} for _ in range(horizon)]
    cum, payback = -build if complete else None, None
    for m in range(1, horizon * 12 + 1):
        f = ramp_factor(ramp, m)
        part = lambda cats: sum(x["monthly"] * (f if x["ramp"] else 1.0) for x in levers if x["booked"] and x["category"] in cats)
        cash, cap, risk = part(CASH), part(CAPACITY), part(RISK)
        y = years[(m - 1) // 12]
        y["budget"] += cash
        y["economic"] += cash + cap
        y["risk"] += risk
        if complete:
            cost = fixed + var * f
            y["cost"] += cost
            net = cash + cap - cost
            if payback is None and net > 0 and cum + net >= 0:
                payback = (m - 1) + (-cum / net if cum < 0 else 0.0)
            cum += net
    disc = [1.0 / (1.0 + rate) ** (i + 1) for i in range(horizon)]
    pv = {k: sum(years[i][k] * disc[i] for i in range(horizon)) for k in ("budget", "economic", "risk")}
    pv["cost"] = sum(years[i]["cost"] * disc[i] for i in range(horizon)) if complete else None
    pv_cost = build + pv["cost"] if complete else None
    full = {k: sum(x["monthly"] for x in levers if x["booked"] and x["category"] in cats)
            for k, cats in (("budget", CASH), ("capacity", CAPACITY), ("risk", RISK))}
    full["economic"] = full["budget"] + full["capacity"]
    return {"id": uc.get("id"), "levers": levers, "years": years, "pv": pv,
            "pv_benefits": pv["economic"], "pv_budget_benefits": pv["budget"],
            "pv_cost": pv_cost, "build": build, "cost_basis": basis,
            "npv": pv["economic"] - pv_cost if complete else None,
            "npv_budget": pv["budget"] - pv_cost if complete else None,
            "roi": (pv["economic"] - pv_cost) / pv_cost if complete and pv_cost != 0 else None,
            "payback_months": payback, "monthly_full": full, "cost_month_full": fixed + var if complete else None,
            "agents_costed": modelled, "agents_missing_cost": [i for i in uc.get("agents", []) if i not in modelled]}


def break_even(uc, register, doc, fin_results, aid):
    if uc_costs(uc, fin_results)[4]["status"] != "complete":
        return None
    a = register.get(aid)
    if not a or a.get("base") is None:
        return None
    def gap(x):
        r = uc_eval(uc, register, doc, fin_results, overrides={aid: x})
        return r["monthly_full"]["economic"] - r["cost_month_full"]
    hi = max(abs(float(a.get("base") or 0)), abs(float(a.get("high") or 0)), 1e-9) * 100.0
    lo = 0.0
    glo, ghi = gap(lo), gap(hi)
    if (glo > 0) == (ghi > 0):
        return {"assumption": aid, "value": None, "always_positive": glo > 0}
    for _ in range(80):
        mid = (lo + hi) / 2
        gm = gap(mid)
        if (gm > 0) == (glo > 0):
            lo, glo = mid, gm
        else:
            hi = mid
    return {"assumption": aid, "value": (lo + hi) / 2}


def portfolio(doc, register, fin_results, scenario="base", overrides=None):
    out, missing = [], []
    for uc in doc.get("use_cases", []):
        try:
            out.append(uc_eval(uc, register, doc, fin_results, scenario, overrides))
        except MissingInput as exc:
            missing.append({"use_case": uc.get("id"), "assumptions": exc.ids})
    return out, missing


def totals_of(rows, *, expected_ids=None):
    expected = set(expected_ids) if expected_ids is not None else {r["id"] for r in rows}
    omitted = sorted(expected - {r["id"] for r in rows})
    bases = [r["cost_basis"] for r in rows]
    complete = bool(rows) and not omitted and all(b["status"] == "complete" for b in bases)
    unavailable = not omitted and (not rows or all(b["status"] == "unavailable" for b in bases))
    missing = [{"use_case": r["id"], **gap} for r in rows for gap in r["cost_basis"]["missing"]]
    missing += [{"use_case": uid, "reason": "use_case_inputs_unresolved"} for uid in omitted]
    if not rows and not missing:
        missing = [{"reason": "cost_model_unavailable"}]
    t = {"cost_basis": {"status": "complete" if complete else ("unavailable" if unavailable else "incomplete"),
                        "missing": missing},
         "pv_benefits": sum(r["pv"]["economic"] for r in rows),
         "pv_budget_benefits": sum(r["pv"]["budget"] for r in rows),
         "economic_year": sum(r["monthly_full"]["economic"] for r in rows) * 12,
         "budget_year": sum(r["monthly_full"]["budget"] for r in rows) * 12,
         "risk_year": sum(r["monthly_full"]["risk"] for r in rows) * 12}
    for key in ("npv", "npv_budget", "pv_cost", "build"):
        t[key] = sum(r[key] for r in rows) if complete else None
    t["cost_year"] = sum(r["cost_month_full"] for r in rows) * 12 if complete else None
    t["roi"] = t["npv"] / t["pv_cost"] if complete and t["pv_cost"] != 0 else None
    return t


def run(doc: dict, fin: dict | None, *, acknowledge_finops_preview: bool = False) -> dict:
    preview = preview_for(doc, acknowledge_finops_preview=acknowledge_finops_preview,
                          fin=fin, operation="calculate-value")
    if preview and fin is None:
        raise ValueError("Preview-derived value requires --finops with its source cost model to recalculate; "
                         "acknowledgement alone cannot replace or erase cost provenance")
    if fin is not None and not fin.get("results"):
        raise ValueError("FinOps input has no results: run finops_calc.py with --acknowledge-finops-preview first")
    register = register_of(doc, fin or {})
    fin_results = (fin or {}).get("results")
    base_rows, missing = portfolio(doc, register, fin_results)
    expected_ids = {u["id"] for u in doc.get("use_cases", [])}
    base_totals = totals_of(base_rows, expected_ids=expected_ids)
    base_npv = base_totals["npv"]
    metric = "npv" if base_totals["cost_basis"]["status"] == "complete" else "pv_benefits"
    used = sorted({i for r in base_rows for lv in r["levers"] for i in lv["assumptions"]})
    sens = []
    for aid in used:
        a = register[aid]
        if a.get("low") is None or a.get("high") is None or str(a.get("status", "")).lower() == "rejected":
            continue
        lo_rows, _ = portfolio(doc, register, fin_results, overrides={aid: a["low"]})
        hi_rows, _ = portfolio(doc, register, fin_results, overrides={aid: a["high"]})
        nl = totals_of(lo_rows, expected_ids=expected_ids)[metric]
        nh = totals_of(hi_rows, expected_ids=expected_ids)[metric]
        sens.append({"id": aid, "metric": metric, "low": nl, "high": nh,
                     "npv_low": nl if metric == "npv" else None, "npv_high": nh if metric == "npv" else None,
                     "swing": abs(nh - nl)})
    sens.sort(key=lambda x: -x["swing"])
    for i, s in enumerate(sens):
        s["rank"] = i + 1
    weak = {s["id"]: (register[s["id"]]["low"] if s["low"] <= s["high"] else register[s["id"]]["high"]) for s in sens}
    strong = {s["id"]: (register[s["id"]]["high"] if s["low"] <= s["high"] else register[s["id"]]["low"]) for s in sens}
    scen = {"weak": totals_of(portfolio(doc, register, fin_results, overrides=weak)[0], expected_ids=expected_ids),
            "base": base_totals,
            "strong": totals_of(portfolio(doc, register, fin_results, overrides=strong)[0], expected_ids=expected_ids)}
    rank = {s["id"]: s for s in sens}
    ucs = []
    for uc, r in zip([u for u in doc.get("use_cases", []) if u.get("id") in {x["id"] for x in base_rows}], base_rows):
        deps = sorted({i for lv in r["levers"] for i in lv["assumptions"]})
        be_id = uc.get("break_even_on") or next((s["id"] for s in sens if s["id"] in deps), None)
        be = break_even(uc, register, doc, fin_results, be_id) if be_id else None
        confs = [CONF.get(str(register[i].get("confidence", "low")).lower(), 1) for i in deps]
        st = [str(register[i].get("status", "open")).lower() for i in deps]
        done = sum(1 for x in st if x in ("confirmed", "adjusted"))
        r.update({"name": uc.get("name", ""), "agents": uc.get("agents", []), "assumptions": deps,
                  "confidence": {3: "high", 2: "medium", 1: "low"}[min(confs)] if confs else "low",
                  "status": "validated" if deps and done == len(deps) else ("partly validated" if done else "hypothesis"),
                  "open_assumptions": sum(1 for x in st if x == "open"),
                  "break_even": be,
                  "weak": next((x for x in portfolio({**doc, "use_cases": [uc]}, register, fin_results, overrides=weak)[0]), None),
                  "strong": next((x for x in portfolio({**doc, "use_cases": [uc]}, register, fin_results, overrides=strong)[0]), None)})
        # range: individual effects combined by root-sum-square (independent uncertainties); corners kept as weak/strong
        base_y = r["monthly_full"]["economic"] * 12
        down = up = 0.0
        for aid in deps:
            a = register[aid]
            if a.get("low") is None or a.get("high") is None or str(a.get("status", "")).lower() == "rejected":
                continue
            ys = [uc_eval(uc, register, doc, fin_results, overrides={aid: a[k]})["monthly_full"]["economic"] * 12 - base_y for k in ("low", "high")]
            down += min(0.0, *ys) ** 2
            up += max(0.0, *ys) ** 2
        r["range_year"] = {"low": max(0.0, base_y - down ** 0.5), "base": base_y, "high": base_y + up ** 0.5,
                           "weak": (r["weak"] or r)["monthly_full"]["economic"] * 12, "strong": (r["strong"] or r)["monthly_full"]["economic"] * 12,
                           "method": "root-sum-square of the individual effects"}
        r.pop("weak"), r.pop("strong")
        ucs.append(r)
    questions = [dict(rank[s["id"]], **{k: register[s["id"]].get(k) for k in ("statement", "question", "owner", "unit", "low", "base", "high", "confidence", "source_type")})
                 for s in [x for x in sens if x["swing"] > 0][:10]]
    result = {"use_cases": ucs, "totals": base_totals, "inputs_needed": missing,
              "cost_basis": base_totals["cost_basis"], "sensitivity_metric": metric, "sensitivity": sens,
              "questions": questions, "scenarios": scen, "npv_base": base_npv}
    if preview:
        helper = preview_helper()
        restrictions = helper.privacy_flags(preview)
        result["finops_preview"] = preview
        related = {a["id"]: a for a in fin.get("agents", [])}
        related.update({a["id"]: a for a in fin["results"]["agents"]})
        related.update({gap["agent"]: gap for gap in fin["results"]["missing"]})
        aggregate = dict(restrictions)
        for row in ucs:
            row["finops_preview"] = preview
            ancestors = [related[i] for i in row.get("agents", []) if i in related]
            row_flags = helper.inherit_restrictions(restrictions, *ancestors)
            row.update(row_flags)
            if helper.is_private(row):
                aggregate.update(helper.inherit_restrictions(aggregate, row))
        result.update(aggregate)
        result["totals"].update(aggregate)
        for totals in scen.values():
            totals.update(aggregate)
        helper.bind_calculation(result, "value", doc, acknowledge_finops_preview=acknowledge_finops_preview)
    return result


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--value", required=True)
    ap.add_argument("--finops", help="finops.json with results (run finops_calc.py first)")
    ap.add_argument("--out", help="defaults to --value (results are written into the file)")
    ap.add_argument("--acknowledge-finops-preview", action="store_true")
    a = ap.parse_args(argv)
    try:
        doc = load(a.value)
        fin = load(a.finops) if a.finops else None
        preview = preview_for(doc, fin=fin, operation="prepare-value",
                              acknowledge_finops_preview=a.acknowledge_finops_preview)
        if preview:
            doc.update(preview_helper().privacy_flags(preview))
        res = run(doc, fin, acknowledge_finops_preview=a.acknowledge_finops_preview)
        doc["results"] = res
        if "finops_preview" in res:
            doc["finops_preview"] = res["finops_preview"]
        serialized = json.dumps(doc, indent=1, ensure_ascii=False, allow_nan=False) + "\n"
    except (OSError, ValueError, KeyError, TypeError, OverflowError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    Path(a.out or a.value).write_text(serialized, encoding="utf-8", newline="\n")
    t = res["totals"]
    print(json.dumps({**({**preview_helper().inherit_restrictions(
                            preview_helper().privacy_flags(res["finops_preview"]), res, t),
                         "finops_preview": res["finops_preview"]} if "finops_preview" in res else {}),
                      "use_cases": len(res["use_cases"]), "inputs_needed": res["inputs_needed"],
                      "npv": round(t["npv"], 2) if t["npv"] is not None else None,
                      "roi": round(t["roi"], 4) if t["roi"] is not None else None,
                      "cost_basis": t["cost_basis"], "sensitivity_metric": res["sensitivity_metric"],
                      "pv_benefits": round(t["pv_benefits"], 2),
                      "economic_per_year": round(t["economic_year"], 2), "budget_per_year": round(t["budget_year"], 2),
                      "top_assumptions": [q["id"] for q in res["questions"][:5]], "out": a.out or a.value}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
