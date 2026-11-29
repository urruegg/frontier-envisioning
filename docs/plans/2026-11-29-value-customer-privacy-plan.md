# Value correctness and customer privacy Feature Implementation Plan

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-11-29 |
| Author | AI assistant; AI-assisted local planning from the approved specification and current source |
| Status | Draft local plan; not approved, not Ready; no implementation or publication |
| Scope | D1/D2/D4 only, unreleased 1.11.1 candidate |
| References | [Catalogue](README.md), [Issue #87](https://github.com/urruegg/frontier-envisioning/issues/87), [PR #96](https://github.com/urruegg/frontier-envisioning/pull/96), [Idea](../ideas/2026-11-27-cowork-install-compatibility.md), [Approved specification](../specs/2026-11-29-value-customer-privacy-design.md), [SPRINT-014](../sprints/SPRINT-014-cowork-install-compatibility.md), [AGENTS](../../AGENTS.md), [PRD](../prd.md), [Solution design](../solution-design.md) |

> **REQUIRED:** Use `subagent-driven-development` for the human-selected delivery method; use `executing-plans` for bounded execution/checkpoint discipline. The parent loaded the available SDK Superpowers `writing-plans` skill. Do not execute before actual human approval of these final contents and verified readiness.

**Goal:** Correct missing-cost arithmetic and preserve safe customer identity and question exports without restoring FinOps or adding a cost-input format.

**Architecture:** Producer-first explicit availability; existing audience projection before identity derivation; isolated generation, certification and fail-closed publication.

**Tech Stack:** Python 3.11 standard-library plugin scripts, unittest, JavaScript node:test/happy-dom renderer tests, Playwright, existing repository builders and documentation checkers.

## Authority and readiness

The actual current conversation approves the written specification at
`8f4031371b9b0b0023e2b84b030c0d2bebe10f03` with
`approve_written_spec=true`. Its older pending-review prose is a historical
snapshot, not a reason to request the same specification approval again.
The new plan needs its own actual human approval. The approval at `7c522ca`
governs the earlier CWI plan, not this plan.

Owner: `@urruegg`. Existing #87, idea and SPRINT-014 are reused; no new issue or
label is invented. Live read-only #87 inspection confirms its existence and
owner; observed labels do not establish readiness for this new scope.
Raw private reports remain outside Git and are not read or copied.
This planning correction makes no commits. After actual final-plan approval,
execution may make bounded local conventional commits with normal hooks,
the real #87 reference and actual agent co-author attribution. Evidence stays
outside Git; no push, GitHub write or protected action is authorised.

## 1. Execution gate, evidence and ownership

Source baseline: `3754aede5c4a9a0a0339a9c07cb7fe296913f05f`; supplied clean
local head: `8f4031371b9b0b0023e2b84b030c0d2bebe10f03`, branch
`fix/87-cowork-1111`. The intervening three files are documents, not a different
production baseline. Supplied remote PR96 is `3754aede`; main is `5056f882`.
These identities/cleanliness are parent-supplied, not a git execution here.
The parent completed self-review of the preceding full draft; these same-task
corrections must be reviewed before final approval binding. No extra reviewer
agent is requested.

- [ ] **0.1 — Parent, before workers (2–5 minutes):** Obtain actual human
  approval of this completed local plan and readiness for its bounded scope.
  Recheck linked #87 decisions and A.13; record the exact approved plan
  fingerprint, scope, owner and source. Do not infer approval from execution
  method selection. Verify actual labels separately; never set them.
- [ ] **0.2 — Parent (2–5 minutes):** Verify current release/version metadata
  before any plugin edit. If 1.11.1 remains unpublished, retain 1.11.1. If
  published or a conflicting tag exists, stop for the person's next-version
  decision and a reviewed amendment; do not invent a bump or erase history.
  Parent handles online/publication metadata checks, not these workers.
- [ ] **0.3 — Parent (2–5 minutes):** Record current read-only routing/native
  protection evidence using effective state/tests. Human #8/#89 integration
  at `5056` was previously verified; stale generic legacy-routing prose is
  not evidence of a new blocker and does not warrant another settings request.
  Only an actually observed unresolved legacy route is a pending human #8
  action. No worker edits hooks, settings, agent definitions, permissions or
  models.
- [ ] **0.4 — Parent (2–5 minutes):** Establish local-only evidence storage
  outside Git. Raw classified reports are not inputs to tests and remain
  unread. Capture future stdout/stderr, exit codes, command/environment,
  timestamps, tested source/commit identity, artefact inventories and hashes
  using the execution harness's permitted capture facility. Preserve full RED,
  GREEN, failures, retries and final logs, never fabricated abbreviated
  receipts. Keep all raw logs outside this public repo. Capture permissions
  are those of the executing harness; this plan adds no separate prohibition
  or tool permission.

The parent loaded available SDK Superpowers `writing-plans`; the earlier
filesystem search did not establish skill unavailability. Available local
dev-loop/renderer-change skills and applicable documentation,
plugin, renderer and Python instructions were read. ADRs 0018/0019/0032 are
**Proposed**, not newly accepted. The current handbook/A.12 owner-dispatch
publication flow takes precedence over ADR-0019's historical tag-first text.

Fresh bounded workers, sequential implementation, no nesting or publication:

| Worker | Ownership | Prerequisite and handoff |
|---|---|---|
| B — `frontier-builder`, D1 backend | `plugin\skills\frontier-value-case\scripts\value_calc.py`, `apply_value.py`; append only a new `ValueAvailability` class to `tests\unit\test_finops_preview.py` | Task 0; B1/B2 and P.1 source-gap closure complete BEFORE B's SPEC then QUALITY reviews and handoff |
| R — `frontier-renderer`, D1 DOM | `src\renderer\template.js`; append tests to `tests\dom\identity-value.test.mjs` | B SPEC/QUALITY reviews complete; parent regenerates at R's checkpoint; R SPEC/QUALITY reviews complete before starting C |
| C — `frontier-builder`, D2/D4 | `plugin\skills\frontier-blueprint\scripts\build_with_identity.py`, `build_blueprint.py`, `seed_blueprint.py`; `plugin\skills\frontier-context-discovery\scripts\context_pack.py`; new `tests\unit\test_value_customer_privacy.py` | R reviewed; C1/C2, C2.8 and P.2 report closure complete BEFORE C's SPEC then QUALITY reviews; owns wrapper requested-value refusal too |
| D — `docs-agent`, prose | Exact prose paths in Task 7 | B/R/C specification and correctness reviews accepted by parent; no terminal/checker scope |
| Parent — integration | Generated outputs, gate execution, bounded dependent checker changes explicitly listed in Task 7 | All slices; no broad refactoring or blanket historical rewrite |

Run **B → R → C → D/parent**, with only one implementation worker active.
Disjoint ownership prevents conflicts; it is not permission to parallelise
implementers. P.1 belongs to B before its handoff; P.2 belongs to C before its
handoff, despite their detailed blocks being indexed in section 8.
For **each** slice the parent first checks spec coverage/non-goals, then checks
correctness/security/tests/API contracts. Return findings to that same bounded
worker and repeat both stages before integration. These are advisory reviews,
not human approval or formal GitHub reviews. Do not simulate approval.

After approval, each code slice may make a bounded local conventional commit
only after RED/GREEN and normal repository hooks; include `Refs #87` in the
body and a `Co-authored-by` trailer naming the actual agent identity available
to the parent, never an invented human reviewer. D has no terminal scope:
the parent validates and locally commits its prose/generated integration.
No hooks are bypassed; no push or public metadata change follows.

### Exact file map and exclusions

The ownership table and Task 7 are the complete editable-source map. Existing
tests are suitable for D1 and DOM. The one new Python test module separates
privacy/wrapper ownership; no guessed `test_value.py` or new shared helper.
No changes to FinOps scripts, rates, registration, identity kit templates,
infrastructure, release manifests, protected agents/hooks/workflows, original
`tests\fixtures\prd-design-identifiers.json`, published raster inputs/assets
or golden archives. Generated
`plugin\skills\frontier-blueprint\templates\frontier-blueprint-template.html`
and `plugin\install\plugin-install.json` are parent-only builder outputs.
Tracked documentation demo/images are regenerated, not hand edited.

Schema namespaces stay `frontier-value/1.0`, `frontier-blueprint/1.0`,
`frontier-context/1.0` and identity/palette 1.0. Additive output fields and
stricter privacy semantics do not introduce a new input schema. This is the
approved corrective patch, not a new ordinary cost format or FinOps restoration.

### Command environment (all commands below are future work)

Use PowerShell in the supplied worktree, existing packages only:

```powershell
Set-Location 'C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning-wt-87'
Remove-Item Env:PYTHONHOME -ErrorAction SilentlyContinue
$env:PATH = 'C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning\.venv\Scripts;' + $env:PATH
$env:PYTHONUTF8 = '1'
python --version
```

Expected Python 3.11.9. Do not install anything or persist environment changes.
Do not preseed `PYTHONDONTWRITEBYTECODE` for full L1; current `dev.py` owns
parent/child suppression. Focused unittest commands use `-B`. Check each command's
exit code; an expected RED is a relevant assertion failure, never import failure.
Steps are 2–5 minute edits/runs; full integration/browser checks take longer.

## 2. Task B1 — Explicit producer cost basis (VCP-01/02)

- [ ] **B1.1 RED:** Append the complete test class below to
  `tests\unit\test_finops_preview.py`. Its imported `script`, `VAL`, `read`,
  `write`, `mock`, `copy`, `contextlib`, `io`, `json` and `tempfile` already exist.
  Do not change the existing PreviewBoundaries fixtures or numbers.

```python
class ValueAvailability(unittest.TestCase):
    def setUp(self):
        self.vc = script(VAL, "value_calc")
        self.av = script(VAL, "apply_value")
        self.doc = {
            "schema": "frontier-value/1.0", "currency": "CHF",
            "horizon_years": 1, "discount_rate": 0.0,
            "assumptions": [{"id": "ASS-001", "statement": "Monthly benefit",
                             "low": 50, "base": 100, "high": 150,
                             "owner": "Caldova process owner", "question": "Confirm volume?",
                             "status": "open", "confidence": "low"}],
            "use_cases": [{"id": "UC-01", "name": "Caldova service",
                           "agents": ["A-01"], "vars": {"benefit": "ASS-001"},
                           "levers": [{"id": "L1", "formula": "benefit", "category": "cash"}]}],
        }

    def row(self, model):
        return self.vc.uc_eval(self.doc["use_cases"][0],
                               self.vc.register_of(self.doc), self.doc, model)

    def assert_unknown(self, row, status):
        self.assertEqual(row["cost_basis"]["status"], status)
        for key in ("build", "cost_month_full", "pv_cost", "npv",
                    "npv_budget", "roi", "payback_months"):
            self.assertIn(key, row)
            self.assertIsNone(row[key], key)
        self.assertIsNone(row["pv"]["cost"])
        self.assertTrue(all(y["cost"] is None for y in row["years"]))
        self.assertEqual(row["monthly_full"]["budget"], 100)
        self.assertEqual(row["pv"]["economic"], 1200)
        self.assertTrue(row["cost_basis"]["missing"])

    def test_missing_partial_and_empty_scope_never_mean_free(self):
        self.assert_unknown(self.row(None), "unavailable")
        for model in ({"agents": []},
                      {"agents": [{"id": "A-01", "fixed_month": 0, "build": 0}]},
                      {"agents": [{"id": "A-01", "fixed_month": None,
                                   "variable_month": 0, "build": 0}]}):
            with self.subTest(model=model):
                self.assert_unknown(self.row(model), "incomplete")
        self.doc["use_cases"][0]["agents"] = []
        self.assert_unknown(self.row(None), "unavailable")
        zero = self.row({"agents": []})
        self.assertEqual(zero["cost_basis"]["status"], "complete")
        self.assertEqual(zero["build"], 0)
        self.assertIsNone(zero["roi"])

    def test_complete_and_evidenced_zero_keep_arithmetic(self):
        complete = self.row({"agents": [{"id": "A-01", "fixed_month": 10,
                                         "variable_month": 5, "build": 20}]})
        self.assertEqual(complete["cost_basis"], {"status": "complete", "missing": []})
        for key, expected in {"build": 20, "cost_month_full": 15,
                              "pv_cost": 200, "npv": 1000,
                              "npv_budget": 1000, "roi": 5}.items():
            self.assertAlmostEqual(complete[key], expected, delta=1e-8)
        self.assertAlmostEqual(complete["payback_months"], 20 / 85, delta=1e-8)
        zero = self.row({"agents": [{"id": "A-01", "fixed_month": 0,
                                     "variable_month": 0, "build": 0}]})
        self.assertEqual(zero["npv"], 1200)
        self.assertEqual(zero["pv_cost"], 0)
        self.assertIsNone(zero["roi"])

    def test_malformed_cost_numbers_fail_not_incomplete_success(self):
        for bad in (True, "0", [], float("nan"), float("inf"), -1):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.row({"agents": [{"id": "A-01", "fixed_month": bad,
                                       "variable_month": 0, "build": 0}]})

    def test_all_consumers_keep_nulls_and_benefit_sensitivity(self):
        res = self.vc.run(copy.deepcopy(self.doc), None)
        self.assert_unknown(res["use_cases"][0], "unavailable")
        self.assertIsNone(res["npv_base"])
        self.assertEqual(res["sensitivity_metric"], "pv_benefits")
        for scope in [res["totals"], *res["scenarios"].values()]:
            self.assertEqual(scope["cost_basis"]["status"], "unavailable")
            for key in ("build", "cost_year", "pv_cost", "npv", "npv_budget", "roi"):
                self.assertIsNone(scope[key], key)
        self.assertEqual(res["totals"]["pv_benefits"], 1200)
        self.assertEqual(res["use_cases"][0]["range_year"]["low"], 600)
        self.assertEqual(res["use_cases"][0]["range_year"]["high"], 1800)
        self.assertEqual([res["scenarios"][k]["pv_benefits"]
                          for k in ("weak", "base", "strong")], [600, 1200, 1800])
        s = res["sensitivity"][0]
        self.assertEqual((s["metric"], s["low"], s["high"], s["swing"]),
                         ("pv_benefits", 600, 1800, 1200))
        self.assertIsNone(s["npv_low"])
        self.assertIsNone(s["npv_high"])
        self.assertEqual(res["questions"][0]["owner"], "Caldova process owner")
        self.assertIsNone(res["use_cases"][0]["break_even"])
        bp = {"schema": "frontier-blueprint/1.0",
              "domains": [{"id": "D1", "use_cases": [{"id": "UC-01"}]}]}
        self.av.apply(bp, dict(self.doc, results=res))
        value = bp["domains"][0]["use_cases"][0]["business_value"]
        for key in ("build", "cost_year", "npv", "npv_budget", "roi",
                    "payback_months", "break_even"):
            self.assertIn(key, value)
            self.assertIsNone(value[key], key)
        self.assertEqual(value["cost_basis"]["status"], "unavailable")
        self.assertEqual(bp["value_case"]["sensitivity_metric"], "pv_benefits")
        self.assertIsNone(bp["value_case"]["assumptions"][0]["swing_npv"])
        self.assertEqual(bp["value_case"]["assumptions"][0]["swing_pv_benefits"], 1200)
        self.assertNotIn("note", value["levers"][0], "unrelated optional omission remains")
        json.dumps(bp, allow_nan=False)

    def test_portfolio_missing_row_or_cost_blocks_full_financial_total(self):
        complete = self.row({"agents": [{"id": "A-01", "fixed_month": 10,
                                         "variable_month": 0, "build": 0}]})
        incomplete = dict(self.row(None), id="UC-02")
        for rows in ([complete, incomplete], [complete]):
            with self.subTest(rows=len(rows)):
                t = self.vc.totals_of(rows, expected_ids={"UC-01", "UC-02"})
                self.assertEqual(t["cost_basis"]["status"], "incomplete")
                for key in ("cost_year", "build", "pv_cost", "npv", "npv_budget", "roi"):
                    self.assertIsNone(t[key], key)
        self.assertEqual(self.vc.totals_of([])["cost_basis"]["status"], "unavailable")

    def test_cli_json_summary_and_output_keep_null_and_invalid_preserves_old(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, target = write(root / "value.json", self.doc), root / "out.json"
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = self.vc.main(["--value", str(source), "--out", str(target)])
            self.assertEqual(code, 0, err.getvalue())
            summary = json.loads(out.getvalue())
            self.assertIsNone(summary["npv"])
            self.assertIsNone(summary["roi"])
            self.assertEqual(summary["cost_basis"]["status"], "unavailable")
            self.assertEqual(summary["pv_benefits"], 1200)
            before = target.read_bytes()
            write(source, dict(self.doc, horizon_years="invalid"))
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                code = self.vc.main(["--value", str(source), "--out", str(target)])
            self.assertEqual(code, 2)
            self.assertEqual(target.read_bytes(), before)
```

```powershell
python -B -m unittest tests.unit.test_finops_preview.ValueAvailability.test_missing_partial_and_empty_scope_never_mean_free tests.unit.test_finops_preview.ValueAvailability.test_complete_and_evidenced_zero_keep_arithmetic tests.unit.test_finops_preview.ValueAvailability.test_malformed_cost_numbers_fail_not_incomplete_success -v
```

Expected RED: absent `cost_basis` and invalid cost numbers accepted/arithmetic
type errors rather than ValueError. Record actual failures before editing.

- [ ] **B1.2 GREEN:** In `value_calc.py` add `import math`. Replace `uc_costs`
  completely; its tuple API gains the fifth availability element. This is
  output assessment of the existing result components, not a new input format.

```python
def uc_costs(uc: dict, fin_results: dict | None):
    ids = uc.get("agents", [])
    if not isinstance(ids, list) or any(not isinstance(i, str) or not i for i in ids):
        raise ValueError("use case agents must be a list of nonempty ids")
    ids = list(dict.fromkeys(ids))
    components = ("fixed_month", "variable_month", "build")
    if fin_results is None:
        return None, None, None, [], {
            "status": "unavailable", "missing": [{"reason": "cost_model_unavailable"}]}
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
            elif (isinstance(value, bool) or not isinstance(value, (int, float))
                  or not math.isfinite(value) or value < 0):
                raise ValueError("cost components must be finite nonnegative numbers")
            else:
                sums[index] += value
        if absent:
            missing.append({"agent": aid, "reason": "cost_components_unresolved",
                            "components": absent})
        else:
            modelled.append(aid)
    basis = {"status": "incomplete" if missing else "complete", "missing": missing}
    return (*([None, None, None] if missing else sums), modelled, basis)
```

- [ ] **B1.3 GREEN:** In `uc_eval` use these exact replacements. Leave lever,
  range, adoption and benefit arithmetic intact.

Replace its assignment and simulation initialisation:

```python
    fixed, var, build, modelled, basis = uc_costs(uc, fin_results)
    complete = basis["status"] == "complete"
    years = [{"budget": 0.0, "economic": 0.0, "risk": 0.0,
              "cost": 0.0 if complete else None} for _ in range(horizon)]
    cum, payback = -build if complete else None, None
```

Replace `cost = fixed + var * f` with:

```python
        cost = fixed + var * f if complete else None
```

Replace the block from `y["cost"] += cost` through `cum += net`:

```python
        if complete:
            y["cost"] += cost
            net = cash + cap - cost
            if payback is None and net > 0 and cum + net >= 0:
                payback = (m - 1) + (-cum / net if cum < 0 else 0.0)
            cum += net
```

Replace the PV assignment and `pv_cost` assignment:

```python
    pv = {k: sum(years[i][k] * disc[i] for i in range(horizon))
          for k in ("budget", "economic", "risk")}
    pv["cost"] = sum(years[i]["cost"] * disc[i] for i in range(horizon)) if complete else None
    pv_cost = build + pv["cost"] if complete else None
```

Replace the entire return:

```python
    return {"id": uc.get("id"), "levers": levers, "years": years, "pv": pv,
            "pv_benefits": pv["economic"], "pv_budget_benefits": pv["budget"],
            "pv_cost": pv_cost, "build": build, "cost_basis": basis,
            "npv": pv["economic"] - pv_cost if complete else None,
            "npv_budget": pv["budget"] - pv_cost if complete else None,
            "roi": (pv["economic"] - pv_cost) / pv_cost if complete and pv_cost != 0 else None,
            "payback_months": payback, "monthly_full": full,
            "cost_month_full": fixed + var if complete else None,
            "agents_costed": modelled,
            "agents_missing_cost": [i for i in uc.get("agents", []) if i not in modelled]}
```

Rerun B1.1: expected GREEN, three tests pass. Also run the existing complete
example/provenance regression:

```powershell
python -B -m unittest tests.unit.test_finops_preview.PreviewBoundaries.test_explicit_run_preserves_all_worked_example_numbers tests.unit.test_finops_preview.PreviewBoundaries.test_pure_arithmetic_helpers_need_no_acknowledgement -v
```

Expected unchanged NPV 540413 ±1 CHF, ROI 5.20 ±0.005, payback 1.3 ±0.05
months and break-even 0.031 ±0.0005. Completeness does not clear Preview.

## 3. Task B2 — Aggregation, sensitivity, CLI and application (VCP-01–03)

- [ ] **B2.1 RED:**

```powershell
python -B -m unittest tests.unit.test_finops_preview.ValueAvailability.test_all_consumers_keep_nulls_and_benefit_sensitivity tests.unit.test_finops_preview.ValueAvailability.test_portfolio_missing_row_or_cost_blocks_full_financial_total tests.unit.test_finops_preview.ValueAvailability.test_cli_json_summary_and_output_keep_null_and_invalid_preserves_old -v
```

Expected RED after B1: summing null NPV, missing totals signature and null
CLI rounding. Confirm relevant causes, not import errors.

- [ ] **B2.2 GREEN:** Add this early guard to `break_even`, before reading `aid`:

```python
    if uc_costs(uc, fin_results)[4]["status"] != "complete":
        return None
```

Replace `totals_of` completely:

```python
def totals_of(rows, *, expected_ids=None):
    expected = set(expected_ids) if expected_ids is not None else {r["id"] for r in rows}
    omitted = sorted(expected - {r["id"] for r in rows})
    bases = [r["cost_basis"] for r in rows]
    complete = bool(rows) and not omitted and all(b["status"] == "complete" for b in bases)
    unavailable = not omitted and (not rows or all(b["status"] == "unavailable" for b in bases))
    missing = [{"use_case": r["id"], **gap} for r in rows
               for gap in r["cost_basis"]["missing"]]
    missing += [{"use_case": uid, "reason": "use_case_inputs_unresolved"} for uid in omitted]
    if not rows and not missing:
        missing = [{"reason": "cost_model_unavailable"}]
    t = {"cost_basis": {"status": "complete" if complete else
                       ("unavailable" if unavailable else "incomplete"), "missing": missing},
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
```

- [ ] **B2.3 GREEN:** In `run`, replace `base_npv = sum(...)` with:

```python
    expected_ids = {u.get("id") for u in doc.get("use_cases", [])}
    base_totals = totals_of(base_rows, expected_ids=expected_ids)
    base_npv = base_totals["npv"]
    metric = "npv" if base_totals["cost_basis"]["status"] == "complete" else "pv_benefits"
```

Replace the `nl, nh` assignment and `sens.append`:

```python
        low_totals = totals_of(lo_rows, expected_ids=expected_ids)
        high_totals = totals_of(hi_rows, expected_ids=expected_ids)
        nl, nh = low_totals[metric], high_totals[metric]
        if nl is None or nh is None:
            continue
        sens.append({"id": aid, "metric": metric, "low": nl, "high": nh,
                     "npv_low": nl if metric == "npv" else None,
                     "npv_high": nh if metric == "npv" else None,
                     "swing": abs(nh - nl)})
```

Replace weak/strong/scenario construction:

```python
    weak = {s["id"]: register[s["id"]]["low" if s["low"] <= s["high"] else "high"] for s in sens}
    strong = {s["id"]: register[s["id"]]["high" if s["low"] <= s["high"] else "low"] for s in sens}
    scen = {"weak": totals_of(portfolio(doc, register, fin_results, overrides=weak)[0],
                             expected_ids=expected_ids),
            "base": base_totals,
            "strong": totals_of(portfolio(doc, register, fin_results, overrides=strong)[0],
                               expected_ids=expected_ids)}
```

Replace the `result = {...}` assignment (leave subsequent Preview binding intact):

```python
    result = {"use_cases": ucs, "totals": base_totals, "inputs_needed": missing,
              "cost_basis": base_totals["cost_basis"], "sensitivity_metric": metric,
              "sensitivity": sens, "questions": questions, "scenarios": scen,
              "npv_base": base_npv}
```

In `main`'s summary dictionary, replace the `"npv": round(...)` line, keeping
the following benefit/owner/output fields:

```python
                      "cost_basis": t["cost_basis"],
                      "sensitivity_metric": res["sensitivity_metric"],
                      "pv_benefits": round(t["pv_benefits"], 2),
                      "npv": round(t["npv"], 2) if t["npv"] is not None else None,
                      "roi": round(t["roi"], 4) if t["roi"] is not None else None,
```

Use `allow_nan=False` in the result file's `json.dumps` and serialize it
**inside** the existing try before writing; keep the current default `--out`
behaviour. Add `OverflowError` to the existing explicit CLI exception tuple.
The exact write preparation is:

```python
        doc["results"] = res
        if "finops_preview" in res:
            doc["finops_preview"] = res["finops_preview"]
        encoded = json.dumps(doc, indent=1, ensure_ascii=False, allow_nan=False) + "\n"
```

Replace the old post-try mutation/serialization with:

```python
    Path(a.out or a.value).write_text(encoded, encoding="utf-8", newline="\n")
```

- [ ] **B2.4 GREEN:** In `apply_value.py` replace `clean` with the finite
  financial-null preservation contract below. Optional notes still omit null.

```python
NULL_FIELDS = frozenset({
    "build", "cost_year", "cost_month_full", "pv_cost", "npv", "npv_budget",
    "roi", "payback_months", "break_even", "npv_low", "npv_high", "swing_npv",
    "swing_pv_benefits",
})


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items() if v is not None or k in NULL_FIELDS}
    if isinstance(o, list):
        return [clean(v) for v in o]
    return r2(o)
```

Replace the `capacity_year`/`risk_year`/`cost_year`/`build` dictionary line:

```python
            "capacity_year": mf["capacity"] * 12, "risk_year": mf["risk"] * 12,
            "cost_year": r["cost_month_full"] * 12 if r["cost_month_full"] is not None else None,
            "build": r["build"], "pv_cost": r["pv_cost"], "cost_basis": r["cost_basis"],
            "pv_benefits": r["pv_benefits"], "pv_budget_benefits": r["pv_budget_benefits"],
```

Replace assumption `row.update`:

```python
        effect = sens.get(aid, {})
        metric = res.get("sensitivity_metric", "npv")
        row.update({"use_cases": where[aid], "rank": effect.get("rank"),
                    "sensitivity_metric": metric,
                    "swing_npv": effect.get("swing") if metric == "npv" else None,
                    "swing_pv_benefits": effect.get("swing") if metric == "pv_benefits" else None})
```

Add these two fields to the `bp["value_case"]` dictionary:

```python
                              "cost_basis": res["cost_basis"],
                              "sensitivity_metric": res["sensitivity_metric"],
```

Rerun B2.1, expected three passes, then:

```powershell
python -B -m unittest tests.unit.test_finops_preview -v
```

All existing acknowledgement, forged-GA, imported/legacy, source-binding,
privacy-component and optional-skill absence tests must remain passing.
Do not patch a refusal away or remove any provenance marker. B must complete
P.1's numeric-zero plus source-gap regression and correction before either
review. Parent then runs SPEC review, followed by QUALITY review, before B's
local-commit/handoff checkpoint and starting R.

## 4. Task R — Renderer contract and DOM proof (VCP-02/03)

- [ ] **R.1 RED:** Append this complete test to
  `tests\dom\identity-value.test.mjs`; use its existing imports/helpers.
  No new DOM file is needed.

```javascript
it("VCP benefit-only and nested results never recover cached cost claims", async () => {
  const bp = await openBlueprint(undefined, { change(data) {
    const u = data.domains.flatMap(d => d.use_cases || []).find(x => x.business_value);
    assert.ok(u, "existing demo has an applied value case");
    const base = { ...u.business_value,
      cost_basis: { status: "unavailable", missing: [{ reason: "cost_model_unavailable" }] },
      pv_benefits: 1200, npv: null, npv_budget: null, roi: null,
      build: null, cost_year: null, pv_cost: null, payback_months: null, break_even: null };
    u.business_value = { ...base, npv: 987654321, cost_year: 987654321, results: base };
    data.value_case.totals = { ...data.value_case.totals, ...base };
    data.value_case.cost_basis = base.cost_basis;
    data.value_case.sensitivity_metric = "pv_benefits";
    for (const a of data.value_case.assumptions) {
      a.swing_npv = null; a.swing_pv_benefits = 1200;
      a.sensitivity_metric = "pv_benefits";
    }
  }});
  try {
    await bp.go("#/usecases");
    const text = txt(bp.view());
    assert.match(text, /before build and run costs/i);
    assert.match(text, /Present value of benefits/);
    assert.match(text, /Effect on present value of benefits/);
    assert.match(text, /cost_model_unavailable/);
    assert.doesNotMatch(text, /987654321|988M|Ranked by their effect on the NPV/);
    const button = [...bp.view().querySelectorAll("button.agentlink")]
      .find(x => x.textContent.includes("UC"));
    assert.ok(button);
    await bp.click(button);
    assert.match(txt(bp.doc.querySelector(".ucval")), /Cost basis unavailable/i);
    assert.doesNotMatch(txt(bp.doc), /987654321|988M/);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("VCP evidenced zero costs render zero and undefined ROI without null coercion", async () => {
  const bp = await openBlueprint(undefined, { change(data) {
    for (const u of data.domains.flatMap(d => d.use_cases || []).filter(x => x.business_value)) {
      u.business_value = { ...u.business_value,
        cost_basis: { status: "complete", missing: [] },
        agents_missing_cost: [], missing: [], inputs_needed: [],
        cost_year: 0, build: 0, pv_cost: 0, npv: 1200, npv_budget: 1200,
        roi: null, payback_months: 0 };
    }
    data.value_case.totals = { ...data.value_case.totals,
      cost_basis: { status: "complete", missing: [] },
      agents_missing_cost: [], missing: [], inputs_needed: [],
      cost_year: 0, build: 0, pv_cost: 0, npv: 1200, npv_budget: 1200, roi: null };
    data.value_case.cost_basis = { status: "complete", missing: [] };
    data.value_case.inputs_needed = [];
    data.value_case.sensitivity_metric = "npv";
  }});
  try {
    await bp.go("#/usecases");
    const cells = [...bp.view().querySelectorAll(".vkpi")];
    const cost = cells.find(x => txt(x.querySelector(".kl")) === "Cost per year");
    assert.equal(txt(cost.querySelector("b")), "CHF 0");
    assert.match(txt(bp.view()), /NPV/);
    assert.doesNotMatch(txt(bp.view()), /Infinity|NaN|ROI 0%/);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("VCP legacy or explicit complete labels cannot override missing costs or null components", async () => {
  for (const mode of ["legacy-gap", "legacy-source-gap", "explicit-gap", "explicit-basis-gap",
                      "explicit-null-build", "explicit-null-run", "explicit-null-pv", "legacy-unproven"]) {
    const bp = await openBlueprint(PREVIEW_HTML, { change(data) {
      for (const u of data.domains.flatMap(d => d.use_cases || []).filter(x => x.business_value)) {
        const v = { ...u.business_value, cost_year: 0, build: 0, pv_cost: 0,
          npv: 123456789, npv_budget: 123456789, roi: 9, payback_months: 88.8,
          agents_missing_cost: [], missing: [], inputs_needed: [] };
        delete v.results;
        delete v.cost_basis;
        delete v.pv_benefits; // Old NPV is not a source of PV benefits.
        if (mode !== "legacy-unproven") v.agents_missing_cost = ["A-COST-UNRESOLVED"];
        if (mode === "legacy-source-gap") {
          v.agents_missing_cost = [];
          v.missing = [{reason:"source_cost_inputs_unresolved"}];
        }
        if (mode.startsWith("explicit")) v.cost_basis = { status: "complete", missing: [] };
        if (mode === "explicit-basis-gap") {
          v.agents_missing_cost = [];
          v.cost_basis.missing = [{reason:"source_cost_inputs_unresolved"}];
        }
        const absent = { "explicit-null-build":"build", "explicit-null-run":"cost_year",
                         "explicit-null-pv":"pv_cost" }[mode];
        if (absent) {
          v.agents_missing_cost = [];
          v[absent] = null;
        }
        if (mode === "legacy-unproven") delete v.finops_preview;
        u.business_value = v;
      }
      data.value_case.totals = { ...data.value_case.totals,
        cost_year: 0, build: 0, pv_cost: 0, npv: 123456789,
        npv_budget: 123456789, roi: 9, agents_missing_cost: [], missing: [], inputs_needed: [] };
      delete data.value_case.totals.cost_basis;
      delete data.value_case.totals.pv_benefits;
      delete data.value_case.cost_basis;
      data.value_case.inputs_needed = [];
      delete data.value_case.sensitivity_metric;
      if (mode === "legacy-unproven") {
        delete data.value_case.finops_preview;
        delete data.value_case.totals.finops_preview;
      }
    }});
    try {
      await bp.go("#/usecases");
      await acknowledgePreview(bp);
      assert.doesNotMatch(txt(bp.view()), /123456789|123M|88\.8 months/);
      assert.doesNotMatch(txt(bp.view()), /Ranked by their effect on the NPV/);
      const button = [...bp.view().querySelectorAll("button.agentlink")]
        .find(x => x.textContent.includes("UC"));
      assert.ok(button);
      await bp.click(button);
      const detail = bp.doc.querySelector(".ucval");
      assert.ok(detail);
      assert.doesNotMatch(txt(detail), /123456789|123M|88\.8 months/);
      assert.match(txt(detail), /Cost basis (unavailable|incomplete)/i);
      const pv = [...detail.querySelectorAll(".vkpi")]
        .find(x => txt(x.querySelector(".kl")) === "Present value of benefits");
      assert.ok(pv);
      assert.doesNotMatch(txt(pv.querySelector("b")), /CHF/);
      assert.deepEqual(bp.errors, []);
    } finally { await bp.close(); }
  }
});

it("VCP supported legacy Preview costs retain their source-bound figures after acknowledgement", async () => {
  let selected;
  const bp = await openBlueprint(PREVIEW_HTML, { change(data) {
    const u = data.domains.flatMap(d => d.use_cases || []).find(x =>
      x.business_value && x.business_value.cost_year > 0 &&
      x.business_value.finops_preview && !(x.business_value.agents_missing_cost || []).length);
    assert.ok(u, "actual Preview fixture contains a supported costed case");
    selected = u.id;
    delete u.business_value.cost_basis;
    delete u.business_value.pv_cost; // Not emitted by the older apply_value contract.
  }});
  try {
    await bp.go("#/usecases");
    await acknowledgePreview(bp);
    const button = [...bp.view().querySelectorAll("button.agentlink")]
      .find(x => x.textContent.startsWith(selected + " "));
    assert.ok(button);
    await bp.click(button);
    const detail = bp.doc.querySelector(".ucval");
    for (const label of ["Cost per year", "NPV"]) {
      const cell = [...detail.querySelectorAll(".vkpi")]
        .find(x => txt(x.querySelector(".kl")) === label);
      assert.ok(cell);
      assert.match(txt(cell.querySelector("b")), /CHF/);
    }
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});
```

Parent prepares existing baseline demo once with sanctioned tools. With the
unchanged renderer still assembled:

```powershell
python tools\dev.py demo
node --test --test-name-pattern="VCP" tests\dom\identity-value.test.mjs
```

Expected RED: missing benefit-only labels/gap and nested contract display.
The new legacy-gap/explicit-null test must additionally fail because finite
cached values and a complete label currently recover unsupported figures.
The zero and supported-legacy tests may already pass; retain them as
non-regressions, not invented RED.

- [ ] **R.2 GREEN:** In `template.js`, extend the existing
  `VALUE_FINANCIAL_FIELDS` literal to include `"cost_basis"`,
  `"pv_benefits"`, `"pv_budget_benefits"`, `"sensitivity_metric"` and
  `"swing_pv_benefits"`, plus `"agents_missing_cost"`, `"missing"` and
  `"inputs_needed"`. Thus selected nested financial amounts remain authoritative,
  but known gaps cannot be erased by a label or stale alternate layer.
  Add this complete scoped gap-merging helper before `caseValueSource`:

```javascript
function mergeValueCostGaps(value, layers){
  ["agents_missing_cost","missing","inputs_needed"].forEach(function(key){
    var combined = [], seen = false;
    layers.forEach(function(layer){
      if (!layer || !Object.prototype.hasOwnProperty.call(layer,key)) return;
      seen = true;
      var gaps = layer[key];
      if (Array.isArray(gaps)) combined = combined.concat(gaps);
      else if (gaps !== null && gaps !== undefined && gaps !== "")
        combined.push({reason:"malformed_cost_gap"});
    });
    if (seen) value[key] = combined;
  });
  layers.forEach(function(layer){
    var basis = layer && layer.cost_basis;
    if (basis && (basis.status !== "complete" || !Array.isArray(basis.missing) || basis.missing.length)) {
      value.missing = arr(value.missing).concat(
        Array.isArray(basis.missing) && basis.missing.length
          ? basis.missing : [{reason:"cost_basis_unresolved"}]);
    }
  });
  return value;
}
```

Replace `caseValueSource` completely (existing flat/results API, no recursive
financial discovery or alternative-amount fallback):

```javascript
function caseValueSource(u){
  var outer = u && u.business_value;
  if (!outer || typeof outer !== "object" || Array.isArray(outer)) return null;
  var nested = outer.results && typeof outer.results === "object" && !Array.isArray(outer.results)
    ? outer.results : null;
  var result = nested || outer, value = Object.create(null);
  Object.keys(outer).forEach(function(k){
    if (k !== "results" && k !== "internal_notes" &&
        (!nested || VALUE_FINANCIAL_FIELDS.indexOf(k) < 0)) value[k] = outer[k];
  });
  if (nested) Object.keys(result).forEach(function(k){
    if (k !== "results" && k !== "internal_notes") value[k] = result[k];
  });
  var ancestry = nested ? [outer,result] : [outer];
  mergeValueCostGaps(value,ancestry);
  return {value:value,ancestry:ancestry,
    assumptions:arr(outer.assumptions).concat(nested ? arr(result.assumptions) : [])};
}
```

Replace `presentedValue` completely:

```javascript
function presentedValue(value, inheritedPreview, legacyPreview){
  if (!value) return value;
  var withheld = !previewAcknowledged && (inheritedPreview || previewDerived(value));
  var out = Object.create(null);
  Object.keys(value).forEach(function(k){
    if (k !== "results" && k !== "internal_notes" &&
        (!withheld || VALUE_FINANCIAL_FIELDS.indexOf(k) < 0)) out[k] = value[k];
  });
  if (!withheld && !out.finops_preview && legacyPreview) out.finops_preview = legacyPreview;
  if (!completeValueCosts(out)) {
    ["npv","npv_budget","roi","payback_months","cost_year","build","pv_cost","break_even"]
      .forEach(function(k){ out[k] = null; });
  }
  return out;
}
```

Add these complete helpers beside `vk`. Mere finite old amounts do not prove
cost coverage. Legacy results are retained only with the existing owned
FinOps Preview source binding, usable cost fields and no known gap. This
recognises the existing provenance shape; it does not create a new cost-input
format, authenticate approval or bypass viewer acknowledgement. Required new
cost components cannot be null even if the status says complete. Existing
`num`, `chf`, `h`, `TBC`, `UCS`, `VC` and Preview gates are reused.

```javascript
function valueHasCostGaps(v){
  if (!v) return true;
  if (["agents_missing_cost","missing","inputs_needed"].some(function(k){
    var gaps = v[k];
    return Array.isArray(gaps) ? gaps.length > 0 : gaps !== undefined && gaps !== null && gaps !== "";
  })) return true;
  return !!v.cost_basis && (v.cost_basis.status !== "complete" ||
    !Array.isArray(v.cost_basis.missing) || v.cost_basis.missing.length > 0);
}
function legacyValueCostEvidence(v){
  var marker = v && v.finops_preview, p = marker && marker.provenance;
  var inputs = p && p.inputs, fin = inputs && inputs.finops, rates = inputs && inputs.rates;
  return !!(marker && marker.maturity === "preview" && fin && rates &&
    fin.schema === "frontier-finops/1.0" &&
    typeof fin.fingerprint === "string" && /^[0-9a-f]{64}$/.test(fin.fingerprint) &&
    typeof rates.fingerprint === "string" && /^[0-9a-f]{64}$/.test(rates.fingerprint) &&
    Array.isArray(p.sources) && p.sources.length);
}
function completeValueCosts(v){
  if (!v || valueHasCostGaps(v) || !num(v.cost_year) || v.cost_year < 0 ||
      !num(v.build) || v.build < 0) return false;
  if (v.cost_basis) return num(v.pv_cost) && v.pv_cost >= 0;
  if (Object.prototype.hasOwnProperty.call(v,"pv_cost") &&
      (!num(v.pv_cost) || v.pv_cost < 0)) return false;
  return legacyValueCostEvidence(v);
}
function portfolioValue(){
  if (!VC || !VC.totals) return null;
  var source = Object.assign(Object.create(null), VC.totals);
  mergeValueCostGaps(source,[VC.totals,VC]);
  UCS.forEach(function(u){
    var row = caseValueSource(u);
    if (row && !completeValueCosts(row.value))
      source.missing = arr(source.missing).concat([{use_case:u.id,reason:"use_case_cost_unresolved"}]);
  });
  return presentedValue(source,portfolioPreview(),VC.finops_preview);
}
function costNotice(v){
  if (!v || completeValueCosts(v)) return null;
  var basis = v.cost_basis || {status:"unavailable",missing:[]};
  var status = basis.status === "incomplete" || basis.status === "complete"
    ? "incomplete" : "unavailable";
  var gaps = arr(basis.missing).concat(arr(v.missing),arr(v.inputs_needed));
  return h("p",{class:"note value-cost-gap"},
    "Cost basis " + status + ". Benefits are before build and run costs. " +
    "NPV, ROI, payback and break-even are unavailable. " +
    gaps.map(function(g){
      if (!g || typeof g !== "object") return "malformed_cost_gap";
      return [g.use_case,g.agent,g.reason,arr(g.components).join(", ")].filter(Boolean).join(" · ");
    }).join("; ") +
    (arr(v.agents_missing_cost).length ? " Missing agent costs: " + arr(v.agents_missing_cost).join(", ") + "." : "") +
    (!gaps.length && !arr(v.agents_missing_cost).length
      ? " " + (basis.status === "complete" ? "cost_components_unresolved" : "supported_cost_evidence_unavailable") : ""));
}
function valueFinancialKpis(v, detail){
  if (!completeValueCosts(v)) return [
    vk("Cost per year", TBC, "cost basis unavailable"),
    vk("Present value of benefits", chf(v.pv_benefits,true), "before build and run costs"),
    vk("NPV", TBC, "cost basis unavailable"),
    vk("ROI", TBC, "cost basis unavailable"),
    vk("Payback", TBC, "cost basis unavailable")
  ];
  return [
    vk("Cost per year", chf(v.cost_year,true), "run cost + " + chf(v.build,true) + " build"),
    vk("NPV", chf(v.npv,true), detail ? "ROI " + (num(v.roi) ? pct(v.roi) : TBC) : "economic view"),
    detail ? vk("Payback", num(v.payback_months) ? v.payback_months.toFixed(1) + " months" : TBC,
      "undiscounted") : vk("NPV, cash only", chf(v.npv_budget,true), "budget view")
  ];
}
function valueEffectMetric(){
  if (!previewAcknowledged && portfolioPreview()) return "unavailable";
  if (VC && VC.sensitivity_metric === "pv_benefits") return "pv_benefits";
  return completeValueCosts(portfolioValue()) ? "npv" : "unavailable";
}
function valueRankingText(){
  var metric = valueEffectMetric();
  if (!previewAcknowledged && portfolioPreview())
    return "Portfolio financial totals and ranking include Preview-derived cases and are withheld until acknowledgement; public case values are not a substitute portfolio total. ";
  var text = metric === "pv_benefits"
    ? "Ranked by their effect on present value of benefits, before build and run costs. "
    : metric === "npv" ? "Ranked by their effect on the NPV. "
      : "Financial ranking is unavailable until supported cost inputs are resolved. ";
  return (portfolioPreview() ? "Provisional Preview-derived results, not recommendations. " : "") + text;
}
```

- [ ] **R.3 GREEN:** In `ucValue`, replace its three financial `vk(...)`
  expressions (Cost/NPV/Payback) with `valueFinancialKpis(v, true)`, keep the
  existing risk KPI. Insert `costNotice(v)` immediately after the KPI container.
  Replace the break-even paragraph with this exact expression:

```javascript
    completeValueCosts(v) && beText(v.break_even) ? h("p",{class:"note"}, beText(v.break_even)) : null,
```

In `valueSection`, replace the introductory paragraph completely:

First replace its initial `T`/withheld/top/rest declarations with the complete
prefix below so aggregate gaps and supported root provenance participate in
the same gate. An old unsupported top-question subset is itself a ranking
signal; show inputs in ID order instead, just as the existing viewer-withheld
path does:

```javascript
  var T = portfolioValue() || {}, q = arr(VC.questions);
  var withheld = !previewAcknowledged && portfolioPreview();
  var unranked = withheld || valueEffectMetric() === "unavailable";
  var rows = UCS.filter(function(u){ return valueOf(u); });
  var top = unranked
    ? arr(VC.assumptions).slice().sort(function(a,b){ return String(a.id).localeCompare(String(b.id)); })
    : q.map(function(id){ return ASSM[id]; }).filter(Boolean);
  var rest = unranked ? [] : arr(VC.assumptions).filter(function(a){ return q.indexOf(a.id) < 0; });
```

Keep the existing `function valueSection(){` and `return [` surrounding those
declarations, and the rest of the function's array/closing syntax unchanged.

```javascript
    h("p",{class:"note"}, "Per year at full adoption, in " + curr() +
      ". Economic view = cash + realised capacity; the budget view counts cash only; risk reduction is shown separately. " +
      (completeValueCosts(T) ? "NPV over " + (VC.horizon_years || 3) + " years at " + pct(VC.discount_rate,1) + ". "
        : "Benefits are before build and run costs. ") +
      "Ranges combine the effects of the individual assumptions."),
```

Replace its Cost/NPV/NPV-cash KPI expressions with
`valueFinancialKpis(T, false)`, retaining benefit/risk KPIs; insert
`costNotice(T)` after the container. These calls pass arrays to the existing
`h` helper, which already flattens array children.
Replace the entire ranking-note paragraph in `valueSection`, including the
Preview branch, with this exact consumer expression:

```javascript
    h("p",{class:"note"}, valueRankingText() +
      "Confirm, adjust (enter the agreed value) or reject each one with its owner. Verdicts are saved in this browser and exported from Discovery."),
```

In `assTable`, replace `["Effect on NPV"]` with:

```javascript
[valueEffectMetric() === "pv_benefits" ? "Effect on present value of benefits"
  : valueEffectMetric() === "npv" ? "Effect on NPV" : "Effect unavailable (cost basis)"]
```

Replace the rank-bearing `h("b",...)` expression in its assumption cell with:

```javascript
h("b",null, a.id + (shown.rank && (!effect || valueEffectMetric() !== "unavailable") &&
  (previewAcknowledged || !portfolioPreview()) ? " \u00b7 #" + shown.rank : ""))
```

Replace its effect cell expression with:

```javascript
        effect ? h("td",{class:"nowrap"},
          (previewAcknowledged || !portfolioPreview()) && valueEffectMetric() !== "unavailable"
            ? chf(valueEffectMetric() === "pv_benefits" ? shown.swing_pv_benefits : shown.swing_npv,true)
            : TBC) : null,
```

`mvpValue`, portfolio rows and `caseExport` use `valueOf`/`presentedValue`;
nulls now reach existing finite-number formatters, not a field fallback.
Never derive `pv_benefits` or benefit sensitivity from an old NPV; without
those producer fields, their display remains unavailable. Positive legacy
cost proof remains separate from financial permission and transient viewer
acknowledgement.
`matrixLegend` still sizes by annual benefits, not NPV. No HTML/template hand edit.

- [ ] **R.4 GREEN:** Parent assembles and verifies:

```powershell
python tools\dev.py template demo dom
node --test --test-name-pattern="VCP" tests\dom\identity-value.test.mjs
```

Expected VCP tests pass, zero window/console errors, existing
`blueprint.test.mjs`, `finops-baseline.test.mjs`, Preview acknowledgement,
identity 33-agent counts, bubble/assumption controls and export tests unchanged.
Parent performs ordered spec then correctness review. Full L2 is Task 8, not
waived by DOM results.

## 5. Task C1 — Question visibility through context and seed (VCP-05/06)

- [ ] **C1.1 RED:** Create `tests\unit\test_value_customer_privacy.py` with
  the complete imports/helpers/class below. This module is worker C's only
  new test file; subsequent C2 tests append to it.

```python
"""Caldova-only value/customer projection regressions; no private report inputs."""
import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import zipfile

from tests.unit._util import ROOT, load

SKILLS = ROOT / "plugin/skills"
BLUE = SKILLS / "frontier-blueprint"
IDENTITY = SKILLS / "frontier-agent-identity"


def script(skill, name):
    with mock.patch.object(sys, "path", [str(skill / "scripts"), *sys.path]):
        return load(f"plugin/skills/{skill.name}/scripts/{name}.py", f"vcp_{name}")


def write(path, value):
    path.write_text(json.dumps(value) + "\n", encoding="utf-8", newline="\n")
    return path


def call(module, args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = module.main([str(x) for x in args])
    return code, out.getvalue(), err.getvalue()


class CustomerQuestions(unittest.TestCase):
    def setUp(self):
        self.cp = script(SKILLS / "frontier-context-discovery", "context_pack")
        self.bb = script(BLUE, "build_blueprint")
        self.seed = script(BLUE, "seed_blueprint")
        self.ctx = {
            "schema": "frontier-context/1.0",
            "customer": {"name": "Caldova Industrial AG", "short": "Caldova"},
            "sources": [{"id": "E-PUBLIC", "type": "workshop", "title": "Caldova workshop",
                         "visibility": "customer"},
                        {"id": "E-PRIVATE", "type": "note", "title": "VCP_PRIVATE_SOURCE",
                         "visibility": "internal"}],
            "facts": [], "journeys": [{"name": "Service"}],
            "open_questions": [
                {"id": "Q-SAFE", "q": "Confirm service volume?", "visibility": "customer",
                 "src": ["E-PUBLIC"]},
                {"id": "Q-UNCITED", "q": "Who owns the baseline?", "visibility": "customer"},
                {"id": "Q-PRIVATE", "q": "VCP_PRIVATE_QUESTION", "visibility": "internal"},
                {"id": "Q-UNLABELLED", "q": "VCP_UNLABELLED_QUESTION"},
                {"id": "Q-MIXED", "q": "VCP_MIXED_QUESTION", "visibility": "customer",
                 "evidence": [{"source": "E-PUBLIC"}, {"source": "E-PRIVATE"}]},
                {"id": "Q-UNKNOWN", "q": "VCP_UNKNOWN_QUESTION", "visibility": "customer",
                 "src": ["E-UNRESOLVED"]},
            ],
        }

    def assert_customer_questions(self, text):
        self.assertIn("Confirm service volume?", text)
        self.assertIn("Who owns the baseline?", text)
        for token in ("VCP_PRIVATE", "VCP_UNLABELLED", "VCP_MIXED", "VCP_UNKNOWN",
                      "Q-PRIVATE", "Q-UNLABELLED", "Q-MIXED", "Q-UNKNOWN",
                      "E-PRIVATE", "E-UNRESOLVED"):
            self.assertNotIn(token, text)

    def test_internal_retention_customer_filter_and_anonymous_review_gap(self):
        original = copy.deepcopy(self.ctx)
        internal = self.cp.render(self.ctx, "internal")
        for q in self.ctx["open_questions"]:
            self.assertIn(q["q"], internal)
        customer = self.cp.render(self.ctx, "customer")
        self.assert_customer_questions(customer)
        self.assertIn("sharing review", customer.lower())
        self.assertIn("Open questions", customer)
        facts = customer.split("## Facts by category", 1)[1].split("## Open questions", 1)[0]
        self.assertNotIn("Who owns the baseline?", facts)
        self.assertEqual(self.ctx, original)

    def test_malformed_questions_fail_validation_and_render_without_write(self):
        cases = ["text", None, 3, [], {"q": "Question", "visibility": True},
                 {"q": "Question", "visibility": "public"},
                 {"q": 3, "visibility": "customer"},
                 {"q": "Question", "src": [3], "visibility": "customer"}]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "evidence.md"
            target.write_text("previous safe output", encoding="utf-8")
            for bad in cases:
                with self.subTest(bad=bad):
                    ctx = dict(self.ctx, open_questions=[bad])
                    self.assertEqual(self.cp.validate(ctx)["status"], "error")
                    source = write(root / "context.json", ctx)
                    code, _, err = call(self.cp, ["render", source, "--out", target,
                                                  "--audience", "customer"])
                    self.assertEqual(code, 2, err)
                    self.assertEqual(target.read_text(encoding="utf-8"), "previous safe output")

    def test_seed_keeps_privacy_and_direct_blueprint_projection_agrees(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = write(root / "context.json", self.ctx)
            target = root / "blueprint.json"
            code, _, err = call(self.seed, ["--context", source, "--out", target])
            self.assertEqual(code, 0, err)
            bp = json.loads(target.read_text(encoding="utf-8"))
            questions = [q for d in bp["domains"] for qs in d["discovery"].values() for q in qs]
            safe = next(q for q in questions if q["q"] == "Confirm service volume?")
            self.assertEqual(safe["visibility"], "customer")
            self.assertEqual(safe["src"], ["E-PUBLIC"])
            projected = self.bb.customer_version(bp, self.bb.Report())
            self.assert_customer_questions(json.dumps(projected))
            for bad in ({"q": "bad", "visibility": 1}, {"q": []}):
                bp["domains"][0]["discovery"] = {"Data": [bad]}
                with self.assertRaises(ValueError):
                    self.bb.customer_version(bp, self.bb.Report())

    def test_blueprint_internal_shorthand_survives_but_customer_requires_label(self):
        bp = {"schema": "frontier-blueprint/1.0",
              "meta": {"customer": "Caldova Industrial AG", "audience": "internal"},
              "evidence": [],
              "domains": [{"id": "D1", "name": "Service",
                           "discovery": {"Data": ["Confirm the Caldova baseline?"]}}],
              "parameters": {"q": "Caldova search parameter", "visibility": "customer"}}
        internal = self.bb.normalise(copy.deepcopy(bp), self.bb.Report())
        question = internal["domains"][0]["discovery"]["Data"][0]
        self.assertEqual(question["q"], "Confirm the Caldova baseline?")
        self.assertNotIn("visibility", question)
        for source in (bp, internal):
            with self.subTest(normalized=source is internal):
                customer = self.bb.customer_version(copy.deepcopy(source), self.bb.Report())
                self.assertEqual(customer["domains"][0]["discovery"]["Data"], [])
                self.assertEqual(customer["parameters"], bp["parameters"])
                self.assertNotIn("Confirm the Caldova baseline?", json.dumps(customer))
        self.assertEqual(bp["domains"][0]["discovery"]["Data"], ["Confirm the Caldova baseline?"])
```

```powershell
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerQuestions -v
```

Expected RED: private/unlabelled questions printed, malformed shape unchecked,
seed loses visibility/citations, and direct customer projection retains legacy
unlabelled strings. The internal shorthand assertion may already pass; it must
remain passing rather than being reclassified as malformed. No report data or
real customer data involved.

The minimal focused shorthand/container-scope regression command is:

```powershell
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerQuestions.test_blueprint_internal_shorthand_survives_but_customer_requires_label -v
```

Expected RED: unlabelled question retained in customer output. Expected GREEN
after C1.4: internal normalization retains `{"q": ...}` without a visibility
label, both raw/normalized customer paths withhold it, unrelated `parameters.q`
is unchanged.

- [ ] **C1.2 GREEN:** In `context_pack.py`, add this complete helper before
  `validate`:

```python
def question_error(q):
    if not isinstance(q, dict) or not isinstance(q.get("q"), str) or not q["q"].strip():
        return "open question must be an object with nonempty q text"
    if "visibility" in q and q["visibility"] not in ("internal", "customer"):
        return "open question visibility must be internal or customer"
    if "internal" in q and not isinstance(q["internal"], bool):
        return "open question internal flag must be boolean"
    for key in ("src", "content_src"):
        if key in q and (not isinstance(q[key], list)
                         or any(not isinstance(s, str) or not s for s in q[key])):
            return "open question citations must be lists of source ids"
    if "evidence" in q:
        if not isinstance(q["evidence"], list):
            return "open question evidence must be a list"
        for evidence in q["evidence"]:
            if (not isinstance(evidence, dict) or not isinstance(evidence.get("source"), str)
                    or not evidence["source"]):
                return "open question evidence needs a source id"
    return None
```

Immediately before `internal = sum(...)` in `validate`, insert:

```python
    questions = ctx.get("open_questions", [])
    if not isinstance(questions, list):
        errors.append("open_questions must be a list")
        questions = []
    review_needed = False
    safe_ids = {s["id"] for s in sources if s.get("visibility") == "customer"}
    for q in questions:
        error = question_error(q)
        if error:
            errors.append(error)
            continue
        refs = set(cites(q)) | set(q.get("content_src", []))
        if q.get("visibility") != "customer" or q.get("internal") is True or not refs <= safe_ids:
            review_needed = True
    if review_needed:
        gaps.append("Open questions need author sharing review before customer export")
```

At the start of `render` insert validation of **question structure** only.
Do not turn ordinary context coverage gaps into errors:

```python
    questions = ctx.get("open_questions", [])
    if not isinstance(questions, list):
        raise ValueError("open_questions must be a list")
    for question in questions:
        error = question_error(question)
        if error:
            raise ValueError(error)
```

Replace `oq = as_list(ctx.get("open_questions"))`:

```python
    safe_ids = {s.get("id") for s in sources if s.get("visibility") == "customer"}
    oq = [q for q in questions if audience != "customer" or
          (q.get("visibility") == "customer" and q.get("internal") is not True
           and (set(cites(q)) | set(q.get("content_src", []))) <= safe_ids)]
```

Replace the render-mode write in `main` with:

```python
    try:
        text = render(ctx, a.audience)
    except (ValueError, TypeError, KeyError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    Path(a.out).write_text(text, encoding="utf-8", newline="\n")
```

- [ ] **C1.3 GREEN:** In `seed_blueprint.py`, replace the `disc[cat].append`
  statement with this exact block. Do not silently add `visibility:customer`
  to the bank or imported questions:

```python
                if not isinstance(q, dict) or not isinstance(q.get("q"), str):
                    print("ERROR: open question must be an object with q text", file=sys.stderr)
                    return 2
                disc[cat].append({**{k: q[k] for k in
                                    ("id", "visibility", "internal", "src", "evidence", "content_src")
                                    if k in q},
                                  "q": q["q"], "why": q.get("why", ""), "status": "open"})
```

Move the `isinstance(q, dict)` test **before** `mine(q)` in that loop so
malformed data cannot trigger attribute errors. The exact loop prefix becomes:

```python
        for q in as_list(ctx.get("open_questions")):
            if not isinstance(q, dict) or not isinstance(q.get("q"), str):
                print("ERROR: open question must be an object with q text", file=sys.stderr)
                return 2
            if mine(q) or not q.get("journey"):
```

- [ ] **C1.4 GREEN:** In `build_blueprint.py`, add a byte-identical
  `question_error` helper (C1.2) near `customer_version`; no import from an
  optional sibling or new supporting file. Add this helper:

```python
def project_questions(obj, evidence, rep):
    safe_ids = {e["id"] for e in evidence if e.get("visibility") == "customer"}
    withheld = False

    def questions(values, *, shorthand=False):
        nonlocal withheld
        if not shorthand and not isinstance(values, list):
            raise ValueError("open_questions must be a list")
        kept = []
        for question in as_list(values):
            # Existing Blueprint discovery shorthand is valid internally.
            # It has no explicit sharing label, even on direct customer calls.
            if shorthand and isinstance(question, str):
                withheld = True
                continue
            error = question_error(question)
            if error:
                raise ValueError(error)
            refs = set(src_ids(question.get("src"))) | set(src_ids(question.get("content_src")))
            refs |= {entry["source"] for entry in question.get("evidence", [])}
            if (question.get("visibility") != "customer" or question.get("internal") is True
                    or not refs <= safe_ids):
                withheld = True
                continue
            kept.append(question)
        return kept

    # Only the actual Blueprint question containers participate. A dictionary
    # elsewhere carrying a key named q is not automatically a workshop question.
    if "open_questions" in obj:
        obj["open_questions"] = questions(obj["open_questions"])
    for domain in as_list(obj.get("domains")):
        if not isinstance(domain, dict) or "discovery" not in domain:
            continue
        discovery = domain["discovery"]
        if not isinstance(discovery, dict):
            raise ValueError("discovery must be an object of category -> questions")
        domain["discovery"] = {category: questions(values, shorthand=True)
                               for category, values in discovery.items()}
    if withheld:
        rep.warn("Open questions need author sharing review before customer export")
    return obj
```

In `customer_version`, replace `out = copy.deepcopy(bp)` with:

```python
    out = project_questions(copy.deepcopy(bp), as_list(bp.get("evidence")), rep)
```

In `normalise`'s discovery loop, **preserve** its existing string-to-object
conversion, then immediately validate the resulting object before
`q.setdefault("id", ...)`. The complete loop prefix is:

```python
            fixed = []
            for q in as_list(qs):
                n += 1
                if isinstance(q, str):
                    q = {"q": q}
                error = question_error(q)
                if error:
                    rep.err(error)
                    continue
                q.setdefault("id", f"{d['id']}-Q{n:02d}")
```

Keep the remainder of the current stable-ID/status loop unchanged. Retain
`as_list(qs)` for existing internal shorthand; add no customer label. Context
pack questions remain objects and malformed context types still fail. Blueprint
discovery strings remain valid internally but are withheld from customer
projection, including direct unnormalised calls.

Rerun C1.1: expected all four tests pass. Then:

```powershell
python -B -m unittest tests.unit.test_risks_prd tests.unit.test_ontology tests.unit.test_handover_17 -v
```

All existing financial, ontology ancestry and promoted-content privacy refusals
remain. A safe uncited customer question remains under questions, never facts.

## 6. Task C2 — Ordinary customer identity and safe publication (VCP-04/06)

- [ ] **C2.1 RED:** Append the complete class below to C's test module.
  Actual subprocess builders are used for the positive kit, not success-shaped
  mocks. The failure probes patch only the specific failing boundary.

```python
class CustomerPublication(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.wrapper = script(BLUE, "build_with_identity")
        self.bp = json.loads((BLUE / "examples/caldova-blueprint.json").read_text(encoding="utf-8"))
        self.bp["meta"]["audience"] = "internal"
        self.bp["meta"].setdefault("internal_terms", []).append("VCP_PRIVATE_SENTINEL")
        self.bp["evidence"].append({"id": "E-VCP-PRIVATE", "visibility": "internal",
                                     "type": "note", "title": "VCP_PRIVATE_SENTINEL"})
        self.bp["domains"][0]["agents"].append({
            "id": "A-VCP-PRIVATE", "name": "VCP_PRIVATE_SENTINEL",
            "internal": True, "technology": "Copilot Studio", "src": ["E-VCP-PRIVATE"]})
        self.bp["domains"][0]["discovery"] = {"Data": [
            {"id": "Q-VCP-PRIVATE", "q": "VCP_PRIVATE_SENTINEL", "visibility": "internal"},
            {"id": "Q-VCP-PUBLIC", "q": "Confirm the Caldova baseline?", "visibility": "customer"}]}
        self.source = write(self.root / "blueprint.json", self.bp)
        self.before = self.source.read_bytes()
        self.tokens = ("VCP_PRIVATE_SENTINEL", "A-VCP-PRIVATE", "E-VCP-PRIVATE", "Q-VCP-PRIVATE")

    def args(self, out, *extra):
        return ["--data", self.source, "--out-dir", out, "--audience", "customer",
                "--no-png", "--save-normalized", self.root / (out.name + "-normalized.json"),
                "--report", self.root / (out.name + "-report.json"), *extra]

    def assert_safe(self, out):
        files = [p for p in out.rglob("*") if p.is_file()]
        self.assertTrue(files)
        for path in files:
            for token in self.tokens:
                self.assertNotIn(token.encode(), path.read_bytes(), str(path))
                self.assertNotIn(token, str(path.relative_to(out)))
            if path.suffix == ".zip":
                with zipfile.ZipFile(path) as archive:
                    self.assertIsNone(archive.testzip())
                    config_name = next(name for name in archive.namelist()
                                       if name.endswith("/config/agent-identity.json"))
                    config = json.loads(archive.read(config_name))
                    self.assertEqual(config["audience"], "customer")
                    ids = {a["id"] for a in config["agents"]}
                    self.assertNotIn("A-VCP-PRIVATE", ids)
                    for member in archive.infolist():
                        for token in self.tokens:
                            self.assertNotIn(token, member.filename)
                            self.assertNotIn(token.encode(), archive.read(member), member.filename)
        bpi = next(out.glob("identity/*-blueprint-identity.json"))
        projected = json.loads(bpi.read_text(encoding="utf-8"))
        self.assertEqual(projected["meta"]["audience"], "customer")
        config = json.loads(next(out.glob("identity/*-agent-identity/config/agent-identity.json"))
                            .read_text(encoding="utf-8"))
        self.assertEqual(config["customer"]["name"], projected["meta"]["customer"])
        self.assertEqual(config["source"]["blueprint"], projected["meta"]["id"])
        self.assertEqual(projected["identity"]["package"], next(out.glob("identity/*.zip")).name)
        self.assertEqual(self.source.read_bytes(), self.before)

    def test_real_ordinary_customer_seed_and_apply_are_projected_and_repeatable(self):
        invoked = []
        original = self.wrapper.run

        def observed(script_path, *args):
            if script_path.name in {"seed_identity.py", "apply_identity.py"}:
                path = Path(args[args.index("--blueprint") + 1])
                document = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(document["meta"]["audience"], "customer")
                for token in self.tokens:
                    self.assertNotIn(token, json.dumps(document))
                invoked.append(script_path.name)
            return original(script_path, *args)

        outputs = [self.root / "first", self.root / "second"]
        with mock.patch.object(self.wrapper, "run", side_effect=observed):
            for out in outputs:
                code, summary, err = call(self.wrapper, self.args(out))
                self.assertEqual(code, 0, (summary, err))
                self.assertEqual(json.loads(summary)["audience"], "customer")
                self.assert_safe(out)
                self.assertFalse((out / "value-finops").exists())
                for target in (self.root / (out.name + "-normalized.json"),
                               self.root / (out.name + "-report.json")):
                    for token in self.tokens:
                        self.assertNotIn(token.encode(), target.read_bytes())
        self.assertEqual(invoked, ["seed_identity.py", "apply_identity.py"] * 2)
        self.assertEqual(next(outputs[0].glob("identity/*.zip")).read_bytes(),
                         next(outputs[1].glob("identity/*.zip")).read_bytes())

    def test_explicit_config_palette_and_brand_follow_projection_without_source_writes(self):
        config = json.loads((IDENTITY / "examples/caldova-agent-identity.json").read_text(encoding="utf-8"))
        config["agents"].append({"id": "A-VCP-PRIVATE", "internal": True,
                                 "name": "VCP_PRIVATE_SENTINEL"})
        config["internal_notes"] = "VCP_PRIVATE_SENTINEL"
        palette = json.loads((IDENTITY / "examples/caldova-palette.json").read_text(encoding="utf-8"))
        palette["internal_notes"] = "VCP_PRIVATE_SENTINEL"
        brand = {"schema": "frontier-brand/1.0", "customer": "Caldova Industrial AG",
                 "short": "Caldova", "internal_notes": "VCP_PRIVATE_SENTINEL"}
        paths = [write(self.root / name, doc) for name, doc in
                 (("config.json", config), ("palette.json", palette), ("brand.json", brand))]
        before = {p: p.read_bytes() for p in paths}
        out = self.root / "explicit"
        code, summary, err = call(self.wrapper, self.args(out, "--identity-config", paths[0],
                                                        "--palette", paths[1], "--brand", paths[2]))
        self.assertEqual(code, 0, (summary, err))
        self.assert_safe(out)
        self.assertEqual({p: p.read_bytes() for p in paths}, before)

    def test_requested_identity_failure_has_no_silent_fallback_or_public_stage(self):
        out = self.root / "failed"
        with mock.patch.object(self.wrapper, "build_identity",
                               side_effect=self.wrapper.IdentityError("VCP_PRIVATE_SENTINEL")):
            code, summary, err = call(self.wrapper, self.args(out))
        self.assertEqual(code, 2, (summary, err))
        self.assertEqual(summary, "")
        self.assertNotIn("VCP_PRIVATE_SENTINEL", err)
        self.assertFalse(out.exists())
        self.assertFalse((self.root / "failed-normalized.json").exists())
        self.assertFalse((self.root / "failed-report.json").exists())
        code, summary, err = call(self.wrapper, self.args(self.root / "without", "--no-identity"))
        self.assertEqual(code, 0, (summary, err))
        self.assertIsNone(json.loads(summary)["identity"])

    def test_conflicting_target_and_failed_projection_preserve_unrelated_files(self):
        out = self.root / "existing"
        out.mkdir()
        unrelated = out / "unrelated.txt"
        unrelated.write_bytes(b"do not delete")
        with mock.patch.object(self.wrapper, "build_identity") as build:
            code, _, _ = call(self.wrapper, self.args(out))
            self.assertEqual(code, 2)
            build.assert_not_called()
        self.assertEqual(unrelated.read_bytes(), b"do not delete")
        self.assertEqual(list(out.iterdir()), [unrelated])
        bp = copy.deepcopy(self.bp)
        bp["meta"]["subtitle"] = "VCP_PRIVATE_SENTINEL"
        write(self.source, bp)
        code, _, _ = call(self.wrapper, self.args(self.root / "bad-projection"))
        self.assertEqual(code, 2)
        self.assertFalse((self.root / "bad-projection").exists())

    def test_private_or_unresolved_identity_inputs_and_bad_theme_refuse(self):
        palette = json.loads((IDENTITY / "examples/caldova-palette.json").read_text(encoding="utf-8"))
        config = json.loads((IDENTITY / "examples/caldova-agent-identity.json").read_text(encoding="utf-8"))
        cfg, pal = write(self.root / "cfg.json", config), write(self.root / "pal.json", palette)
        for index, bad in enumerate((dict(palette, visibility="internal"),
                                     dict(palette, src=["E-VCP-PRIVATE", "E01"]),
                                     dict(palette, src=["E-UNRESOLVED"]))):
            write(pal, bad)
            out = self.root / f"bad-input-{index}"
            code, _, _ = call(self.wrapper, self.args(out, "--identity-config", cfg, "--palette", pal))
            self.assertEqual(code, 2)
            self.assertFalse(out.exists())
        theme = self.root / "theme.pptx"
        theme.write_bytes(b"not an Office archive")
        code, _, _ = call(self.wrapper, self.args(self.root / "bad-theme", "--theme", theme))
        self.assertEqual(code, 2)
        self.assertFalse((self.root / "bad-theme").exists())

    def test_customer_value_copy_is_private_and_invalid_requested_value_refuses(self):
        value = {"schema": "frontier-value/1.0", "horizon_years": 1, "discount_rate": 0,
                 "use_cases": [{"id": self.bp["domains"][0]["use_cases"][0]["id"],
                                "agents": [], "vars": {},
                                "levers": [{"formula": "100", "category": "cash"}]}]}
        source = write(self.root / "value.json", value)
        before = source.read_bytes()
        out = self.root / "value"
        code, summary, err = call(self.wrapper, self.args(out, "--value", source, "--no-identity"))
        self.assertEqual(code, 0, (summary, err))
        self.assertEqual(source.read_bytes(), before)
        self.assertFalse((out / "value-finops" / "value.json").exists())
        normalized = json.loads((self.root / "value-normalized.json").read_text(encoding="utf-8"))
        self.assertIsNone(normalized["value_case"]["totals"]["npv"])
        self.assertEqual(normalized["value_case"]["totals"]["cost_basis"]["status"], "unavailable")
        write(source, dict(value, horizon_years="bad"))
        code, _, _ = call(self.wrapper, self.args(self.root / "invalid-value",
                                                 "--value", source, "--no-identity"))
        self.assertEqual(code, 2)
        self.assertFalse((self.root / "invalid-value").exists())
```

```powershell
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication -v
```

Expected RED: apply sees internal blueprint, raw outputs leak, audience absent
in kit config, existing target reused, identity failure silently falls back,
bad theme/ordinary value falsely succeeds. Archive root is the actual
`make_kit.zip_dir` layout: the kit-folder prefix precedes `config/...`.
Keep that existing ZIP layout; do not invent a rootless archive.

- [ ] **C2.2 GREEN — Project identity inputs:** In `build_with_identity.py`
  add `import zipfile`. Add these complete helpers before `build_identity`:

```python
def blueprint_agent_ids(bp):
    ids = set()
    for domain in bp.get("domains", []):
        team = list(domain.get("agents", []))
        if isinstance(domain.get("orchestrator"), dict):
            team.append(domain["orchestrator"])
        ids.update(a["id"] for a in team if a.get("id"))
        if isinstance(domain.get("data_agent"), dict) and domain["data_agent"].get("name"):
            ids.add(domain["data_agent"].get("id") or f"{domain['id']}-DATA")
    return ids


def customer_identity_input(lib, bp, document):
    safe = {e["id"] for e in bp.get("evidence", []) if e.get("visibility") == "customer"}

    def check(value):
        if isinstance(value, dict):
            if "visibility" in value and value["visibility"] not in ("internal", "customer"):
                raise ValueError("Identity visibility is malformed")
            if value.get("internal") is True or value.get("visibility") == "internal":
                return
            refs = set()
            for key in ("src", "content_src"):
                if key in value:
                    if not isinstance(value[key], list) or any(not isinstance(s, str) for s in value[key]):
                        raise ValueError("Identity citations are malformed")
                    refs.update(value[key])
            # Identity's existing evidence arrays may contain string ids.
            if isinstance(value.get("evidence"), list):
                for entry in value["evidence"]:
                    if isinstance(entry, str):
                        refs.add(entry)
                    elif isinstance(entry, dict) and isinstance(entry.get("source"), str):
                        refs.add(entry["source"])
                    else:
                        raise ValueError("Identity evidence is malformed")
            if not refs <= safe:
                raise ValueError("Identity input needs customer-safe resolved citations")
            for child in value.values():
                check(child)
        elif isinstance(value, list):
            for child in value:
                check(child)

    if not isinstance(document, dict):
        raise ValueError("Identity input must be an object")
    check(document)
    rep = lib.Report()
    projected = lib.customer_version({"evidence": bp.get("evidence", []),
                                      "identity_input": copy.deepcopy(document)}, rep)
    result = projected.get("identity_input")
    if rep.errors or result is None:
        raise ValueError("Identity input cannot be projected")
    result["audience"] = "customer"
    return result


def prepare_customer_identity(a, lib, bp, private_work):
    rep = lib.Report()
    projected = lib.customer_version(copy.deepcopy(bp), rep)
    if rep.errors:
        raise ValueError("Customer blueprint projection refused")
    # The projected copy, never the caller's original, seeds AND receives identity.
    seed = private_work / "identity-seed.json"
    seed.write_text(json.dumps(projected, ensure_ascii=False, allow_nan=False),
                    encoding="utf-8", newline="\n")
    schemas = {"identity_config": "frontier-agent-identity/1.0",
               "palette": "frontier-agent-palette/1.0", "brand": "frontier-brand/1.0"}
    for attribute, schema in schemas.items():
        source = getattr(a, attribute, None)
        if not source:
            continue
        document = customer_identity_input(lib, projected, lib.read_document(source))
        if document.get("schema") != schema:
            raise ValueError("Unsupported identity input schema")
        if attribute == "identity_config":
            allowed, original = blueprint_agent_ids(projected), blueprint_agent_ids(bp)
            agents = document.get("agents")
            if not isinstance(agents, list) or any(not isinstance(row, dict) for row in agents):
                raise ValueError("Identity configuration needs agent objects")
            if any(row.get("id") not in original for row in agents):
                raise ValueError("Identity configuration references an unknown blueprint agent")
            document["agents"] = [row for row in agents if row.get("id") in allowed]
            customer = document.get("customer", {})
            if customer.get("name") != projected["meta"].get("customer"):
                raise ValueError("Identity customer does not match the projected blueprint")
            source_metadata = document.setdefault("source", {})
            if source_metadata.get("blueprint") not in (None, projected["meta"].get("id")):
                raise ValueError("Identity blueprint reference does not match")
            source_metadata.update({"blueprint": projected["meta"].get("id"), "audience": "customer"})
        path = private_work / f"customer-{attribute}.json"
        path.write_text(json.dumps(document, ensure_ascii=False, allow_nan=False),
                        encoding="utf-8", newline="\n")
        setattr(a, attribute, str(path))
    if a.theme and not a.brand:
        extracted = private_work / "theme-brand.json"
        code, _, _ = run(ID_SCRIPTS / "read_office_theme.py", a.theme, "--out", extracted,
                         "--customer", projected["meta"].get("customer", ""),
                         "--short", projected["meta"].get("short", "Caldova"))
        if code:
            raise ValueError("Requested customer theme extraction failed")
        document = customer_identity_input(lib, projected, lib.read_document(extracted))
        extracted.write_text(json.dumps(document, ensure_ascii=False, allow_nan=False),
                             encoding="utf-8", newline="\n")
        a.brand, a.theme = str(extracted), None
    return seed


def restore_successor_ancestry(lib, identity_path, original, private_work):
    # The outgoing BPI stays projected. The financial engine receives original
    # authoritative ancestry plus only the already-projected identity fields.
    projected = lib.read_document(identity_path)
    raw = copy.deepcopy(original)
    if "identity" in projected:
        raw["identity"] = projected["identity"]
    by_id = {}
    for domain in projected.get("domains", []):
        team = list(domain.get("agents", []))
        if isinstance(domain.get("orchestrator"), dict):
            team.append(domain["orchestrator"])
        for agent in team:
            if "identity" in agent:
                by_id[agent["id"]] = agent["identity"]
    for domain in raw.get("domains", []):
        team = list(domain.get("agents", []))
        if isinstance(domain.get("orchestrator"), dict):
            team.append(domain["orchestrator"])
        for agent in team:
            if agent.get("id") in by_id:
                agent["identity"] = by_id[agent["id"]]
    path = private_work / "financial-blueprint-with-identity.json"
    path.write_text(json.dumps(raw, ensure_ascii=False, allow_nan=False),
                    encoding="utf-8", newline="\n")
    return path
```

`--theme` is read by the existing colour/font-only extractor in private storage.
Its generated provenance, names and brand fields pass the same policy and
certificate; an unreadable or unsafe theme refuses, never substitutes colours.
This is not semantic Office DLP or external sharing clearance.

- [ ] **C2.3 GREEN — Seed/apply paths and metadata:** In `build_identity`,
  replace `--blueprint", a.data` in the `apply_identity.py` call with
  `--blueprint", seed_data or a.data`. Immediately after reading the generated
  config (`if config is None: ...`), insert:

```python
    if seed_data is not None:
        config["audience"] = "customer"
        config.setdefault("source", {})["audience"] = "customer"
        cfg.write_text(json.dumps(config, ensure_ascii=False, allow_nan=False),
                       encoding="utf-8", newline="\n")
        palette = json.loads(pal.read_text(encoding="utf-8"))
        palette["audience"] = "customer"
        pal.write_text(json.dumps(palette, ensure_ascii=False, allow_nan=False),
                       encoding="utf-8", newline="\n")
```

Explicit cfg/pal are already private projected copies; internal invocations
retain current behaviour. No caller file is rewritten.

In `build`, replace its first three lines with:

```python
    meta = bp.get("meta") or {}
    customer = (a.audience or str(meta.get("audience", "internal")).lower()) == "customer"
    staged = bool(successor) or customer
    out = private_work / "artifacts" if staged else Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
```

Retain the subsequent existing `meta`/short/html assignments. Replace the
entire current block from the later `customer = ...` through the identity
exception handler with:

```python
    seed_data = None
    if customer:
        seed_data = prepare_customer_identity(a, lib,
                                              successor["blueprint"] if successor else bp,
                                              private_work)
        if not successor:
            data = seed_data
            a.data = str(seed_data)
    if not a.no_identity:
        try:
            data = build_identity(a, out, short, slugify(short), summary, seed_data=seed_data)
            if successor and customer:
                data = restore_successor_ancestry(lib, data, successor["blueprint"], private_work)
        except IdentityError:
            if staged:
                raise ValueError("Requested identity component failed; no artifacts published") from None
            summary["notes"].append("Identity kit not built. The internal blueprint was built without identity.")
```

Set `normalized` and `report` to private paths for `staged`, not only
`successor`. After child blueprint build, fail before publication on any
`staged and code`. Replace that existing error branch with:

```python
    if staged and code:
        raise ValueError("Final staged Blueprint validation/build refused")
```

Before printing summary, add:

```python
    if customer:
        summary["audience"] = "customer"
        summary["html_name"] = html.name
```

Retain successor `write_agent_finops` and native source validation; do not
clear markers, remove baselines or trust customer-projected financial sources.

- [ ] **C2.4 GREEN — Certify and publish:** Add these complete helpers in
  `build_with_identity.py`. They certify all bytes before writing any public
  path and reject uncertified target reuse. The current wrapper uses exclusive
  writes, and the current Blueprint writer explicitly disclaims an OS-level
  transactional guarantee; neither provides a race-safe public rollback API.
  Reuse those source/path preflights and exclusive writes. Do not invent
  ownership from a pathname, hash or a check-then-unlink on this shared host.
  Private working storage is cleaned by its existing TemporaryDirectory owner.

  Once public writes have begun, an I/O failure preserves the target and
  explicitly reports **publication incomplete; cleanup incomplete**. No
  automatic public unlink/rmdir is attempted: another writer may have replaced
  an owned file or added unrelated content. A person inspects the partial safe
  candidate; the caller must choose a new target, never reuse the uncertified
  one. This conservative rollback boundary avoids both unsafe deletion and
  false "nothing published"/"all files removed" claims. The validated isolated
  stage is the primary audience boundary; byte scans are secondary regression
  checks, not sharing approval or authenticated DLP.

```python
class CustomerPublicationIncomplete(ValueError):
    """Publication may have partial outputs; public cleanup is not safe to infer."""


def customer_output_preflight(a, inputs, html_name):
    out = Path(a.out_dir)
    if out.exists() or out.is_symlink():
        raise ValueError("Customer output must be a new unused directory")
    if Path(html_name).name != html_name or html_name in {".", ".."}:
        raise ValueError("Customer HTML name must be a plain filename")
    for source in (Path(p) for p in inputs if p):
        if source.resolve().is_relative_to(out.resolve()):
            raise ValueError("Customer output cannot contain an input")
    targets = [out / html_name, a.save_normalized, a.report]
    blueprint_library().agent_finops_output_paths(inputs, targets)
    for target in (Path(p) for p in targets if p):
        if target.exists() or target.is_symlink():
            raise ValueError("Customer output destination already exists")


def customer_forbidden(bp, projected):
    ids = blueprint_agent_ids(bp) - blueprint_agent_ids(projected)
    ids |= {e["id"] for e in bp.get("evidence", [])} - {e["id"] for e in projected.get("evidence", [])}
    # Explicitly flagged privacy terms, not every occurrence of 'internal'.
    terms = [str(t) for t in bp.get("meta", {}).get("internal_terms", []) if str(t)]
    return sorted(ids), terms


def check_customer_bytes(name, content, ids, terms):
    text = name + "\n" + content.decode("utf-8", errors="ignore")
    if any(term.casefold() in text.casefold() for term in terms):
        raise ValueError("Restricted customer content detected")
    if any(re.search(r"(?<![\w-])" + re.escape(aid) + r"(?![\w-])", text) for aid in ids):
        raise ValueError("Restricted customer reference detected")


def publish_customer(a, lib, private_work, summary, original, inputs):
    stage, out = private_work / "artifacts", Path(a.out_dir)
    rep = lib.Report()
    projected = lib.customer_version(copy.deepcopy(original), rep)
    if rep.errors:
        raise ValueError("Customer certificate source projection refused")
    ids, terms = customer_forbidden(original, projected)
    allowed_agents = blueprint_agent_ids(projected)
    html_name = summary["html_name"]
    customer_output_preflight(a, inputs, html_name)
    plan = []
    for path in sorted(stage.rglob("*")):
        if path.is_symlink():
            raise ValueError("Customer stage contains a link")
        if not path.is_file():
            continue
        relative = path.relative_to(stage)
        # Raw value/legacy cost copies are working inputs, never customer files.
        # Only the projected Blueprint intermediate may leave that subtree.
        if relative.parts[0] == "value-finops" and path.name != "blueprint-value-finops.json":
            continue
        if (relative.parts[0] not in {"identity", "ontology", "agent-finops"}
                and relative.as_posix() != html_name
                and relative.as_posix() != "value-finops/blueprint-value-finops.json"):
            raise ValueError("Unexpected customer auxiliary file")
        content = path.read_bytes()
        if path.suffix == ".json":
            document = lib.read_document(path)
            if document.get("schema") == "frontier-blueprint/1.0":
                check = lib.Report()
                document = lib.customer_version(document, check)
                if check.errors:
                    raise ValueError("Customer intermediate projection refused")
                content = (json.dumps(document, ensure_ascii=False, indent=1, allow_nan=False) + "\n").encode()
            if document.get("schema") == "frontier-agent-identity/1.0":
                if document.get("audience") != "customer":
                    raise ValueError("Identity audience is inconsistent")
                if not {row["id"] for row in document["agents"]} <= allowed_agents:
                    raise ValueError("Identity references are inconsistent")
        check_customer_bytes(relative.as_posix(), content, ids, terms)
        if path.suffix == ".zip":
            with zipfile.ZipFile(path) as archive:
                if archive.testzip() is not None:
                    raise ValueError("Customer identity ZIP failed integrity")
                config_names = [name for name in archive.namelist()
                                if name.endswith("/config/agent-identity.json")]
                if len(config_names) != 1:
                    raise ValueError("Customer ZIP identity configuration is ambiguous")
                config = json.loads(archive.read(config_names[0]))
                if config.get("audience") != "customer":
                    raise ValueError("Customer ZIP audience is inconsistent")
                if not {row["id"] for row in config["agents"]} <= allowed_agents:
                    raise ValueError("Customer ZIP agent references are inconsistent")
                for member in archive.infolist():
                    if (Path(member.filename).is_absolute() or ".." in Path(member.filename).parts
                            or "\\" in member.filename or ":" in member.filename):
                        raise ValueError("Customer ZIP path is unsafe")
                    check_customer_bytes(member.filename, archive.read(member), ids, terms)
        plan.append((out / relative, content))
    normalized = lib.read_document(private_work / "normalized.json")
    if normalized.get("meta", {}).get("audience") != "customer":
        raise ValueError("Final Blueprint audience is inconsistent")
    normalized_bytes = (json.dumps(normalized, ensure_ascii=False, indent=1, allow_nan=False) + "\n").encode()
    check_customer_bytes("normalized.json", normalized_bytes, ids, terms)
    if a.save_normalized:
        plan.append((Path(a.save_normalized), normalized_bytes))
    if a.report:
        # Do not export raw removal paths, private identifiers or private stage paths.
        report = {"status": "ok", "audience": "customer", "out": str(out / html_name),
                  "notice": "Customer projection validated; sharing approval is separate"}
        plan.append((Path(a.report), (json.dumps(report, indent=1) + "\n").encode()))
    if not any(path == out / html_name for path, _ in plan):
        raise ValueError("Customer HTML is missing")
    lib.agent_finops_output_paths(inputs, [path for path, _ in plan])
    if len({str(path.resolve()).casefold() for path, _ in plan}) != len(plan):
        raise ValueError("Customer output destinations collide")
    for path, content in plan:
        if path.exists() or path.is_symlink() or any(p.exists() and not p.is_dir() for p in path.parents):
            raise ValueError("Customer publication destination is unavailable")
        check_customer_bytes(path.name, content, ids, terms)
    identity = summary.get("identity")
    public_identity = None
    if identity:
        public_identity = {key: identity.get(key) for key in
                           ("agents", "matched", "validation", "tests", "seeded")}
        for key in ("kit", "zip", "catalogue", "blueprint_data"):
            value = identity.get(key)
            if value:
                public_identity[key] = str(out / Path(value).relative_to(stage))
    # Validate summary paths BEFORE the first public write too.
    receipt = json.dumps({"audience": "customer", "html": str(out / html_name),
                         "identity": public_identity, "notes": [], "status": "ok"},
                        indent=1, ensure_ascii=False)
    touched_public_output = False
    try:
        for path, content in plan:
            parents = []
            parent = path.parent
            while not parent.exists():
                parents.append(parent)
                parent = parent.parent
            for directory in reversed(parents):
                directory.mkdir()
                touched_public_output = True
            with path.open("xb") as stream:
                touched_public_output = True
                stream.write(content)
    except OSError:
        if touched_public_output:
            # Never delete by a name that another writer may now own.
            # Even empty created directories are uncertified after failure.
            raise CustomerPublicationIncomplete(
                "Customer publication incomplete; cleanup incomplete") from None
        raise ValueError("Customer publication refused before owned output writes") from None
    print(receipt)
```

- [ ] **C2.5 GREEN — Main transaction:** Keep the existing argparse declaration
  and `a = ap.parse_args(argv)`. Replace the remainder of `main` completely:

```python
    customer = False
    try:
        inputs = [getattr(a, name, None) for name in
                  ("data", "value", "finops", "ontology", "identity_config", "palette", "brand", "theme")]
        inputs += list(a.agent_finops) + list(a.agent_finops_review)
        lib, bp, successor = agent_finops_preflight(
            a, Path(a.data), acknowledge_finops_preview=a.acknowledge_finops_preview)
        if a.value or a.finops:
            preview_preflight(a, Path(a.data), acknowledge_finops_preview=a.acknowledge_finops_preview)
        meta = bp.get("meta") or {}
        audience = a.audience or str(meta.get("audience", "internal")).lower()
        customer = audience == "customer"
        short = str(meta.get("short") or str(meta.get("customer") or "Customer").split(" ")[0])
        html_name = a.html or f"{short} - Frontier Company Blueprint.html"
        if customer:
            customer_output_preflight(a, inputs, html_name)
            a.audience = "customer"
        elif successor:
            destinations = agent_finops_destinations(Path(a.out_dir), successor, audience)
            successor_output_preflight(a, inputs, html_name)
            lib.agent_finops_output_paths(inputs, [Path(a.out_dir) / html_name,
                                                   a.save_normalized, a.report, *destinations])
            if any(path.exists() for path in destinations):
                raise ValueError("Agent FinOps output exists; select a new output directory")
        publication = copy.copy(a)  # Preserve original destinations/inputs before private path rewrites.
        with tempfile.TemporaryDirectory() as directory:
            private_work = Path(directory)
            if successor or customer:
                output = io.StringIO()
                with redirect_stdout(output):
                    code = build(a, bp, successor, lib, private_work)
                if code:
                    raise ValueError("Requested staged component failed")
                summary = summary_json(output.getvalue())
                if not isinstance(summary, dict):
                    raise ValueError("Staged build returned no valid summary")
                if customer:
                    publish_customer(publication, lib, private_work, summary, bp, inputs)
                else:
                    publish_successor(publication, lib, private_work, summary, inputs)
                return 0
            return build(a, bp, successor, lib, private_work)
    except CustomerPublicationIncomplete:
        print("ERROR: Customer publication incomplete; cleanup incomplete; "
              "preserve the target and select a new directory", file=sys.stderr)
        return 2
    except (OSError, ValueError, KeyError, TypeError, UnicodeError, IdentityError,
            zipfile.BadZipFile, OverflowError) as exc:
        print("ERROR: Requested customer output failed; no success receipt; inspect the target"
              if customer or a.audience == "customer" else f"ERROR: {exc}", file=sys.stderr)
        return 2
```

The exception tail preserves owned Preview diagnostics for non-customer
refusals; requested customer errors never echo private input or stage paths,
claim public cleanup succeeded, or imply that partial outputs are impossible.

- [ ] **C2.6 GREEN — Requested value is not optional fallback:** In
  `build_value_finops`, replace the absent value-script branch with
  `raise ValueError("Requested value case requires frontier-value-case")`.
  Replace its value calculation error block entirely with:

```python
        if code:
            raise ValueError("Requested value case calculation failed")
```

Replace its value application error/else block with:

```python
        if code:
            raise ValueError("Requested value case application failed")
        current = target
```

No ordinary cost input is invented. Customer raw value copies stay private;
output Blueprint fields preserve B's null contract. Internal valid ordinary
value still succeeds without FinOps, and legacy financial refusals still use
the owner validator before any copies.

- [ ] **C2.7 GREEN checkpoint (not the final C review):**

```powershell
python -B -m unittest tests.unit.test_value_customer_privacy -v
python -B -m unittest tests.unit.test_finops_preview tests.unit.test_finops_baseline_io tests.unit.test_factory_privacy tests.unit.test_identity_catalogue tests.unit.test_cowork_identity -v
```

Expected C's new tests pass, complete actual kit validation/tests pass, no
sentinel in filenames/JSON/HTML/catalogue/ZIP contents, unchanged source bytes,
new-target-only publication and explicit no-identity preserved. Existing
successor original-ancestry customer refusal and source-only FinOps tests must
remain passing. Complete C2.8 and P.2 before C's final SPEC then QUALITY
reviews; this intermediate pass is not that handoff. Any mismatch
requires a reproduced regression and local plan amendment, not an improvised
privacy escape hatch.

### C2.8 — Certificate and failure-path regression closure

- [ ] Append these complete tests to `CustomerPublication` before C2.4's
  publication code. Complete them and P.2 before C's SPEC then QUALITY reviews.
  Focused command and expected RED follow.

```python
    def test_stage_tampering_blocks_output_and_io_failure_reports_incomplete_cleanup(self):
        original_publish = self.wrapper.publish_customer

        def tampered(a, lib, work, summary, bp, inputs):
            kit = next((work / "artifacts").glob("identity/*-agent-identity"))
            (kit / "restricted.txt").write_text("VCP_PRIVATE_SENTINEL", encoding="utf-8")
            return original_publish(a, lib, work, summary, bp, inputs)

        out = self.root / "tampered"
        with mock.patch.object(self.wrapper, "publish_customer", side_effect=tampered):
            code, stdout, _ = call(self.wrapper, self.args(out))
        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertFalse(out.exists())
        self.assertFalse((self.root / "tampered-normalized.json").exists())
        real_open = Path.open

        def denied(path, *args, **kwargs):
            if args and args[0] == "xb" and path.suffix == ".html":
                raise OSError("synthetic disk refusal")
            return real_open(path, *args, **kwargs)

        out = self.root / "disk-failure"
        with mock.patch.object(Path, "open", denied):
            code, stdout, err = call(self.wrapper, self.args(out))
        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("publication incomplete; cleanup incomplete", err.lower())
        self.assertTrue(out.exists(), "created target is preserved, not falsely certified or removed")
        self.assertEqual([p for p in out.rglob("*") if p.is_file()], [])
        self.assertFalse((self.root / "disk-failure-normalized.json").exists())
        with mock.patch.object(self.wrapper, "build_identity") as build:
            code, _, _ = call(self.wrapper, self.args(out))
            self.assertEqual(code, 2, "even an empty failed target must not be reused")
            build.assert_not_called()

    def test_failed_publication_does_not_delete_replaced_or_unrelated_files(self):
        out = self.root / "replaced"
        real_open, real_unlink = Path.open, Path.unlink
        replacement = b"Unrelated replacement owned by another writer"
        unrelated = b"Unrelated caller file"

        def another_writer_then_failure(path, *args, **kwargs):
            if args and args[0] == "xb" and path.suffix == ".zip" and path.is_relative_to(out):
                html = next(out.glob("*.html"))
                real_unlink(html)  # Synthetic other writer, not publisher rollback.
                html.write_bytes(replacement)
                (out / "unrelated.txt").write_bytes(unrelated)
                raise OSError("synthetic publication failure")
            return real_open(path, *args, **kwargs)

        # Faults demonstrate why guessing cleanup ownership is unsafe. The
        # corrected publisher must make neither public cleanup call.
        with mock.patch.object(Path, "open", another_writer_then_failure), \
                mock.patch.object(Path, "unlink", side_effect=OSError("cleanup denied")) as unlink, \
                mock.patch.object(Path, "rmdir", side_effect=OSError("cleanup denied")) as rmdir:
            code, stdout, err = call(self.wrapper, self.args(out))
        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("publication incomplete; cleanup incomplete", err.lower())
        self.assertNotIn("no artifacts published", err.lower())
        self.assertNotIn("files removed", err.lower())
        self.assertEqual(next(out.glob("*.html")).read_bytes(), replacement)
        self.assertEqual((out / "unrelated.txt").read_bytes(), unrelated)
        unlink.assert_not_called()
        rmdir.assert_not_called()
        self.assertEqual(self.source.read_bytes(), self.before)

    def test_valid_customer_theme_is_extracted_privately_and_preserved(self):
        theme = self.root / "caldova.thmx"
        colours = ["dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3",
                   "accent4", "accent5", "accent6", "hlink", "folHlink"]
        xml = ('<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
               'name="Caldova"><a:themeElements><a:clrScheme name="Caldova">' +
               "".join(f'<a:{slot}><a:srgbClr val="{value}"/></a:{slot}>'
                       for slot, value in zip(colours, ["112233", "FFFFFF"] * 6)) +
               '</a:clrScheme><a:fontScheme name="Caldova">'
               '<a:majorFont><a:latin typeface="Aptos"/></a:majorFont>'
               '<a:minorFont><a:latin typeface="Aptos"/></a:minorFont>'
               '</a:fontScheme></a:themeElements></a:theme>')
        with zipfile.ZipFile(theme, "w") as archive:
            archive.writestr("theme/theme/theme1.xml", xml)
        before = theme.read_bytes()
        out = self.root / "theme"
        code, summary, err = call(self.wrapper, self.args(out, "--theme", theme))
        self.assertEqual(code, 0, (summary, err))
        self.assert_safe(out)
        self.assertEqual(theme.read_bytes(), before)
```

```powershell
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_stage_tampering_blocks_output_and_io_failure_reports_incomplete_cleanup tests.unit.test_value_customer_privacy.CustomerPublication.test_failed_publication_does_not_delete_replaced_or_unrelated_files tests.unit.test_value_customer_privacy.CustomerPublication.test_valid_customer_theme_is_extracted_privately_and_preserved -v
```

Expected RED on actual pre-C2 code: absent certified publisher and missing
explicit partial-publication diagnostic. The replacement/cleanup assertions
also prevent the earlier draft's unsafe pathname deletion and false removal
receipt. Expected GREEN with C2.4/C2.5: stage tampering publishes nothing;
write failure returns 2 with an explicit incomplete-cleanup diagnostic and no
success receipt, leaves unrelated/replaced files intact, and refuses target
reuse. These are future test expectations, not executed results. Add reparse
rejection to the stage link condition:

```python
        if path.is_symlink() or getattr(path.lstat(), "st_file_attributes", 0) & 0x400:
            raise ValueError("Customer stage contains a link or reparse point")
```

For successor data-agent identity, extend `restore_successor_ancestry` with
the exact independent journey mapping below before writing `path`. This keeps
original financial ancestry and copies only already-projected identity:

```python
    projected_domains = {d["id"]: d for d in projected.get("domains", [])}
    for domain in raw.get("domains", []):
        safe_data = projected_domains.get(domain["id"], {}).get("data_agent")
        if (isinstance(safe_data, dict) and "identity" in safe_data
                and isinstance(domain.get("data_agent"), dict)):
            domain["data_agent"]["identity"] = safe_data["identity"]
```

Retain the existing `test_finops_baseline_io` real successor chain tests and
run them in C2.7; they must prove original-evidence validation still refuses
private financial material, not merely seed-path mocking.

## 7. Task D/parent — Product documentation and bounded dependencies

No additional functionality, D3 cache, D5–11 polish, packages, tool/model
permissions or issue IDs. Prose does not need invented failing code tests.
Each checkbox is one short edit or validation checkpoint.

- [ ] **D.1:** Update only the body/procedure in
  `plugin\skills\frontier-value-case\SKILL.md` and the calculation/result
  paragraphs in
  `plugin\skills\frontier-value-case\references\value-method.md`.
  Preserve quoted metadata, descriptions, eight-skill routing and version
  1.11.1 if still unpublished. Use the exact contract text:

  > Ordinary benefit-only calculation succeeds with explicit cost-basis gaps.
  > Results use `cost_basis.status` (`unavailable`, `incomplete`, `complete`)
  > and structured `missing` reasons. Without usable supported costs, build,
  > run cost, NPV, budget NPV, ROI, payback and break-even are null, not zero.
  > Annual benefit ranges remain before build and run costs. Discounted
  > benefits and benefit-only sensitivity are labelled present value of
  > benefits (`pv_benefits`), not NPV. Evidenced zero remains zero; ROI is
  > undefined when PV costs are zero. No new ordinary-cost input format or
  > financial capability is provided. Existing financial provenance,
  > acknowledgement and sharing refusals remain.

- [ ] **D.2:** Update the wrapper/customer procedure in
  `plugin\skills\frontier-blueprint\SKILL.md` and the `business_value`,
  `value_case`, identity/audience and discovery field descriptions in
  `plugin\skills\frontier-blueprint\references\blueprint-schema.md`.
  Document the exact B output keys, preserved nulls and metric-specific
  assumption swing fields. Retain blueprint schema **1.0**. Explain:

  > A customer build projects a detached blueprint before identity seed and
  > application, including explicitly supplied configuration, palette and
  > brand. Office themes are extracted privately and their derived fields
  > follow the same policy. Requested identity failure refuses the build;
  > only explicit `--no-identity` selects a kit-free build. Every customer
  > artefact is certified before publication into a new unused target.
  > Conflicting/uncertified targets are refused, not cleaned or reused.
  > Raw value/financial sources and restricted working files are not exports.
  > If an OS write fails after publication starts, the caller receives an
  > explicit incomplete-publication/incomplete-cleanup failure and no success
  > receipt. Preserve that target for human inspection and choose a new one.
  > Automatic cleanup never deletes unrelated or replaced caller files.

- [ ] **D.3:** Update only the question/export paragraphs in
  `plugin\skills\frontier-context-discovery\SKILL.md` and
  `plugin\skills\frontier-context-discovery\references\context-pack.md`.
  Change the question sample to this complete customer-neutral shape:

```json
{"q":"Who owns the Caldova baseline?","journey":"Service","category":"Value & KPIs","why":"Agree measurement ownership","visibility":"customer","src":[]}
```

  Document explicit question visibility and citations, malformed-type failure,
  unlabelled internal retention plus anonymous author sharing-review gap.
  An uncited safe question is not a fact. Seed preserves these fields and
  customer discovery uses the same rule. Existing Blueprint discovery strings
  still normalize to internal unlabelled question objects; direct/normalized
  customer projection withholds them. Context-pack question types remain
  objects; unrelated fields named `q` are not workshop questions.

- [ ] **D.4:** Amend only the relevant current distribution/customer/value
  paragraphs in `plugin\README.md` and `README.md`. Keep Factory optional
  Preview, financial operations source-only, manual sharing/host acceptance
  distinct and current user paths accurate. Do not claim approval/publication,
  hidden reinstall, FinOps restoration, new format or Entra provisioning.
- [ ] **D.5:** Add bullets under the **existing unreleased 1.11.1** section of
  `CHANGELOG.md`: corrected missing-cost/null and benefit-only sensitivity;
  projected customer identity plus certified staged publication; explicit
  question-sharing policy. No new section/version merely to bypass a gate.
- [ ] **D.6:** Add a bounded `### Value/customer correctness follow-on`
  subsection **inside** the current top CWI section of `docs\prd.md`, before
  `## 1.11.0 Agent Factory offline Preview`; link this spec/plan and include
  the VCP-01–08 table by reference, without altering CWI-01–07.
  Add a dated current qualification inside A.12/A.13 stating actual spec
  approval, separately pending plan-content binding/readiness, no release
  authority and new exact-package acceptance required. Preserve historical
  qualifications, original table bytes, IDs and hashes.
- [ ] **D.7:** Add a bounded `### Value/customer correctness follow-on`
  subsection **inside** the current top section of `docs\solution-design.md`,
  before `## 1.11.0 Agent Factory offline Preview`. Describe producer
  availability, null propagation, detached customer inputs and certificate
  transaction; record the rationale as a corrective use of existing policy,
  not an unaccepted new privacy framework. Add actual results only after
  execution, inside the existing Cowork 1.11.1 B.9 checkpoint, before its
  historical 24 November qualification. No new ADR number/acceptance is
  invented.
- [ ] **D.8:** Parent updates the local follow-on row/checkpoint in
  `docs\sprints\SPRINT-014-cowork-install-compatibility.md` with returned
  source-qualified results and limitations. Preserve all earlier rows, local
  links and dates. New plan approval binds reviewed final bytes separately
  from CWI `7c522ca`. Do not update public issue/PR metadata.

### Dependent validation: exact bounded disposition

- [ ] **Parent D.9:** Run current dependent tests before changing a checker:

```powershell
python -B -m unittest tests.unit.test_docs_contract tests.unit.test_docs_demo tests.unit.test_demo_profiles tests.unit.test_demo_raster_1111 -v
python tools\dev.py selftest
```

Expected preservation tests pass: the additions stay inside existing stripped
current-development blocks, so no change to `test_docs_contract.py` or its
original hash fixture is planned. Existing self-test's worked FinOps example
remains 540413 ±1/5.20 ±0.005/1.3 ±0.05/0.031 ±0.0005; do not rewrite it as
benefit-only. Its ordinary installed-core value checks must still pass with
explicit nulls. No self-test/tool change is needed unless a **specific**
dependent assertion fails. Stop and record that failing assertion for a
bounded reviewed plan correction; never blanket-rewrite expectations.

- [ ] **Parent D.10:** Regenerate the actual demo/docs artefacts:

```powershell
python tools\dev.py template package demo docs-demo
python tools\dev.py docs --strict
python -B -m unittest tests.unit.test_docs_contract tests.unit.test_docs_demo -v
```

The sanctioned `tools\build_docs_demo.py` owns the tracked
`docs\demo\caldova-blueprint.html`, `docs\demo\manifest.json` and
`docs\images\caldova` documentation images; never patch HTML/screenshots by
hand. Keep its finite ten-image file list/output paths
as emitted by the tool. Parent records the exact resulting files in evidence.
If a generated asset changes, review the financial labels/privacy visually.

- [ ] **Parent D.11:** Verify current raster input invariants before full
  replay. Intended changes here do **not** change internal identity-kit
  generator inputs: renderer/value/Blueprint output differs, Identity kit
  source/config stays unchanged for the normal internal demo. The finite
  1.11.1 pin should therefore remain
  `0358079f432f25932d308542a796faf26363a378f0b0cf7a9d3b4dea001bf1d9`.
  Keep the exact two existing overridden paths and 205 non-raster inputs /
  223 historical PNGs. No `demo_raster.py`, profile or raster test change is
  planned. If replay disagrees, measure actual kit-relative path/hash deltas,
  do not replace the current profile by the old ZIP or add a wildcard version.
  A needed finite-profile amendment requires parent review and human scope
  confirmation with measured bytes first; old profiles/published 1.11.0/
  original pin evidence remain unchanged.

```powershell
python -B -m unittest tests.unit.test_demo_raster tests.unit.test_demo_raster_17 tests.unit.test_demo_raster_19 tests.unit.test_demo_raster_192 tests.unit.test_demo_raster_110 tests.unit.test_demo_raster_1101 tests.unit.test_demo_raster_111 tests.unit.test_demo_raster_1111 -v
```

Expected all historical/current named-version rejection, corruption, inventory
and byte checks pass unchanged. Do not waive or "bump past" a baseline.

## 8. Task parent — Final integration, package proof and local handoff

### Acceptance coverage (all are required, not inferred from a focused pass)

| Criterion | Substantive proof |
|---|---|
| VCP-01 | B1 missing/no-model/zero-agent/partial-component tests; B2 mixed portfolio and omitted requested row; explicit null at row/year/PV/total/scenario/CLI/applied scopes |
| VCP-02 | B1 exact 15/month, 20 build, 200 PV cost, 1000 NPV, ROI 5, 20/85 payback; evidenced-zero/undefined-ROI; existing HR thresholds and all refusal/privacy/source-binding regressions |
| VCP-03 | B2 600/1200/1800 benefit/PV scenarios, 1200 PV-benefit swing, owner question/ranges; CLI JSON and applied-null assertions; R nested/legacy known-gap, explicit-null, unproven-finite and supported-legacy DOM proof across portfolio/detail/MVP/export; no PV-benefit inference from old NPV |
| VCP-04 | C2 real ordinary seed **and apply** path observations; source/customer/audience equality, BPI package reference, actual config/catalogue/HTML/ZIP bytes; explicit-config/brand/theme test; successor ancestry preservation |
| VCP-05 | C1 mixed/unknown/internal/unlabelled withholding, uncited customer question and facts separation, internal discovery-string compatibility, scoped question containers, malformed context refusal without writes, seed/direct Blueprint agreement and C-owned report anonymity |
| VCP-06 | C2 projected isolated stage and graph/audience certification, secondary sentinel scans, private source preservation, tampered/generation refusal before publication, explicit partial-write/cleanup-incomplete diagnostics, replaced/unrelated-file preservation and failed-target refusal, no raw value auxiliaries |
| VCP-07 | Existing complete eight-skill/extracted installer/native-boolean/cap/maturity/financial controls; required retained receiver; offline subprocess execution without repository fallback |
| VCP-08 | Final amended source fingerprint and all focused logs, strict online L1, DOM, strict isolated-site L2, docs/demo regeneration, repeated exact package/demo/projected artefacts; separate fresh human exact-ZIP acceptance |

- [ ] **P.1 — B-owned closure BEFORE B's SPEC/QUALITY review:** Add this complete
  method to B's `ValueAvailability` class test-first, then honor existing
  unresolved result gaps. This closes the partial-result case where all
  numeric components exist but the source result still names unresolved
  required inputs. Run before the code block below:

```python
    def test_explicit_source_result_gap_blocks_numeric_completeness(self):
        model = {"agents": [{"id": "A-01", "fixed_month": 0,
                              "variable_month": 0, "build": 0}],
                 "missing": [{"agent": "A-01", "assumptions": ["ASS-COST"]}]}
        self.assert_unknown(self.row(model), "incomplete")
```

```powershell
python -B -m unittest tests.unit.test_finops_preview.ValueAvailability.test_explicit_source_result_gap_blocks_numeric_completeness -v
```

Expected RED: numeric row falsely complete. Insert this complete block before
`basis = ...` in B1's `uc_costs`:

```python
    source_gaps = fin_results.get("missing", [])
    if not isinstance(source_gaps, list) or any(not isinstance(gap, dict) for gap in source_gaps):
        raise ValueError("cost result gaps must be a list of objects")
    for gap in source_gaps:
        if gap.get("agent") in ids:
            missing.append({"agent": gap["agent"], "reason": "source_cost_inputs_unresolved"})
            if gap["agent"] in modelled:
                modelled.remove(gap["agent"])
```

Rerun: expected GREEN; B1/B2 and existing source validation remain passing.
This is part of B's slice, not a late parent implementation fix. B completes
it before handoff and before either review; no parallel implementer edits
that test file.

- [ ] **P.2 — C-owned closure BEFORE C's SPEC/QUALITY review:** In C1, append this complete
  method to `CustomerQuestions` **before** sanitising projection diagnostics:

```python
    def test_customer_projection_diagnostics_do_not_echo_private_evidence_ids(self):
        bp = {"schema": "frontier-blueprint/1.0",
              "meta": {"customer": "Caldova Industrial AG"},
              "evidence": self.ctx["sources"],
              "domains": [{"id": "D1", "name": "Service",
                           "discovery": {"Data": self.ctx["open_questions"]}}]}
        rep = self.bb.Report()
        self.bb.customer_version(bp, rep)
        self.assertNotIn("E-PRIVATE", json.dumps(rep.removed))
        self.assertNotIn("Q-PRIVATE", json.dumps(rep.removed))
```

```powershell
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerQuestions.test_customer_projection_diagnostics_do_not_echo_private_evidence_ids -v
```

Expected RED: existing `rep.removed` names internal evidence IDs. In
`customer_version`, replace the internal evidence removal message with:

```python
        rep.removed.append("Restricted evidence withheld")
```

At the end of `customer_version`, before `return out`, add:

```python
    if rep.removed:
        rep.removed[:] = ["Restricted content withheld"]
```

Replace its error containing `t!r` with:

```python
            rep.err("customer version still contains restricted content; rewrite or flag the item internal")
```

Rerun: expected GREEN, then C1/C2/C2.8/regression suites. C completes this
before handoff and both reviews. This bounds public diagnostics, not internal
source logging or a new privacy engine.

- [ ] **P.3 — Run all final focused suites and review the diff:** Parent
  performs specification then correctness review across B/R/C/D, including
  nested consumers, explicit configuration/CLI inputs, no customer fallback,
  safe ZIP consistency and actual numerical thresholds. Review generated diffs
  and screenshots. Never edit source/tests to hush a failing acceptance.

```powershell
python -B -m unittest tests.unit.test_finops_preview tests.unit.test_value_customer_privacy tests.unit.test_factory_package tests.unit.test_factory_privacy tests.unit.test_distribution tests.unit.test_skill_maturity tests.unit.test_cowork_install tests.unit.test_cowork_identity -v
python tools\dev.py template package demo docs-demo dom --strict
```

- [ ] **P.4 — Repeat exact package/demo and exercise the extracted customer
  path:** Execute the complete stdlib command below with existing Python.
  It builds twice into the same sanctioned output locations, compares every
  resulting package/demo file byte, then runs the candidate's own installed
  wrapper twice in isolated temporary storage. It supplies only synthetic
  Caldova data and explicitly strips dependency-shadowing environment state.
  No production source file is created by this proof.

```powershell
python -B -c @'
import copy, hashlib, json, os, pathlib, subprocess, sys, tempfile, zipfile
root = pathlib.Path.cwd()
def snapshot(base):
    return {p.relative_to(base).as_posix(): p.read_bytes()
            for p in sorted(base.rglob("*")) if p.is_file()}
def gate():
    subprocess.run([sys.executable, "tools/dev.py", "package", "demo", "--strict"], check=True)
gate()
first_dist, first_demo = snapshot(root / "dist"), snapshot(root / "build/demo")
gate()
assert first_dist == snapshot(root / "dist"), "repeated package bytes differ"
assert first_demo == snapshot(root / "build/demo"), "repeated demo bytes differ"
archives = list((root / "dist").glob("*.zip"))
candidates = []
for path in archives:
    with zipfile.ZipFile(path) as archive:
        if "skills/frontier-blueprint/scripts/build_with_identity.py" in archive.namelist():
            candidates.append(path)
assert len(candidates) == 1, "select the single current plugin ZIP, not a kit or golden"
candidate = candidates[0]
with tempfile.TemporaryDirectory() as directory:
    work = pathlib.Path(directory)
    package = work / "installed"
    with zipfile.ZipFile(candidate) as archive:
        archive.extractall(package)
    skills = package / "skills"
    assert not (skills / "frontier-finops").exists()
    folders = sorted(p.name for p in skills.iterdir() if p.is_dir())
    assert len(folders) == 8, folders
    for skill in skills.iterdir():
        if skill.is_dir():
            files = [p for p in skill.rglob("*") if p.is_file()]
            assert len(files) <= 21, (skill.name, len(files))
            assert not any(p.suffix == ".pyc" or "__pycache__" in p.parts for p in files)
    bp = json.loads((skills / "frontier-blueprint/examples/caldova-blueprint.json").read_text(encoding="utf-8"))
    bp["meta"]["audience"] = "internal"
    bp["meta"].setdefault("internal_terms", []).append("VCP_PACKAGE_PRIVATE_SENTINEL")
    bp["domains"][0]["agents"].append({"id":"A-PACKAGE-PRIVATE","name":"VCP_PACKAGE_PRIVATE_SENTINEL",
                                       "technology":"Copilot Studio","internal":True})
    source = work / "blueprint.json"
    source.write_text(json.dumps(bp), encoding="utf-8")
    before = source.read_bytes()
    value = skills / "frontier-value-case/examples/caldova-value.json"
    value_before = value.read_bytes()
    env = {k:v for k,v in os.environ.items() if k not in {"PYTHONHOME","PYTHONPATH"}}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONNOUSERSITE"] = "1"
    env["PYTHONUTF8"] = "1"
    outputs = []
    for index in (1, 2):
        out = work / f"customer-{index}"
        normalized = work / f"normalized-{index}.json"
        command = [sys.executable, "-S", "-B", str(skills / "frontier-blueprint/scripts/build_with_identity.py"),
                   "--data", str(source), "--out-dir", str(out), "--audience", "customer",
                   "--value", str(value), "--no-png", "--save-normalized", str(normalized)]
        subprocess.run(command, cwd=work, env=env, check=True)
        files = snapshot(out)
        assert files
        for name, content in files.items():
            assert "A-PACKAGE-PRIVATE" not in name
            assert b"VCP_PACKAGE_PRIVATE_SENTINEL" not in content
            assert b"A-PACKAGE-PRIVATE" not in content
            if name.endswith(".zip"):
                with zipfile.ZipFile(out / name) as archive:
                    assert archive.testzip() is None
                    for member in archive.infolist():
                        assert "A-PACKAGE-PRIVATE" not in member.filename
                        assert b"VCP_PACKAGE_PRIVATE_SENTINEL" not in archive.read(member)
                    config_name = next(name for name in archive.namelist()
                                       if name.endswith("/config/agent-identity.json"))
                    config = json.loads(archive.read(config_name))
                    assert config["audience"] == "customer"
        applied = json.loads(normalized.read_text(encoding="utf-8"))
        assert applied["meta"]["audience"] == "customer"
        assert applied["value_case"]["totals"]["npv"] is None
        assert applied["value_case"]["totals"]["cost_basis"]["status"] == "unavailable"
        assert not (out / "value-finops" / value.name).exists()
        outputs.append(files)
    assert outputs[0] == outputs[1], "repeated projected outgoing artefacts differ"
    assert source.read_bytes() == before
    assert value.read_bytes() == value_before
print(json.dumps({"package":candidate.name,"sha256":hashlib.sha256(candidate.read_bytes()).hexdigest(),
                  "bytes":candidate.stat().st_size,"skills":folders,
                  "repeated_package_demo_and_customer_bytes":"equal"}, indent=1))
'@
```

Expected exact equal bytes and explicit current package fingerprint, not the
old 787306-byte/SHA `99d47266...` result. Existing exact-package tests validate
installer metadata/native booleans/global staged inventory and real cap;
this additional proof validates new customer artefacts with no source fallback.
If `dist` contains stale outputs, do not delete unrelated files to obtain the
assertion: parent identifies current sanctioned package outputs and reruns
the proof with only that explicit inventory; record the discrepancy.

- [ ] **P.5 — Actual required retained receiver, all six checks:** Configure
  the supplied retained environment without reading private report files:

```powershell
$receiverFiles = 'C:\Users\urruegg\.copilot\session-state\abb9649a-dc0a-4b73-9a05-bdc993ea7335\files'
$env:FRONTIER_FACTORY_REFERENCE = Join-Path $receiverFiles 'factory111-reference-0bb2b1b'
$env:FRONTIER_FACTORY_RECEIVER_PYTHON = Join-Path $receiverFiles 'factory111-receiver-env\Scripts\python.exe'
$env:FRONTIER_FACTORY_RECEIVER_REQUIRED = '1'
python -B -m unittest tests.pipeline.test_factory_receiver -v
```

Expected six tests (five actual integration plus opt-in), zero skips/failures,
exact clean reference `0bb2b1ba13cff77ee0bc3f271baddd3f89f9165d`,
149 blobs/726850 bytes, Python 3.14.10/jsonschema 4.25.1. Preserve limits,
fingerprints, hardlink/junction/history probes and upstream consent. This is
developer receiver compatibility, not customer host acquisition/export,
Node 24/full customer-stack certification or publication permission.

- [ ] **P.6 — Freeze one clean committed final HEAD and run complete strict gates:**
  After approval and reviewed slices, parent locally commits the bounded
  generated/prose integration with normal hooks, real #87 reference and actual
  co-author attribution. Record the clean committed HEAD, generated-output
  hashes, environment and actual logs. A permanently dirty diff is not the
  final freeze. Verify cleanliness before setting CI mode:

```powershell
git diff --check
git status --porcelain
git rev-parse HEAD
```

Expected no whitespace errors, empty porcelain output and the exact new local
commit identity. No push occurs. Then set CI mode for fresh exact-version
online verification:

```powershell
$env:CI = 'true'
python tools\dev.py check --strict
python tools\dev.py dom --strict
python tools\dev.py site e2e --strict
```

Expected `ALL GATES PASSED`, no unavailable/skipped mandatory tool, no stale
docs demo/template/install JSON, fresh exact-version release evidence:
authoritatively `development` if unpublished or verified reproduction if
published. `--strict` alone does not enable online status. An old `3754` pass
is not this amended state's evidence. Preserve warnings and platform skips;
Windows privilege skips outside the required receiver are explicitly recorded,
not recast as execution. No failure/timeout waiver.

L2 currently has 76 browser tests. Shared-host eight CPU/default four-worker
execution previously exhausted the ten-variant 240-second case; unchanged
tests passed with one worker (24.6 minutes) and with native two workers.
If the exact L2 wrapper is resource-bound, retain its failed log, use its
prepared isolated site **`build\site-e2e`** and record this equivalent:

```powershell
$env:FRONTIER_SITE_DIR = (Resolve-Path 'build\site-e2e').Path
$env:BLUEPRINT_BASELINE_HTML = (Resolve-Path 'build\demo-agent-finops-preview\Frontier Company Blueprint - Template (Caldova sample).html').Path
if (-not $env:PLAYWRIGHT_BROWSERS_PATH) {
    $env:PLAYWRIGHT_BROWSERS_PATH = 'C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning-wt-87\build\playwright-browsers'
}
if (-not (Test-Path $env:PLAYWRIGHT_BROWSERS_PATH)) {
    throw 'Prepared browser store unavailable; parent must supply the existing store, not install'
}
npx --no-install playwright test --workers=1
```

Use the actual existing browser store established by the parent if different;
do not install or assume an absent local store. Keep all assertions, 60-second
default/240-second variant timeout and CI retry 1 unchanged. Record exact
command/site/environment, actual test count and failures/retries. Full 76-test
pass (or the actual larger count after approved tests) is required, not a
filtered subset or screenshots alone.

- [ ] **P.7 — Immutable release/provenance and human-only final path:**
  Parent confirms historical release manifests/assets/profiles/205 inputs/
  223 PNGs and original PRD/design hash fixture untouched; source-only FinOps
  and eight shipped skills intact. Current release lookup/reproduction uses
  existing strict tools; no latest/golden substitution or naked version bump.
  Keep proposed ADRs/policy/host-access mismatch explicit. Local-only handoff
  includes spec/plan fingerprints, clean committed source HEAD, all tests/gates,
  numerical/privacy results, generated-path inventory, package SHA and manual
  acceptance gaps. No GitHub write, push, issue, label, tag, merge or dispatch.

  Human fresh acceptance must identify **this rebuilt ZIP**: new-chat loading/
  routing of all eight skills, real save/installed-file version and hash
  equality, Identity customer outputs, D1 benefit-only and complete/zero
  behaviour, D4 questions, separate OneDrive receipt, structural/publish-bar
  rescore and outstanding safety evaluation. Keep prior 1.11.0/workaround/
  `3754`/old receiver results historical. New SHA means new host acceptance.
  Publication clearance for the live public repo remains a distinct human
  decision. Only after actual manual/host evidence and current passing CI
  does the person sign off the exact reviewed head, merge and dispatch a
  **new** matching-version/source main publication run; no agent publication
  or rerun against old `5056`, and no tag-first workflow.

- [ ] **P.8 — Final local validation commands (last):**

```powershell
python tools\dev.py docs --strict
python tools\dev.py check
```

Keep CI=true for the final `check`, and retain the prior full strict L1/L2
logs. Verify the frozen HEAD remains clean after generated-output checks.
Any edit or generated drift after these gates requires a reviewed local commit,
the affected focused checks and full final gates again on the new clean HEAD.

## 9. Stable drafting handoff and actual approval boundary

This plan contains future code/tests, not executed implementation. Only this
plan, its direct catalogue and the local SPRINT-014 traceability are edited by
the planning turn. No production, generated output, package, dependency,
protected path, raw-report read, git commit or public action was performed.
The parent reviewed the preceding full draft with supplied SHA256
`118CE0224AF9EF90795ED70E248F32B3C40F1F592862F990A70746895E256566`.
Its actual `docs --strict` run **failed** with
`six-field metadata must follow H1`. This correction moves the required
blockquote below the immediately-after-H1 metadata table and repairs the
same-scope plan defects; that old fingerprint is not the revised file's digest.
The drafting tools cannot execute validation or compute the new digest:
post-correction document validation, code-fence parsing and SHA256 calculation
remain **parent-required**, not claimed passes.

The subsequent real message reports **“the plan is approved please proceed”**
at 29 November 09:16 UTC while the first drafting turn was still running;
the first final edits followed at 09:23 UTC. It does not approve these
later-finalised or corrected contents. Parent handles actual final-plan
approval binding after reviewing the revised final contents/fingerprint.
This correction records no human final-plan approval. No
`status:ready`/`approved:*` labels or protected state is inferred.

Digest and validation handoff, read-only except existing gate outputs:

```powershell
Get-FileHash -Algorithm SHA256 'C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning-wt-87\docs\plans\2026-11-29-value-customer-privacy-plan.md'
python tools\dev.py docs --strict
python tools\dev.py check
```

Before execution the parent supplies final-plan approval binding/readiness,
current read-only version/environment/protected-state evidence and passing
validation. The previously verified human `5056` integration is not re-requested
or contradicted using stale prose. Public sharing/release/host acceptance remain
separate delivery gates. No new behavioural decision is invented or left to a
worker.
