// DOM tests of the agent identity page, the identity icons across views, the business value and FinOps.
import { describe, it, before, after } from "node:test";
import assert from "node:assert/strict";
import { openBlueprint, PREVIEW_HTML, acknowledgePreview, txt, wait } from "./helpers.mjs";

describe("Agent identity, business value and FinOps (Caldova demo)", () => {
  let bp;
  before(async () => { bp = await openBlueprint(); });
  after(async () => { await bp.close(); });

  it("shows the agent identity page for all 33 agents without validation errors", async () => {
    await bp.go("#/identity");
    const v = bp.view();
    assert.equal(v.querySelector(".empty"), null);
    const headings = [...v.querySelectorAll("h3.sub")].map(txt);
    for (const h of ["Naming rule", "Journey colours", "Agent family", "All names per environment", "Decisions to confirm"]) {
      assert.ok(headings.includes(h), `section ${h}`);
    }
    assert.equal(txt(v.querySelector(".rulebox code")), "<PO> <Domain> [<Scope>] [DEV | TEST]");
    assert.equal(v.querySelectorAll(".fitem").length, 33);
    assert.equal(v.querySelectorAll(".fitem img.aicon").length, 33);
    assert.equal(v.querySelectorAll("table.idt tbody tr").length, 33);
    assert.equal(v.querySelectorAll("table.idt .pill.int").length, 0, "no name too long for Microsoft 365");
    assert.match(txt(v.querySelector(".idstrip")), /33 agents.*0 errors · 0 warnings/);
  });

  it("uses the identity icons wherever agents appear", async () => {
    const counts = {};
    for (const [hash, label] of [["#/org", "org"], ["#/usecases", "usecases"], ["#/agents/D3-A05", "agents"]]) {
      await bp.go(hash);
      counts[label] = bp.view().querySelectorAll("img.aicon").length;
    }
    assert.ok(counts.org >= 29, `org model icons ${counts.org}`);
    assert.ok(counts.usecases >= 15, `use case icons ${counts.usecases}`);
    assert.ok(counts.agents >= 1, `agent canvas icons ${counts.agents}`);
    assert.ok(bp.view().querySelector(".idpanel"), "identity panel on the agent canvas");
  });

  it("shows the business value in the use cases and records an assumption verdict", async () => {
    await bp.go("#/usecases");
    const v = bp.view();
    assert.equal(v.querySelectorAll("svg.matrix g.bub").length, 16);
    assert.ok(v.querySelector(".mxlegend"), "matrix legend");
    assert.equal(v.querySelectorAll("table.asst tbody tr").length, 21);
    const box = v.querySelector("table.asst .assbox");
    box.querySelector('input[value="adjusted"]').click();
    const input = box.querySelector("input.assval");
    input.value = "12";
    input.dispatchEvent(new bp.window.Event("input", { bubbles: true }));
    await wait(20);
    const verdicts = Object.entries(bp.notes()).filter(([k]) => k.startsWith("val|ass|"));
    assert.ok(verdicts.some(([, x]) => x.status === "adjusted" && String(x.value) === "12"), "assumption verdict saved");
  });

  it("shows the FinOps page with cost per agent, purchase options and guardrails", async () => {
    const preview = await openBlueprint(PREVIEW_HTML);
    try {
      await preview.go("#/finops");
      await acknowledgePreview(preview);
      const v = preview.view();
      assert.equal(txt(v.querySelector("h2")), "FinOps · what the agents cost");
      const subs = [...v.querySelectorAll("h3.sub")].map(txt);
      for (const s of ["Cost per agent and month", "Purchase options for the credits", "Guardrails", "Cost assumptions to clarify in the workshop"]) {
        assert.ok(subs.includes(s), `section ${s}`);
      }
      assert.equal(v.querySelectorAll(".tscroll")[0].querySelectorAll("tbody tr").length, 2, "two modelled agents");
      assert.equal(v.querySelector(".empty"), null);
      assert.deepEqual(preview.errors, []);
    } finally { await preview.close(); }
  });
});

it("VCP benefit-only and nested results never recover cached cost claims", async () => {
  const bp = await openBlueprint(undefined, { change(data) {
    const u = data.domains.flatMap((d) => d.use_cases || []).find((x) => x.business_value);
    assert.ok(u);
    const base = { ...u.business_value, cost_basis: { status: "unavailable", missing: [{ reason: "cost_model_unavailable" }] },
      pv_benefits: 1200, npv: null, npv_budget: null, roi: null, build: null, cost_year: null, pv_cost: null,
      payback_months: null, break_even: null };
    u.business_value = { ...base, npv: 987654321, cost_year: 987654321, results: base };
    data.value_case.totals = { ...data.value_case.totals, ...base };
    data.value_case.cost_basis = base.cost_basis;
    data.value_case.sensitivity_metric = "pv_benefits";
    for (const a of data.value_case.assumptions) {
      a.swing_npv = null; a.swing_pv_benefits = 1200; a.sensitivity_metric = "pv_benefits";
    }
  } });
  try {
    await bp.go("#/usecases");
    const text = txt(bp.view());
    assert.match(text, /before build and run costs/i);
    assert.match(text, /Present value of benefits/);
    assert.match(text, /Effect on present value of benefits/);
    assert.match(text, /cost_model_unavailable/);
    assert.doesNotMatch(text, /987654321|988M|Ranked by their effect on the NPV/);
    const button = [...bp.view().querySelectorAll("button.agentlink")].find((x) => x.textContent.includes("UC"));
    assert.ok(button); await bp.click(button);
    assert.match(txt(bp.doc.querySelector(".ucval")), /Cost basis unavailable/i);
    assert.doesNotMatch(txt(bp.doc), /987654321|988M/);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("VCP evidenced zero costs render zero and undefined ROI without null coercion", async () => {
  const bp = await openBlueprint(undefined, { change(data) {
    const basis = { status: "complete", missing: [] };
    // The ordinary demo now carries real gaps: this positive control supplies
    // complete components and removes those gaps, not just a complete label.
    for (const u of data.domains.flatMap((d) => d.use_cases || []).filter((x) => x.business_value)) {
      u.business_value = { ...u.business_value, cost_basis: basis, agents_missing_cost: [], missing: [], inputs_needed: [],
        cost_year: 0, build: 0, pv_cost: 0, npv: 1200, npv_budget: 1200, roi: null, payback_months: 0 };
    }
    data.value_case.totals = { ...data.value_case.totals, cost_basis: basis, agents_missing_cost: [], missing: [], inputs_needed: [],
      cost_year: 0, build: 0, pv_cost: 0, npv: 1200, npv_budget: 1200, roi: null };
    data.value_case.cost_basis = basis;
    data.value_case.inputs_needed = [];
    data.value_case.sensitivity_metric = "npv";
  } });
  try {
    await bp.go("#/usecases");
    const cells = [...bp.view().querySelectorAll(".vkpi")];
    const cost = cells.find((x) => txt(x.querySelector(".kl")) === "Cost per year");
    assert.ok(cost);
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
      for (const u of data.domains.flatMap((d) => d.use_cases || []).filter((x) => x.business_value)) {
        const v = { ...u.business_value, cost_year: 0, build: 0, pv_cost: 0, npv: 123456789, npv_budget: 123456789,
          roi: 9, payback_months: 88.8, agents_missing_cost: [], missing: [], inputs_needed: [] };
        delete v.results; delete v.cost_basis; delete v.pv_benefits;
        if (mode !== "legacy-unproven") v.agents_missing_cost = ["A-COST-UNRESOLVED"];
        if (mode === "legacy-source-gap") {
          v.agents_missing_cost = []; v.missing = [{ reason: "source_cost_inputs_unresolved" }];
        }
        if (mode.startsWith("explicit")) v.cost_basis = { status: "complete", missing: [] };
        if (mode === "explicit-basis-gap") {
          v.agents_missing_cost = []; v.cost_basis.missing = [{ reason: "source_cost_inputs_unresolved" }];
        }
        const absent = { "explicit-null-build": "build", "explicit-null-run": "cost_year", "explicit-null-pv": "pv_cost" }[mode];
        if (absent) { v.agents_missing_cost = []; v[absent] = null; }
        if (mode === "legacy-unproven") delete v.finops_preview;
        u.business_value = v;
      }
      data.value_case.totals = { ...data.value_case.totals, cost_year: 0, build: 0, pv_cost: 0, npv: 123456789,
        npv_budget: 123456789, roi: 9, agents_missing_cost: [], missing: [], inputs_needed: [] };
      delete data.value_case.totals.cost_basis; delete data.value_case.totals.pv_benefits;
      delete data.value_case.cost_basis; data.value_case.inputs_needed = []; delete data.value_case.sensitivity_metric;
      if (mode === "legacy-unproven") {
        delete data.value_case.finops_preview; delete data.value_case.totals.finops_preview;
      }
    } });
    try {
      await bp.go("#/usecases"); await acknowledgePreview(bp);
      assert.doesNotMatch(txt(bp.view()), /123456789|123M|88\.8 months|Ranked by their effect on the NPV/, mode);
      const button = [...bp.view().querySelectorAll("button.agentlink")].find((x) => x.textContent.includes("UC"));
      assert.ok(button); await bp.click(button);
      const detail = bp.doc.querySelector(".ucval");
      assert.ok(detail);
      assert.doesNotMatch(txt(detail), /123456789|123M|88\.8 months/, mode);
      assert.match(txt(detail), /Cost basis (unavailable|incomplete)/i, mode);
      const pv = [...detail.querySelectorAll(".vkpi")].find((x) => txt(x.querySelector(".kl")) === "Present value of benefits");
      assert.ok(pv, mode);
      assert.doesNotMatch(txt(pv.querySelector("b")), /CHF/, mode);
      assert.deepEqual(bp.errors, [], mode);
    } finally { await bp.close(); }
  }
});

it("VCP supported legacy Preview costs retain their source-bound figures after acknowledgement", async () => {
  let selected;
  const bp = await openBlueprint(PREVIEW_HTML, { change(data) {
    const u = data.domains.flatMap((d) => d.use_cases || []).find((x) => x.business_value &&
      x.business_value.cost_year > 0 && x.business_value.finops_preview && !(x.business_value.agents_missing_cost || []).length);
    assert.ok(u, "actual Preview fixture has supported costed case");
    selected = u.id; delete u.business_value.cost_basis; delete u.business_value.pv_cost;
  } });
  try {
    await bp.go("#/usecases"); await acknowledgePreview(bp);
    const button = [...bp.view().querySelectorAll("button.agentlink")].find((x) => x.textContent.startsWith(selected + " "));
    assert.ok(button); await bp.click(button);
    const detail = bp.doc.querySelector(".ucval");
    for (const label of ["Cost per year", "NPV"]) {
      const cell = [...detail.querySelectorAll(".vkpi")].find((x) => txt(x.querySelector(".kl")) === label);
      assert.ok(cell); assert.match(txt(cell.querySelector("b")), /CHF/);
    }
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});
