import { after, before, test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { openBlueprint, txt } from "./helpers.mjs";

const ROOT = process.cwd();
const FIXTURE = JSON.parse(fs.readFileSync(
  path.join(ROOT, "tests/fixtures/software-factory/caldova-view.json"), "utf8"));
const temp = fs.mkdtempSync(path.join(os.tmpdir(), "frontier-sf2-dom-"));
let noReport;
let currentReport;
let historicalConflict;
let noAgents;

function clone(value) {
  return structuredClone(value);
}

function revisionTwo(packageOne) {
  const packageTwo = clone(packageOne);
  packageTwo.revision = 2;
  packageTwo.supersedes = { rp_id: packageOne.rp_id, revision: 1 };
  for (const acceptance of packageTwo.acceptance) acceptance.feature.rp_revision = 2;
  for (const workPackage of packageTwo.work_packages) {
    workPackage.subsystem.rp_revision = 2;
    for (const coverage of workPackage.coverage) coverage.acceptance.rp_revision = 2;
  }
  return packageTwo;
}

function record(packageValue, revision, status) {
  const subsystem = packageValue.subsystems[0];
  return {
    id: "service-build-r" + revision,
    rp_id: packageValue.rp_id.toLowerCase(),
    rp_revision: revision,
    subsystem_id: subsystem.id,
    subsystem_source: subsystem.source,
    subsystem_source_version: subsystem.source_version,
    wp_id: null,
    wp_source: null,
    wp_source_version: null,
    environment: "DEV",
    phase: "implementation",
    status,
    evidence: status === "completed" ? [{
      id: "build-check-r" + revision,
      type: "check-result",
      value: true,
      source: "synthetic-ci/build",
      observed_at: "2026-12-11T10:00:00Z"
    }] : [],
    source: "synthetic-engineering/board",
    source_version: "synthetic-" + revision,
    as_of: "2026-12-11T11:00:00Z"
  };
}

function project(block, withAgents = true) {
  const serial = String(project.serial++);
  const input = {
    meta: {
      customer: "Caldova Industrial AG",
      short: "Caldova",
      id: "caldova-sf2-board"
    },
    domains: [{
      id: "D1",
      name: "Service operations",
      orchestrator: withAgents ? { id: "D1-LEAD", name: "Service operations lead" } : undefined,
      agents: withAgents ? [{ id: "D1-A01", name: "Service request assistant", status: "validated" }] : [],
      discovery: {
        "Business & process": [{
          id: "Q-SF2",
          q: "Which exact package boundary is in scope?",
          category: "Business & process",
          why: "Keep the exported note attached to the workshop.",
          visibility: "internal",
          status: "open",
          src: []
        }]
      }
    }],
    software_factory: block
  };
  const source = path.join(temp, serial + "-blueprint.json");
  const normalized = path.join(temp, serial + "-normalized.json");
  fs.writeFileSync(source, JSON.stringify(input), "utf8");
  const output = path.join(temp, serial + "-blueprint.html");
  execFileSync("python", [
    "-B",
    path.join(ROOT, "plugin/skills/frontier-blueprint/scripts/build_blueprint.py"),
    "--data", source,
    "--out", output,
    "--save-normalized", normalized,
    "--report", path.join(temp, serial + "-report.json"),
    "--no-product-icons",
    "--audience", "internal"
  ], { cwd: ROOT, stdio: "pipe" });
  return {
    html: output,
    factory: JSON.parse(fs.readFileSync(normalized, "utf8")).software_factory
  };
}
project.serial = 0;

before(() => {
  const absent = clone(FIXTURE);
  absent.notes = "Released and in production; handover complete.";
  noReport = project(absent);

  const current = clone(FIXTURE);
  current.baseline = {
    schema: "frontier-capability-baseline/1.0",
    baseline_id: "caldova-service-current",
    supersedes: null,
    records: [record(current.package, 1, "completed")]
  };
  currentReport = project(current);

  const history = clone(FIXTURE);
  const previous = clone(history.package);
  history.package_set = [previous];
  history.package = revisionTwo(previous);
  history.baseline = {
    schema: "frontier-capability-baseline/1.0",
    baseline_id: "caldova-service-history",
    supersedes: null,
    records: [
      Object.assign(record(previous, 1, "blocked"), {
        environment: "TEST",
        as_of: "2026-12-10T11:00:00Z"
      }),
      record(history.package, 2, "completed")
    ]
  };
  historicalConflict = project(history);
  noAgents = project(clone(FIXTURE), false);
});

after(() => fs.rmSync(temp, { recursive: true, force: true }));

async function openFactory(projected, storage = {}) {
  return openBlueprint(projected.html, {
    storage,
    change(data) {
      data.software_factory = clone(projected.factory);
    }
  });
}

test("SF2-R1 exposes Plan for an exact valid projection with no agent cards", async () => {
    const bp = await openFactory(noAgents);
    try {
      const plan = [...bp.doc.querySelectorAll("#rail button")].find((button) => txt(button) === "Plan");
      assert.ok(plan, "Plan route is available for a valid SF2-only projection");
      await bp.go("#/plan");
      assert.ok(bp.view().querySelector("[data-sf2-board]"));
      assert.match(txt(bp.view().querySelector('[data-sf2-axis="engineering"]')), /Not yet reported/i);
      assert.equal(bp.view().querySelectorAll(".kbcell .kcard").length, 0);
      assert.deepEqual(bp.errors, []);
    } finally {
      await bp.close();
    }
});

test("SF2-R1 exposes an invalid zero-agent projection as a Plan error", async () => {
  const malformed = clone(noAgents);
  malformed.factory.board.cards[0].rp_revision = 99;
  const bp = await openFactory(malformed);
  try {
    const plan = [...bp.doc.querySelectorAll("#rail button")].find((button) => txt(button) === "Plan");
    assert.ok(plan, "Plan remains present to show invalid Software Factory data");
    await bp.go("#/plan");
    const board = bp.view().querySelector("[data-sf2-board]");
    assert.match(txt(board), /could not be drawn safely/i);
    assert.equal(bp.view().querySelectorAll(".kbcell .kcard").length, 0);
    assert.deepEqual(bp.errors, []);
  } finally {
    await bp.close();
  }
});

test("SF2-R1 rejects malformed projected identities and evidence structures", async (t) => {
    const mutations = [
      ["card handover scope", (value) => { value.board.cards[0].handover_scope = "another-scope"; }],
      ["package id", (value) => { value.package.rp_id = " "; }],
      ["package revision", (value) => { value.package.revision = 0; }],
      ["package handover scope", (value) => { value.package.handover_scope = ""; }],
      ["record source", (value) => { value.board.cards[0].engineering.records[0].source = ""; }],
      ["record source version", (value) => { value.board.cards[0].engineering.records[0].source_version = " "; }],
      ["record as-of", (value) => { value.board.cards[0].engineering.records[0].as_of = ""; }],
      ["profile environment", (value) => { value.board.cards[0].engineering.records[0].environment = "QA"; }],
      ["envisioning state", (value) => { value.board.cards[0].envisioning = "released"; }],
      ["features collection", (value) => { value.package.features = {}; }],
      ["feature object", (value) => { value.package.features = [true]; }],
      ["readiness collection", (value) => { value.package.readiness = {}; }],
      ["readiness object", (value) => { value.package.readiness = [true]; }],
      ["readiness role", (value) => { value.package.readiness = [{ id: "integration-truth", applicability: "to-confirm", role: {}, gap: "Gap", evidence: "evidence" }]; }],
      ["readiness applicability", (value) => { value.package.readiness = [{ id: "integration-truth", applicability: false, role: "Owner", gap: "Gap", evidence: "evidence" }]; }],
      ["readiness gap", (value) => { value.package.readiness = [{ id: "integration-truth", applicability: "to-confirm", role: "Owner", gap: 1, evidence: "evidence" }]; }],
      ["to-confirm readiness needs gap", (value) => { value.package.readiness = [{ id: "integration-truth", applicability: "to-confirm", role: "Owner", gap: null, evidence: "evidence" }]; }],
      ["readiness evidence", (value) => { value.package.readiness = [{ id: "integration-truth", applicability: "to-confirm", role: "Owner", gap: "Gap", evidence: [] }]; }],
      ["notes primitive", (value) => { value.notes = { note: "not text" }; }],
      ["evidence object", (value) => { value.board.cards[0].engineering.records[0].evidence = [true]; }],
      ["evidence type", (value) => { value.board.cards[0].engineering.records[0].evidence[0].type = ""; }],
      ["evidence source", (value) => { value.board.cards[0].engineering.records[0].evidence[0].source = " "; }],
      ["evidence observed-at", (value) => { value.board.cards[0].engineering.records[0].evidence[0].observed_at = 1; }],
      ["evidence observed timestamp", (value) => { value.board.cards[0].engineering.records[0].evidence[0].observed_at = "2026-02-30T10:00:00Z"; }],
      ["evidence after as-of", (value) => { value.board.cards[0].engineering.records[0].evidence[0].observed_at = "2026-12-11T11:00:00.0000001Z"; }],
      ["evidence value missing", (value) => { delete value.board.cards[0].engineering.records[0].evidence[0].value; }],
      ["evidence value object", (value) => { value.board.cards[0].engineering.records[0].evidence[0].value = {}; }],
      ["evidence value array", (value) => { value.board.cards[0].engineering.records[0].evidence[0].value = []; }],
      ["zero records optimistic status", (value) => { value.board.cards[0].engineering = { status: "completed", freshness: "not assessed", as_of: null, records: [] }; }],
      ["zero records stale as-of", (value) => { value.board.cards[0].engineering = { status: "not-yet-reported", freshness: "not assessed", as_of: "2026-12-11T11:00:00Z", records: [] }; }],
      ["single record aggregate status", (value) => { value.board.cards[0].engineering.status = "reported"; }],
      ["single record aggregate as-of", (value) => { value.board.cards[0].engineering.as_of = null; }],
      ["aggregate freshness", (value) => { value.board.cards[0].engineering.freshness = "fresh"; }],
      ["multiple records status", (value) => {
        const record = clone(value.board.cards[0].engineering.records[0]);
        record.id = "second-record";
        record.phase = "review";
        record.as_of = "2026-12-11T12:00:00Z";
        value.board.cards[0].engineering.records.push(record);
      }],
      ["multiple records as-of", (value) => {
        const record = clone(value.board.cards[0].engineering.records[0]);
        record.id = "second-record";
        record.phase = "review";
        value.board.cards[0].engineering.records.push(record);
        value.board.cards[0].engineering.status = "reported";
        value.board.cards[0].engineering.as_of = "2026-12-11T11:00:00Z";
      }]
    ];
    for (const [name, mutate] of mutations) {
      await t.test(name, async () => {
        const malformed = clone(currentReport);
        mutate(malformed.factory);
        const bp = await openFactory(malformed);
        try {
          await bp.go("#/plan");
          const board = bp.view().querySelector("[data-sf2-board]");
          assert.match(txt(board), /could not be drawn safely/i);
          assert.equal(board.querySelector('[data-sf2-axis="engineering"]'), null);
          assert.deepEqual(bp.errors, []);
        } finally {
          await bp.close();
        }
});
    }
  });

test("SF2-R1 enforces B1 completed evidence requirements", async (t) => {
  const mutations = [
    ["completed empty evidence", (record) => { record.evidence = []; }],
    ["completed build without check", (record) => { record.evidence[0].type = "source-file"; }],
    ["completed release without release and human", (record) => {
      record.phase = "release";
      record.evidence = [{
        id: "release-source", type: "source-file", value: null,
        source: "synthetic-release/source", observed_at: "2026-12-11T10:00:00Z"
      }];
    }],
    ["completed PROD without environment and human", (record) => {
      record.environment = "PROD";
      record.phase = "operate-learn";
    }]
  ];
  for (const [name, mutate] of mutations) {
    await t.test(name, async () => {
      const malformed = clone(currentReport);
      mutate(malformed.factory.board.cards[0].engineering.records[0]);
      const bp = await openFactory(malformed);
      try {
        await bp.go("#/plan");
        const board = bp.view().querySelector("[data-sf2-board]");
        assert.match(txt(board), /could not be drawn safely/i);
        assert.deepEqual(bp.errors, []);
      } finally {
        await bp.close();
      }
    });
  }
});

test("SF2-R1 accepts nullable resolved readiness gaps and finite evidence scalar values", async (t) => {
  for (const [label, applicability, gap] of [
    ["applicable resolved", "applicable", null],
    ["not applicable", "not-applicable", null]
  ]) {
    await t.test("readiness " + label, async () => {
      const valid = clone(currentReport);
      valid.factory.package.readiness = [{
        id: "integration-truth",
        applicability,
        role: "Caldova synthetic integration owner",
        gap,
        evidence: "synthetic-readiness/integration"
      }];
      const bp = await openFactory(valid);
      try {
        await bp.go("#/plan");
        assert.ok(bp.view().querySelector('[data-sf2-axis="engineering"]'));
        assert.deepEqual(bp.errors, []);
      } finally {
        await bp.close();
      }
    });
  }
  for (const value of [null, "passed", true, false, 0, 1.25]) {
    await t.test("evidence value " + String(value), async () => {
      const valid = clone(currentReport);
      valid.factory.board.cards[0].engineering.records[0].evidence[0].value = value;
      const bp = await openFactory(valid);
      try {
        await bp.go("#/plan");
        assert.ok(bp.view().querySelector('[data-sf2-axis="engineering"]'));
        assert.deepEqual(bp.errors, []);
      } finally {
        await bp.close();
      }
    });
  }
});

test("SF2-R1 accepts B1 SIT but rejects unknown custom environments", async (t) => {
  for (const [label, environment, valid] of [
    ["SIT is canonical in B1", "SIT", true],
    ["custom environment is unknown", "STAGING", false]
  ]) {
    await t.test(label, async () => {
      const projected = clone(currentReport);
      projected.factory.board.cards[0].engineering.records[0].environment = environment;
      const bp = await openFactory(projected);
      try {
        await bp.go("#/plan");
        const engineering = bp.view().querySelector('[data-sf2-axis="engineering"]');
        if (valid) {
          assert.ok(engineering);
          assert.match(txt(engineering), /SIT/);
        } else {
          assert.equal(engineering, null);
          assert.match(txt(bp.view().querySelector("[data-sf2-board]")), /could not be drawn safely/i);
        }
        assert.deepEqual(bp.errors, []);
      } finally {
        await bp.close();
      }
    });
  }
});

test("SF2-R1 renders distinct exact scopes and human/check evidence values safely", async () => {
  const scoped = clone(currentReport);
  const engineering = scoped.factory.board.cards[0].engineering;
  const first = engineering.records[0];
  first.wp_id = "WP-CAL-1";
  first.wp_source = "caldova-planning";
  first.wp_source_version = "synthetic-1";
  first.evidence.push({
    id: "human-approval",
    type: "human-decision",
    value: "approved",
    source: "synthetic-human/review",
    observed_at: "2026-12-11T10:30:00Z"
  });
  const second = clone(first);
  second.id = "service-build-subsystem-two";
  second.subsystem_id = "subsystem-operations-api";
  second.subsystem_source = "caldova-solution-design";
  second.subsystem_source_version = "synthetic-2";
  second.wp_id = null;
  second.wp_source = null;
  second.wp_source_version = null;
  second.phase = "integration";
  second.evidence = [{
    id: "integration-check",
    type: "check-result",
    value: false,
    source: "synthetic-ci/integration",
    observed_at: "2026-12-11T11:00:00Z"
  }];
  engineering.records.push(second);
  engineering.status = "reported";
  engineering.as_of = null;
  scoped.factory.package.subsystems.push({
    id: "subsystem-operations-api",
    source: "caldova-solution-design",
    source_version: "synthetic-2"
  });
  const bp = await openFactory(scoped);
  try {
    await bp.go("#/plan");
    const board = bp.view().querySelector("[data-sf2-board]");
    const records = [...board.querySelectorAll('.sf2-checks .sf2-record')];
    assert.equal(records.length, 2);
    assert.match(txt(records[0]), /subsystem-service-portal.*caldova-solution-design.*synthetic-1/i);
    assert.match(txt(records[0]), /WP-CAL-1.*caldova-planning.*synthetic-1/i);
    assert.match(txt(records[1]), /subsystem-operations-api.*caldova-solution-design.*synthetic-2/i);
    assert.doesNotMatch(txt(records[1]), /WP-CAL-1/i);
    assert.match(txt(board.querySelector('[data-sf2-evidence="human"]')), /approved/);
    assert.match(txt(records[1]), /false/);
    assert.equal(board.querySelector("img,script"), null);
    assert.deepEqual(bp.errors, []);
  } finally {
    await bp.close();
  }
});

test("SF2-R1 handed-over requires an exact projected delivery", async (t) => {
  const delivered = clone(noReport);
  delivered.factory.board.cards[0].envisioning = "handed-over";
  const exact = {
    rp_id: delivered.factory.package.rp_id,
    rp_revision: delivered.factory.package.revision,
    scope: delivered.factory.package.handover_scope,
    date: "2026-12-11T12:00:00Z",
    receiving_role: "Caldova synthetic receiving engineering lead",
    destination: "Caldova synthetic receiver",
    evidence: "synthetic-delivery/receipt-1",
    source: "caldova-delivery-record",
    source_version: "synthetic-1"
  };
  const canonical = Object.assign({}, exact);
  delivered.factory.envisioning = {
    status: "designed",
    rp_id: canonical.rp_id,
    rp_revision: canonical.rp_revision,
    scope: canonical.scope,
    date: "2026-12-11T11:30:00Z",
    evidence: "synthetic-design/review-2",
    source: "caldova-design-review",
    source_version: "synthetic-2"
  };
  delivered.factory.delivery = canonical;
  delivered.factory.board.cards[0].delivery = clone(canonical);
  for (const [name, delivery] of [
    ["missing", null],
    ["wrong revision", Object.assign({}, exact, { rp_revision: 2 })],
    ["wrong scope", Object.assign({}, exact, { scope: "other-scope" })]
  ]) {
    await t.test(name, async () => {
      const malformed = clone(delivered);
      malformed.factory.board.cards[0].delivery = delivery;
      const bp = await openFactory(malformed);
      try {
        await bp.go("#/plan");
        const board = bp.view().querySelector("[data-sf2-board]");
        assert.match(txt(board), /could not be drawn safely/i);
        assert.deepEqual(bp.errors, []);
      } finally {
        await bp.close();
      }
    });
  }
  await t.test("forged derivative delivery without canonical delivery", async () => {
    const malformed = clone(delivered);
    delete malformed.factory.delivery;
    const bp = await openFactory(malformed);
    try {
      await bp.go("#/plan");
      assert.match(txt(bp.view().querySelector("[data-sf2-board]")), /could not be drawn safely/i);
      assert.deepEqual(bp.errors, []);
    } finally {
      await bp.close();
    }
  });
  await t.test("canonical delivery invalid timestamp", async () => {
    const malformed = clone(delivered);
    malformed.factory.delivery.date = "2026-02-30T12:00:00Z";
    malformed.factory.board.cards[0].delivery.date = "2026-02-30T12:00:00Z";
    const bp = await openFactory(malformed);
    try {
      await bp.go("#/plan");
      assert.match(txt(bp.view().querySelector("[data-sf2-board]")), /could not be drawn safely/i);
      assert.deepEqual(bp.errors, []);
    } finally {
      await bp.close();
    }
  });
});

test("SF2-R1 note export and persistence leave projected states unchanged", async () => {
    const bp = await openFactory(currentReport);
    const blobs = [];
    try {
      await bp.go("#/plan");
      const before = txt(bp.view().querySelector("[data-sf2-board]"));
      await bp.go("#/agents");
      const note = bp.view().querySelector('textarea[id$="-note"]');
      assert.ok(note);
      note.value = "Workshop note only";
      note.dispatchEvent(new bp.window.Event("input", { bubbles: true }));
      bp.window.URL.createObjectURL = (blob) => { blobs.push(blob); return "blob:sf2-feedback"; };
      bp.doc.addEventListener("click", (event) => {
        if (event.target.closest("a[download]")) event.preventDefault();
      });
      await bp.go("#/discovery");
      const exportButton = [...bp.view().querySelectorAll("button")].find(
        (button) => txt(button) === "Export workshop feedback (JSON)");
      assert.ok(exportButton);
      exportButton.click();
      assert.equal(blobs.length, 1);
      const exported = JSON.parse(await blobs[0].text());
      assert.equal(exported.validations["agent:D1-LEAD"].note, "Workshop note only");
      await bp.go("#/plan");
      assert.equal(txt(bp.view().querySelector("[data-sf2-board]")), before);
      assert.match(txt(bp.view().querySelector('[data-sf2-axis="envisioning"]')), /Hypothesis/i);
      assert.match(txt(bp.view().querySelector('[data-sf2-axis="engineering"]')), /Completed/i);
      assert.deepEqual(bp.errors, []);
    } finally {
      await bp.close();
    }
});

test("SF2-R1 absent report is not populated by notes or workshop state", async () => {
  const bp = await openFactory(noReport, {
    "frontier-blueprint:caldova-frontier": JSON.stringify({
      "val|software_factory|RP-2026-001": {
        status: "released",
        note: "Legacy localStorage says production"
      }
    })
  });
  try {
    await bp.go("#/plan");
    const engineering = bp.view().querySelector('[data-sf2-axis="engineering"]');
    assert.ok(engineering, "separate engineering axis");
    assert.match(txt(engineering), /Not yet reported/i);
    assert.match(txt(engineering), /freshness: not assessed/i);
    assert.equal(engineering.querySelectorAll("input,select,textarea,button").length, 0);
    assert.doesNotMatch(txt(engineering), /released and in production/i);
    assert.doesNotMatch(txt(engineering), /Legacy localStorage/i);
    assert.deepEqual(bp.errors, []);
  } finally {
    await bp.close();
  }
});

test("SF2-R1 separates profile phases, human gates, checker findings and checks", async () => {
  const bp = await openFactory(currentReport);
  try {
    await bp.go("#/plan");
    const board = bp.view().querySelector("[data-sf2-board]");
    assert.ok(board);
    assert.deepEqual(
      [...board.querySelectorAll("[data-sf2-phase]")].map((node) => txt(node)),
      FIXTURE.profile.phases.map((phase) => phase.label));
    assert.equal(board.querySelectorAll("[data-sf2-phase].kcard,[data-sf2-phase] .agchip").length, 0,
      "phases are not agent cards or personas");
    assert.ok(board.querySelector('[data-sf2-evidence="human"]'));
    assert.ok(board.querySelector('[data-sf2-evidence="checker"]'));
    assert.ok(board.querySelector('[data-sf2-evidence="checks"]'));
    assert.equal(board.querySelectorAll('[data-sf2-evidence] input, [data-sf2-evidence] select, [data-sf2-evidence] textarea, [data-sf2-evidence] button').length, 0);
    assert.match(txt(board.querySelector('[data-sf2-evidence="checks"]')), /synthetic-engineering\/board/i);
    assert.match(txt(board.querySelector('[data-sf2-evidence="checks"]')), /2026-12-11T11:00:00Z/);
    assert.match(txt(board.querySelector('[data-sf2-evidence="checks"]')), /DEV/);
    assert.match(txt(board), /Tech Stack.*To be confirmed/i);
    assert.deepEqual(bp.errors, []);
  } finally {
    await bp.close();
  }
});

test("SF2-R1 keeps valid conflicting historical status outside exact current revision", async () => {
  const bp = await openFactory(historicalConflict);
  try {
    await bp.go("#/plan");
    const board = bp.view().querySelector("[data-sf2-board]");
    const current = board.querySelector('[data-sf2-axis="engineering"]');
    const historical = board.querySelector("[data-sf2-history]");
    assert.match(txt(current), /RP-2026-001[\s\S]*Revision 2/i);
    assert.match(txt(current), /Completed/i);
    assert.match(txt(current), /DEV/);
    assert.match(txt(historical), /Historical/i);
    assert.match(txt(historical), /Revision 1/i);
    assert.match(txt(historical), /Blocked/i);
    assert.match(txt(historical), /TEST/);
    assert.doesNotMatch(txt(current), /Revision 1|Blocked|TEST/);
    assert.deepEqual(bp.errors, []);
  } finally {
    await bp.close();
  }
});

test("SF2-R1 fails closed for revision mismatch and renders supplied notes as text", async () => {
  const malformed = clone(currentReport);
  malformed.factory.board.cards[0].rp_revision = 99;
  malformed.factory.notes = '<img src=x onerror="window.sf2Executed=true"><script>window.sf2Executed=true</script>';
  const bp = await openFactory(malformed);
  try {
    await bp.go("#/plan");
    const board = bp.view().querySelector("[data-sf2-board]");
    assert.ok(board);
    assert.match(txt(board), /could not be drawn safely/i);
    assert.equal(board.querySelector('[data-sf2-axis="engineering"]'), null);
    assert.equal(board.querySelector("img,script"), null);
    assert.equal(bp.window.sf2Executed, undefined);
    assert.deepEqual(bp.errors, []);
  } finally {
    await bp.close();
  }

  const unsafeNote = clone(noReport);
  unsafeNote.factory.notes = malformed.factory.notes;
  const safe = await openFactory(unsafeNote);
  try {
    await safe.go("#/plan");
    const board = safe.view().querySelector("[data-sf2-board]");
    assert.match(txt(board), /<img src=x onerror=/);
    assert.equal(board.querySelector("img,script"), null);
    assert.equal(safe.window.sf2Executed, undefined);
    assert.match(txt(board.querySelector('[data-sf2-axis="engineering"]')), /Not yet reported/i);
    assert.deepEqual(safe.errors, []);
  } finally {
    await safe.close();
  }
});
