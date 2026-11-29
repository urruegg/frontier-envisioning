#!/usr/bin/env python3
# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Writes the value case into a Frontier Company Blueprint: business value per use case and the assumption register.

Usage:
  python apply_value.py --blueprint blueprint.json --value value.json --out blueprint.json

Run value_calc.py first. Each use case with a value case gets "business_value" (range per year, budget, capacity and
risk views, cost, NPV, ROI, payback, break-even, levers, assumptions, status); the blueprint gets
"value_case" (assumption register ranked by effect on NPV, workshop questions, totals, discipline, sources).
The Use cases page then sizes the matrix bubbles by value and lists the assumptions to clarify.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from value_calc import has_finops_dependency, preview_for, preview_helper, totals_of

KEEP = ("id", "statement", "unit", "low", "base", "high", "source_type", "confidence", "src", "owner", "question", "status", "note")
NULL_FIELDS = frozenset({
    "build", "cost_year", "cost_month_full", "pv_cost", "npv", "npv_budget", "roi", "payback_months", "break_even",
    "npv_low", "npv_high", "swing_npv", "swing_pv_benefits",
})
DISCIPLINE = [
    "Cash, capacity and risk stay apart: released time is capacity until the customer names a spend that stops.",
    "Every benefit is counted once, net of new review, standby and run effort.",
    "A baseline is measured before the agents touch the process.",
    "Released hours are multiplied by a realisation factor (default 50%, sensitivity 25-75%).",
    "Benchmarks are priors, not facts: Microsoft-commissioned studies of US composite firms set ranges, never customer numbers.",
    "No ROI claim beyond the data; value is measured per process, team or agent, never per employee.",
]
SOURCES = [
    {"id": "C1", "title": "Measure the ROI and business value of AI agents (Microsoft Learn)", "url": "https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-business-value-overview"},
    {"id": "C2", "title": "Agents hub: monitor, measure and report value (Microsoft Learn)", "url": "https://learn.microsoft.com/en-us/agents/center-of-excellence/measure-report-value"},
    {"id": "C3", "title": "Cloud Adoption Framework: business plan for AI agents", "url": "https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/business-strategy-plan"},
]


def r2(x):
    """Money keeps cents; small numbers (shares, rates, ratios) keep six significant digits."""
    if not isinstance(x, float):
        return x
    return round(x, 2) if abs(x) >= 1000 else float(f"{x:.6g}")


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items() if v is not None or k in NULL_FIELDS}
    if isinstance(o, list):
        return [clean(v) for v in o]
    return r2(o)


def validated_cost_results(doc: dict, res: dict, *, preview: dict | None) -> dict:
    """Preflight every financial scope; never repair an unpriced claim into success."""
    def invalid(detail):
        raise ValueError(f"value results have invalid cost availability: {detail}; recalculate with value_calc.py")

    rows, totals, scenarios = res.get("use_cases"), res.get("totals"), res.get("scenarios")
    if (not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows)
            or not isinstance(totals, dict) or not isinstance(scenarios, dict)
            or not {"weak", "base", "strong"} <= scenarios.keys()
            or any(not isinstance(scope, dict) for scope in scenarios.values())):
        invalid("use cases, totals and scenarios are required")
    requested = {u["id"]: u.get("agents", []) for u in doc.get("use_cases", [])}
    scopes = [res, *rows, totals, *scenarios.values()]
    # Only the value document's owner-validated cost lineage counts, not a
    # caller's completeness label or Preview ancestry inherited from the blueprint.
    owned_source = preview is not None and has_finops_dependency(doc)
    source_agents = None
    if owned_source:
        source_rows = preview["provenance"]["inputs"]["finops_results"].get("agents")
        if (not isinstance(source_rows, list)
                or any(not isinstance(agent, dict) or not isinstance(agent.get("id"), str) or not agent["id"]
                       for agent in source_rows)):
            invalid("consumed cost results require agent coverage records")
        source_agents = {agent["id"] for agent in source_rows}
    legacy = all("cost_basis" not in scope for scope in scopes)
    if legacy:
        # preview_for has already validated the existing owner's calculation lineage.
        # Only covered legacy costs can acquire the output-only completeness label.
        if (not owned_source or not rows or res.get("inputs_needed")
                or {r["id"] for r in rows} != requested.keys()):
            invalid("legacy costs require supported calculation coverage")

    def basis_of(scope):
        if legacy:
            return {"status": "complete", "missing": []}
        basis = scope.get("cost_basis")
        if (not isinstance(basis, dict) or basis.get("status") not in ("complete", "incomplete", "unavailable")
                or not isinstance(basis.get("missing"), list)
                or any(not isinstance(gap, dict) for gap in basis["missing"])):
            invalid("each scope requires a structured cost_basis")
        if (basis["status"] == "complete") == bool(basis["missing"]):
            invalid("status contradicts the missing-cost report")
        if basis["status"] == "complete" and not owned_source:
            invalid("complete costs require supported cost-model calculation lineage")
        return basis

    def check_fields(scope, fields, basis):
        for key in fields:
            if key not in scope:
                invalid(f"{key} must be explicit")
            value = scope[key]
            if basis["status"] != "complete":
                if value is not None:
                    invalid(f"{key} must be null without complete costs")
            elif value is None and key in ("roi", "payback_months"):
                continue
            elif isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                invalid(f"{key} must be a finite number")
            elif key in ("build", "cost_month_full", "cost_year", "pv_cost", "cost") and value < 0:
                invalid(f"{key} must be nonnegative")

    financial = ("build", "pv_cost", "npv", "npv_budget", "roi")
    checked_rows = []
    for row in rows:
        basis = basis_of(row)
        check_fields(row, (*financial, "cost_month_full", "payback_months"), basis)
        if basis["status"] != "complete" and row.get("break_even") is not None:
            invalid("break_even must be null without complete costs")
        if basis["status"] == "complete":
            required, costed = requested.get(row["id"]), row.get("agents_costed")
            if (not isinstance(required, list) or not isinstance(costed, list)
                    or any(not isinstance(aid, str) or not aid for aid in [*required, *costed])
                    or row.get("agents_missing_cost") or set(required) != set(costed)):
                invalid("complete use case requires all requested agent costs")
            if not set(costed) <= source_agents:
                invalid("use case agent costs are absent from consumed cost results")
        if not isinstance(row.get("pv"), dict) or not isinstance(row.get("years"), list):
            invalid("use case present values and years are required")
        check_fields(row["pv"], ("cost",), basis)
        for year in row["years"]:
            if not isinstance(year, dict):
                invalid("year must be an object")
            check_fields(year, ("cost",), basis)
        checked_rows.append({**row, "cost_basis": basis,
                             "pv_benefits": row["pv"]["economic"], "pv_budget_benefits": row["pv"]["budget"]})
    expected = totals_of(checked_rows, expected_ids=requested)["cost_basis"]["status"]
    def checked_total(scope):
        basis = basis_of(scope)
        check_fields(scope, (*financial, "cost_year"), basis)
        if basis["status"] != expected:
            invalid("portfolio or scenario omits unresolved use cases")
        return {**scope, "cost_basis": basis}
    checked_totals = checked_total(totals)
    checked_scenarios = {name: checked_total(scope) for name, scope in scenarios.items()}
    basis = basis_of(res)
    check_fields(res, ("npv_base",), basis)
    if basis["status"] != expected:
        invalid("result contradicts portfolio availability")
    metric = "npv" if expected == "complete" else "pv_benefits"
    if not legacy and res.get("sensitivity_metric") != metric:
        invalid("sensitivity metric contradicts cost availability")
    for effect in res.get("sensitivity", []):
        if not legacy and effect.get("metric") != metric:
            invalid("assumption sensitivity contradicts cost availability")
        check_fields(effect, ("npv_low", "npv_high"), basis)
    return {**res, "use_cases": checked_rows, "totals": checked_totals, "scenarios": checked_scenarios,
            "cost_basis": basis, "sensitivity_metric": metric}


def apply(bp: dict, doc: dict, *, acknowledge_finops_preview: bool = False) -> dict:
    preview = preview_for(doc, acknowledge_finops_preview=acknowledge_finops_preview,
                          operation="apply-value", blueprint=bp)
    global_restrictions = preview_helper().privacy_flags(preview) if preview else {}
    restrictions = dict(global_restrictions)
    res = doc.get("results") or {}
    if not res:
        raise ValueError("value.json has no results: run value_calc.py first")
    res = validated_cost_results(doc, res, preview=preview)
    if res.get("internal") is True:
        restrictions["internal"] = True
    if str(res.get("visibility", "")).lower() == "internal":
        restrictions["visibility"] = "internal"
    reg = {a["id"]: a for a in doc.get("assumptions", [])}
    sens = {s["id"]: s for s in res.get("sensitivity", [])}
    where = {}
    for u in doc.get("use_cases", []):
        for r in res.get("use_cases", []):
            if r["id"] == u.get("id"):
                for aid in r.get("assumptions", []):
                    where.setdefault(aid, []).append(u["id"])
    ucs = [u for d in bp.get("domains", []) for u in d.get("use_cases", []) or []] + list(bp.get("use_cases", []) or [])
    by_id = {u.get("id"): u for u in ucs}
    applied, unknown = [], []
    for r in res.get("use_cases", []):
        u = by_id.get(r["id"])
        if u is None:
            unknown.append(r["id"])
            continue
        be = r.get("break_even")
        if be:
            a = reg.get(be.get("assumption"), {})
            be = dict(be, statement=a.get("statement"), unit=a.get("unit"))
        mf = r["monthly_full"]
        u["business_value"] = clean({
            "status": r["status"], "confidence": r["confidence"], "open_assumptions": r["open_assumptions"],
            "range_year": r["range_year"], "economic_year": mf["economic"] * 12, "budget_year": mf["budget"] * 12,
            "capacity_year": mf["capacity"] * 12, "risk_year": mf["risk"] * 12,
            "cost_year": r["cost_month_full"] * 12 if r["cost_month_full"] is not None else None, "build": r["build"],
            "pv_cost": r["pv_cost"], "cost_basis": r.get("cost_basis"),
            "pv_benefits": r.get("pv_benefits"), "pv_budget_benefits": r.get("pv_budget_benefits"),
            "npv": r["npv"], "npv_budget": r["npv_budget"], "roi": r["roi"], "payback_months": r["payback_months"], "break_even": be,
            "levers": [{"name": x["name"], "driver": x["driver"], "category": x["category"], "formula": x["formula"], "annual": x["monthly"] * 12,
                        "booked": x["booked"], "rejected": x["rejected"], "note": x.get("note") or None, "assumptions": x["assumptions"]} for x in r["levers"]],
            "assumptions": r["assumptions"], "agents_missing_cost": r.get("agents_missing_cost") or None})
        if preview:
            u["business_value"]["finops_preview"] = preview
            u["business_value"].update(preview_helper().inherit_restrictions(global_restrictions, r))
        applied.append(r["id"])
    ass = []
    metric = res.get("sensitivity_metric", "npv")
    for aid, a in reg.items():
        if aid not in where:
            continue
        row = {k: a.get(k) for k in KEEP}
        effect = sens.get(aid, {})
        row.update({"use_cases": where[aid], "rank": effect.get("rank"), "sensitivity_metric": metric,
                    "swing_npv": effect.get("swing") if metric == "npv" else None,
                    "swing_pv_benefits": effect.get("swing") if metric == "pv_benefits" else None})
        ass.append(row)
    ass.sort(key=lambda x: (x["rank"] is None, x["rank"] or 0))
    bp["value_case"] = clean({"title": doc.get("title"), "status": doc.get("status", "hypothesis"), "version": doc.get("version"), "date": doc.get("date"),
                              "currency": doc.get("currency", "CHF"), "horizon_years": doc.get("horizon_years"), "discount_rate": doc.get("discount_rate"),
                              "realisation_default": doc.get("realisation_default"), "totals": res.get("totals"), "scenarios": res.get("scenarios"),
                              "cost_basis": res.get("cost_basis"), "sensitivity_metric": metric,
                              "assumptions": ass, "questions": [q["id"] for q in res.get("questions", [])], "inputs_needed": res.get("inputs_needed"),
                              "discipline": doc.get("discipline") or DISCIPLINE, "sources": doc.get("sources") or SOURCES})
    summary = {"applied": applied, "unknown_use_cases": unknown, "assumptions": len(ass)}
    if preview:
        bp["value_case"]["finops_preview"] = preview
        bp["value_case"].update(restrictions)
        summary["finops_preview"] = preview
        summary.update(restrictions)
    return summary


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--blueprint", required=True)
    ap.add_argument("--value", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--acknowledge-finops-preview", action="store_true")
    a = ap.parse_args(argv)
    try:
        bp = json.loads(Path(a.blueprint).read_text(encoding="utf-8"))
        doc = json.loads(Path(a.value).read_text(encoding="utf-8"))
        summary = apply(bp, doc, acknowledge_finops_preview=a.acknowledge_finops_preview)
    except (OSError, ValueError, KeyError, TypeError, OverflowError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    Path(a.out).write_text(json.dumps(bp, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(dict(summary, out=a.out), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
