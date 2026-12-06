import { it } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { openBlueprint, txt, wait } from "./helpers.mjs";

const HTML = process.env.BLUEPRINT_UX_HTML;
if (!HTML || !fs.existsSync(HTML)) {
  throw new Error("BLUEPRINT_UX_HTML must point to a fresh actual UX HTML built by build_with_identity.py --user-experience; core/demo HTML is not a UX fixture.");
}
const CORE = ["overview", "org", "blueprint", "journeys", "usecases", "prd", "agents", "identity",
  "architecture", "readiness", "roadmap", "plan", "attendees", "discovery", "risks", "evidence"];
function coreRoutes(bp) {
  const data = JSON.parse(bp.doc.querySelector("#bp-data").textContent), expected = [...CORE];
  if (data.ontology?.entity_types?.some((e) => e?.id)) expected.splice(9, 0, "ontology");
  return expected;
}
const routes = (bp) => [...bp.doc.querySelectorAll("#rail button")].map((n) => n.dataset.view);
const q = (bp, selector) => {
  const el = bp.doc.querySelector(selector);
  assert.ok(el, `Missing accessible UI control/content: ${selector}`);
  return el;
};
async function select(bp, id, value) {
  const el = q(bp, "#" + id);
  el.focus();
  el.value = value;
  el.dispatchEvent(new bp.window.Event("change", { bubbles: true }));
  await wait(20);
  assert.equal(bp.doc.activeElement.id, id, "selection retains focus after rerender");
}
async function open(options) {
  const bp = await openBlueprint(HTML, options);
  assert.ok(JSON.parse(bp.doc.querySelector("#bp-data").textContent).user_experience,
    "BLUEPRINT_UX_HTML must embed actual validated user_experience, not a stale core template");
  await bp.go("#/user-experience");
  return bp;
}

it("UX1 route joins Design immediately after identity; notice and dated host guidance stay visible", async () => {
  const bp = await open();
  try {
    const core = coreRoutes(bp);
    assert.deepEqual(routes(bp), [...core.slice(0, 8), "user-experience", ...core.slice(8)]);
    assert.equal(txt(q(bp, '#rail [data-view="user-experience"] span:last-child')), "User Experience");
    assert.match(txt(q(bp, "#ux-notice")), /offline simulation/i);
    assert.match(txt(q(bp, "#ux-notice")), /GA UX/);
    assert.doesNotMatch(txt(q(bp, "#ux-notice")), /Preview UX/);
    assert.match(txt(q(bp, "#ux-notice")), /not.*consent|not.*approval/i);
    assert.match(txt(bp.view()), /demo lens.*not access control/i);
    assert.match(txt(q(bp, "#ux-host-support")), /documented.*2026-12-03/i);
    assert.ok(q(bp, "#ux-host-support a").href.startsWith("https://learn.microsoft.com/"));
    assert.match(txt(q(bp, "#ux-permissions")), /not.*grant|no grant/i);
    assert.match(txt(q(bp, "#ux-permissions")), /platform-owner approval/);
    assert.match(txt(bp.view()), /UC05/);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 Copilot and Teams are compact task widgets, with host-specific expansion alongside conversation", async () => {
  const bp = await open();
  try {
    for (const [surface, title] of [["m365-copilot", /Microsoft 365 Copilot/], ["teams", /Teams.*Preview/]]) {
      await select(bp, "ux-surface", surface);
      const preview = q(bp, "#ux-preview");
      assert.equal(preview.dataset.surface, surface);
      assert.match(txt(preview), title);
      assert.ok(preview.querySelector(".ux-conversation"));
      const widget = q(bp, ".ux-inline-widget");
      assert.equal(widget.querySelectorAll(".ux-primary-action").length, 2);
      assert.equal(widget.querySelectorAll("select, input, textarea, nav, [role=tablist]").length, 0,
        "no outer selectors, global app navigation or duplicate chat input inside widget");
      assert.equal(widget.querySelectorAll("#ux-evidence, #ux-permissions, #ux-gaps").length, 0);
      await bp.click(q(bp, "#ux-expand"));
      assert.equal(q(bp, "#ux-expanded-review").parentElement, q(bp, ".ux-chat-layout"));
      assert.match(txt(q(bp, "#ux-expanded-review")), surface === "teams" ? /Teams.*Preview/ : /Copilot/);
      await bp.click(q(bp, "#ux-collapse"));
      assert.ok(!bp.doc.querySelector("#ux-expanded-review"));
      assert.equal(bp.doc.activeElement.id, "ux-expand");
      assert.match(txt(q(bp, "#ux-notice")), /offline simulation/i);
    }
    assert.match(txt(q(bp, "#ux-host-support")), /preview.*2026-12-03/i);
    assert.match(txt(q(bp, "#ux-host-support")), /no Studio-to-Teams widget support/);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 role/scenario changes show actual data, control-plane workspace and distinct native modes", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    await bp.click(q(bp, "#ux-actions-open"));
    assert.ok(bp.doc.querySelector(".ux-workspace .ux-work-queue"));
    for (const cls of [".ux-work-details", ".ux-work-evidence", ".ux-work-review"]) assert.ok(bp.doc.querySelector(cls), cls);
    assert.match(txt(q(bp, "#ux-preview")), /Fluent-aligned.*design concept/i);
    await select(bp, "ux-role", "UXR-sales");
    assert.equal(q(bp, "#ux-scenario").value, "UXS-brief");
    assert.equal(q(bp, "#ux-surface").value, "ios-native");
    assert.match(txt(q(bp, "#ux-preview")), /Inspect a meeting brief/);
    assert.doesNotMatch(txt(q(bp, "#ux-preview")), /buying channel/);
    assert.match(txt(q(bp, "#ux-gaps")), /Hypothesis.*Validate mobile demand/i);
    assert.match(txt(q(bp, "#ux-preview")), /native-style HTML simulation.*not running SwiftUI/i);
    assert.ok(bp.doc.querySelector(".ux-iphone .ux-task-nav"));
    assert.ok(!bp.doc.querySelector(".ux-ipad"));
    await select(bp, "ux-device", "ipad");
    assert.ok(bp.doc.querySelector(".ux-ipad .ux-split-view"));
    assert.ok(!bp.doc.querySelector(".ux-iphone"));
    assert.equal(q(bp, "#ux-preview").querySelectorAll("#ux-role, #ux-language").length, 2);
    assert.equal(q(bp, "#ux-preview").querySelectorAll("select").length, 2);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 shows only selected surfaces and never substitutes another role's scenario", async () => {
  const bp = await open({ change(data) {
    data.user_experience.surface_recommendations.forEach((s) => {
      if (s.surface === "teams") s.decision = "proposed";
      if (s.surface === "react-control-plane" || s.surface === "ios-native") s.decision = "declined";
    });
  } });
  try {
    assert.deepEqual([...q(bp, "#ux-surface").options].map((o) => o.value), ["m365-copilot"]);
    await select(bp, "ux-role", "UXR-sales");
    assert.match(txt(q(bp, "#ux-empty")), /no selected scenario.*this role/i);
    assert.ok(!bp.doc.querySelector("#ux-preview"));
    assert.equal(q(bp, "#ux-scenario").value, "");
    assert.equal(q(bp, "#ux-scenario").disabled, true);
    assert.equal(q(bp, "#ux-surface").value, "");
    assert.equal(q(bp, "#ux-surface").disabled, true);
    assert.doesNotMatch(txt(bp.view()), /Use a single front door/);
    await select(bp, "ux-role", "UXR-requester");
    assert.equal(q(bp, "#ux-scenario").value, "UXS-buy");
    assert.equal(q(bp, "#ux-surface").value, "m365-copilot");
  } finally { await bp.close(); }
});

it("UX1 scenario selector and work queue use stable IDs and source order, not hardcoded sample output", async () => {
  const bp = await open({ change(data) {
    const ux = data.user_experience;
    ux.roles[0].label = "Changed role label";
    const next = structuredClone(ux.scenarios[0]);
    next.id = "UXS-second"; next.title = "Second sourced task"; next.recommendation.summary = "Different recommendation";
    ux.scenarios.push(next);
    ux.surface_recommendations.push({ ...ux.surface_recommendations[2], id: "UXF-second", scenario_id: next.id });
  } });
  try {
    assert.equal(txt(q(bp, "#ux-role").selectedOptions[0]), "Changed role label");
    assert.equal(q(bp, "#ux-scenario").options.length, 2);
    await select(bp, "ux-scenario", "UXS-second");
    assert.equal(q(bp, "#ux-surface").value, "react-control-plane");
    assert.match(txt(q(bp, "#ux-preview")), /Second sourced task.*Different recommendation/);
    await bp.click(q(bp, '.ux-work-queue [data-scenario="UXS-buy"]'));
    assert.equal(q(bp, "#ux-scenario").value, "UXS-buy");
    assert.equal(bp.doc.activeElement.dataset.scenario, "UXS-buy");
  } finally { await bp.close(); }
});

it("UX1 evidence and identity reuse drawers, with plain escaped data and no imported markup", async () => {
  const unsafe = '<img src=x onerror="alert(1)"> & "quoted"';
  const bp = await open({ change(data) {
    data.user_experience.scenarios[0].recommendation.summary = unsafe;
    data.user_experience.roles[0].gaps = [unsafe];
  } });
  try {
    assert.ok(txt(q(bp, "#ux-preview")).includes(unsafe));
    assert.ok(txt(q(bp, "#ux-gaps")).includes(unsafe));
    assert.equal(bp.view().querySelectorAll('img[src="x"],[onerror],script').length, 0);
    await bp.click(q(bp, "#ux-evidence .ev"));
    assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "false");
    assert.match(txt(q(bp, "#drawer-body")), /E06/);
    await bp.click(q(bp, "#drawer-close"));
    await bp.click(q(bp, ".ux-agent"));
    assert.match(txt(q(bp, "#drawer-body")), /Display name/);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 absence on the NEW template preserves all core routes and existing workshop-note storage", async () => {
  const bp = await openBlueprint(HTML, { change(data) { delete data.user_experience; } });
  try {
    assert.deepEqual(routes(bp), coreRoutes(bp));
    for (const route of coreRoutes(bp)) {
      await bp.go("#/" + route);
      assert.ok(bp.view().children.length > 1, route);
      assert.doesNotMatch(txt(bp.view()), /This view could not be drawn/);
      assert.ok(!bp.doc.querySelector("#ux-notice"));
    }
    await bp.go("#/agents/D2-A01");
    const note = q(bp, 'textarea[id$="-note"]');
    note.value = "Existing notes still save";
    note.dispatchEvent(new bp.window.Event("input", { bubbles: true }));
    assert.ok(Object.values(bp.notes()).some((n) => n.note === note.value));
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 proposed change needs review then separate confirmation; cancel does nothing and confirm is local-only once", async () => {
  const bp = await open();
  try {
    const stored = { ...bp.window.localStorage };
    let remoteCalls = 0;
    bp.window.fetch = () => { remoteCalls++; throw new Error("Offline UX must not fetch"); };
    bp.window.XMLHttpRequest = class { constructor() { remoteCalls++; throw new Error("Offline UX must not use XHR"); } };
    assert.match(txt(q(bp, ".ux-recommendation")), /single front door/);
    await bp.click(q(bp, "#ux-evidence .ev"));
    await bp.click(q(bp, "#drawer-close"));
    const trigger = q(bp, "#ux-action-review");
    trigger.focus(); await bp.click(trigger);
    assert.match(txt(q(bp, "#ux-review")), /Prepare a simulated proposal/);
    assert.match(txt(q(bp, "#ux-review")), /explanatory only/);
    assert.ok(!bp.doc.querySelector("#ux-confirm-action"));
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    assert.match(txt(q(bp, "#ux-confirmation")), /separate confirmation/i);
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    await bp.click(q(bp, "#ux-cancel-action"));
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.equal(bp.doc.activeElement.id, "ux-action-review");
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    const confirm = q(bp, "#ux-confirm-action");
    await bp.click(confirm);
    await bp.click(confirm); // a queued second activation of the old control cannot repeat a result
    assert.equal(bp.view().querySelectorAll("#ux-simulated-outcome").length, 1);
    assert.match(txt(q(bp, "#ux-simulated-outcome")), /simulated result.*no.*(business change|service)/i);
    assert.match(txt(q(bp, "#ux-simulated-outcome")), /Review a requisition proposal/);
    assert.equal(bp.doc.activeElement.id, "ux-simulated-outcome");
    assert.equal(q(bp, "#ux-action-review").disabled, true);
    assert.equal(remoteCalls, 0);
    assert.deepEqual({ ...bp.window.localStorage }, stored, "no consent/verdict/simulation persistence");
    await bp.click(q(bp, "#ux-reset"));
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.equal(q(bp, "#ux-action-review").disabled, false);
    assert.equal(bp.doc.activeElement.id, "ux-reset");
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 synthetic demo states gate changes; error recovery only returns to the normal simulation", async () => {
  const bp = await open();
  try {
    assert.match(txt(q(bp, 'label[for="ux-demo-state"]')), /synthetic demo state/i);
    assert.equal(q(bp, "#ux-demo-state").closest(".ux-inline-widget"), null);
    assert.deepEqual([...q(bp, "#ux-demo-state").options].map((o) => o.value), ["normal", "loading", "empty", "error", "denied"]);
    for (const mode of ["loading", "empty", "denied", "error"]) {
      await select(bp, "ux-demo-state", mode);
      assert.match(txt(q(bp, "#ux-demo-status")), /synthetic.*not.*service/i);
      assert.equal(q(bp, "#ux-action-review").disabled, true);
      await bp.click(q(bp, "#ux-action-review"));
      assert.ok(!bp.doc.querySelector("#ux-review"));
      assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
      assert.equal(bp.doc.querySelectorAll("#ux-recover").length, mode === "error" ? 1 : 0);
    }
    await select(bp, "ux-demo-state", "error");
    await bp.click(q(bp, "#ux-recover"));
    assert.equal(q(bp, "#ux-demo-state").value, "normal");
    assert.equal(q(bp, "#ux-action-review").disabled, false);
    assert.equal(bp.doc.activeElement.id, "ux-demo-state");
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 reset and every lens change discard review, confirmation, expansion and outcomes including stale confirm controls", async () => {
  const bp = await open({ change(data) {
    const ux = data.user_experience, second = structuredClone(ux.scenarios[0]);
    second.id = "UXS-second"; second.title = "Second task";
    ux.scenarios.push(second);
    ux.surface_recommendations.push({ ...ux.surface_recommendations[0], id: "UXF-second", scenario_id: second.id });
  } });
  try {
    for (const [id, value] of [["ux-surface", "teams"], ["ux-scenario", "UXS-second"], ["ux-role", "UXR-sales"]]) {
      await bp.click(q(bp, "#ux-action-review"));
      await bp.click(q(bp, "#ux-request-confirmation"));
      const stale = q(bp, "#ux-confirm-action");
      // Changing an outer selector is normally blocked by the modal; this also checks stale queued handlers.
      await select(bp, id, value);
      await bp.click(stale);
      assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
      assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "true");
      assert.ok(!bp.doc.querySelector("#ux-confirm-action"));
      assert.ok(!bp.doc.querySelector("#ux-review"));
    }
    await select(bp, "ux-role", "UXR-requester");
    await bp.click(q(bp, "#ux-expand"));
    await select(bp, "ux-surface", "teams");
    assert.ok(!bp.doc.querySelector("#ux-expanded-review"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    await bp.click(q(bp, "#ux-confirm-action"));
    await select(bp, "ux-scenario", "UXS-second");
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    const stale = q(bp, "#ux-confirm-action");
    await bp.click(q(bp, "#ux-reset"));
    await bp.click(stale);
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 inspection cannot create a change; Escape, evidence close and local arrow keys preserve keyboard context", async () => {
  const bp = await open();
  try {
    const inspect = q(bp, '.ux-inline-widget .ux-primary-action');
    inspect.focus(); await bp.click(inspect);
    assert.ok(!bp.doc.querySelector("#ux-confirm-action"));
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    bp.doc.activeElement.dispatchEvent(new bp.window.KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
    await wait(20);
    assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "true");
    const evidence = q(bp, "#ux-evidence .ev");
    evidence.focus(); await bp.click(evidence);
    bp.doc.activeElement.dispatchEvent(new bp.window.KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
    await wait(20);
    // happy-dom has no layout; browser checks verify the drawer's canFocus geometry.
    assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "true");
    const selector = q(bp, "#ux-surface");
    selector.dispatchEvent(new bp.window.KeyboardEvent("keydown", { key: "ArrowRight", bubbles: true }));
    q(bp, "#ux-action-review").dispatchEvent(new bp.window.KeyboardEvent("keydown", { key: "ArrowLeft", bubbles: true }));
    assert.equal(bp.window.location.hash, "#/user-experience");
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("UX1 workspace evidence/review panes are functional, not placeholder instructions", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    await bp.click(q(bp, ".ux-work-evidence .ev"));
    assert.match(txt(q(bp, "#drawer-body")), /E06/);
    await bp.click(q(bp, "#drawer-close"));
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, ".ux-work-review #ux-action-review"));
    assert.ok(bp.doc.querySelector("#ux-review"));
    assert.equal(bp.view().querySelectorAll("#ux-evidence").length, 1, "one owned evidence panel, not duplicated content");
  } finally { await bp.close(); }
});

it("UX1 initial lens follows selected scenario source order even when roles are reordered", async () => {
  const bp = await open({ change(data) { data.user_experience.roles.reverse(); } });
  try {
    assert.equal(q(bp, "#ux-role").value, "UXR-requester");
    assert.equal(q(bp, "#ux-scenario").value, "UXS-buy");
    assert.equal(q(bp, "#ux-surface").value, "m365-copilot");
  } finally { await bp.close(); }
});

it("UX1 changing role or surface clears confirmed outcomes, and reset never persists a decision", async () => {
  const bp = await open();
  try {
    for (const [id, value] of [["ux-surface", "teams"], ["ux-role", "UXR-sales"]]) {
      await bp.click(q(bp, "#ux-action-review"));
      await bp.click(q(bp, "#ux-request-confirmation"));
      await bp.click(q(bp, "#ux-confirm-action"));
      assert.ok(bp.doc.querySelector("#ux-simulated-outcome"));
      await select(bp, id, value);
      assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
      assert.ok(!bp.doc.querySelector("#ux-confirmation"));
    }
    assert.deepEqual(bp.notes(), {});
  } finally { await bp.close(); }
});

it("CP13 shell has one role lens, compact accessible nav and untranslated content", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    assert.equal(bp.doc.querySelectorAll("#ux-role").length, 1);
    assert.ok(q(bp, "#ux-app-header").contains(q(bp, "#ux-role")));
    assert.ok(q(bp, "#ux-app-header").contains(q(bp, "#ux-language")));
    for (const id of ["ux-app-nav", "ux-app-main", "ux-app-actions", "ux-app-footer"]) q(bp, "#" + id);
    assert.equal(q(bp, "#ux-app-main").tagName, "SECTION", "logical main is not a nested landmark");
    assert.equal(bp.doc.querySelectorAll("main").length, 1);
    assert.equal(q(bp, "#ux-actions-open").getAttribute("aria-expanded"), "false");
    const authored = txt(q(bp, ".ux-recommendation"));
    await select(bp, "ux-language", "de");
    const data = JSON.parse(q(bp, "#bp-data").textContent);
    assert.ok(txt(q(bp, ".ux-recommendation")).includes(data.user_experience.scenarios[0].recommendation.summary));
    assert.match(txt(q(bp, "#ux-language-notice")), /verfasst|Originalsprache/);
    await bp.click(q(bp, "#ux-nav-toggle"));
    assert.equal(q(bp, "#ux-nav-toggle").getAttribute("aria-expanded"), "false");
    const destination = q(bp, '#ux-app-nav [data-scenario="UXS-buy"]');
    assert.ok(destination.getAttribute("aria-label"));
    assert.ok(destination.getAttribute("title"));
    assert.ok(q(bp, "#" + destination.getAttribute("aria-describedby")));
    assert.equal(bp.doc.activeElement.id, "ux-nav-toggle");
    await select(bp, "ux-language", "en");
    assert.equal(txt(q(bp, ".ux-recommendation")), authored);
    await select(bp, "ux-role", "UXR-sales");
    assert.equal(q(bp, "#ux-scenario").value, "UXS-brief");
    await select(bp, "ux-surface", "ios-native");
    assert.match(txt(q(bp, "#ux-app-main")), /Inspect a meeting brief/);
    assert.equal(bp.doc.querySelectorAll("#ux-role").length, 1);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 contextual assistant and action launchers keep protected review and reset", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    const storage = { ...bp.window.localStorage };
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-prompt-recommendation"));
    assert.match(txt(q(bp, "#ux-assistant-response")), /single front door/);
    assert.match(txt(q(bp, "#ux-assistant")), /offline/i);
    assert.match(txt(q(bp, "#ux-assistant")), /Free-form AI answers are unavailable/);
    assert.equal(q(bp, "#ux-assistant").querySelectorAll("input,textarea").length, 0);
    await bp.click(q(bp, "#ux-prompt-evidence"));
    assert.match(txt(q(bp, "#ux-assistant-response")), /E06/);
    await bp.click(q(bp, "#ux-prompt-gaps"));
    assert.match(txt(q(bp, "#ux-assistant-response")), /Confirm a work-queue need/);
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    const stale = q(bp, "#ux-confirm-action");
    await bp.click(q(bp, "#drawer-close"));
    await bp.click(stale);
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    await bp.click(q(bp, "#ux-actions-close"));
    assert.equal(q(bp, "#ux-actions-open").getAttribute("aria-expanded"), "false");
    assert.equal(bp.doc.activeElement.id, "ux-actions-open");
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-cancel-action"));
    assert.equal(bp.doc.activeElement.id, "ux-actions-open", "hidden launcher has a local focus fallback");
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    await bp.click(q(bp, "#ux-confirm-action"));
    assert.match(txt(q(bp, "#ux-simulated-outcome")), /Simulated result/);
    await select(bp, "ux-role", "UXR-sales");
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.ok(!bp.doc.querySelector("#ux-assistant-response"));
    assert.deepEqual({ ...bp.window.localStorage }, storage);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 detached native launchers and role/device changes cannot reuse a review token", async () => {
  const bp = await open({ change(data) {
    const ux = data.user_experience;
    ux.surface_recommendations.push({
      ...ux.surface_recommendations.find(s => s.surface === "ios-native"),
      id: "UXF-buy-ios", scenario_id: "UXS-buy"
    });
  } });
  try {
    await select(bp, "ux-surface", "ios-native");
    for (const [id, value] of [["ux-device", "ipad"], ["ux-role", "UXR-sales"]]) {
      await bp.click(q(bp, "#ux-actions-open"));
      const launcher = q(bp, "#ux-action-review");
      await bp.click(launcher);
      assert.equal(bp.doc.querySelectorAll("#ux-context-sheet").length, 0, "context closes before protected review");
      await bp.click(q(bp, "#ux-request-confirmation"));
      const stale = q(bp, "#ux-confirm-action");
      await select(bp, id, value);
      await bp.click(stale);
      await bp.click(launcher);
      assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
      assert.ok(!bp.doc.querySelector("#ux-review"));
      assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "true");
    }
    await select(bp, "ux-surface", "ios-native");
    assert.match(txt(q(bp, "#ux-app-main")), /Inspect a meeting brief/);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 authored titles and local prompt content stay literal, with no imported markup", async () => {
  const unsafe = '<img src=x onerror="alert(1)"> & "quoted"';
  const bp = await open({ change(data) {
    const ux = data.user_experience;
    ux.meta.title = unsafe;
    ux.roles[0].label = unsafe;
    ux.scenarios[0].title = unsafe;
    ux.scenarios[0].recommendation.why = unsafe;
    ux.roles[0].gaps = [unsafe];
  } });
  try {
    await select(bp, "ux-surface", "react-control-plane");
    assert.ok(txt(q(bp, "#ux-app-header")).includes(unsafe));
    const destination = q(bp, "#ux-app-nav [data-scenario]");
    assert.equal(destination.getAttribute("title"), unsafe);
    assert.equal(destination.getAttribute("aria-label"), unsafe);
    await bp.click(q(bp, "#ux-actions-open"));
    for (const prompt of ["recommendation", "gaps"]) {
      await bp.click(q(bp, "#ux-prompt-" + prompt));
      assert.ok(txt(q(bp, "#ux-assistant-response")).includes(unsafe));
    }
    const hidden = q(bp, "#ux-action-review"), prompt = q(bp, "#ux-prompt-recommendation");
    await bp.click(q(bp, "#ux-actions-close"));
    await bp.click(hidden);
    await bp.click(prompt);
    assert.ok(!bp.doc.querySelector("#ux-review"));
    assert.ok(!bp.doc.querySelector("#ux-assistant-response"));
    assert.equal(bp.view().querySelectorAll('img[src="x"],[onerror],script').length, 0);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 presentation changes preserve completed simulation but resize cancels pending review", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    const stale = q(bp, "#ux-confirm-action");
    bp.window.innerWidth = 900;
    bp.window.dispatchEvent(new bp.window.Event("resize"));
    await bp.click(stale);
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"),
      "a confirmation cannot race a pending adaptive layout cancellation");
    await wait(150);
    await bp.click(stale);
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "true");
    assert.match(txt(q(bp, "#ux-app-footer")), /cancelled/i);
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-action-review"));
    await bp.click(q(bp, "#ux-request-confirmation"));
    await bp.click(q(bp, "#ux-confirm-action"));
    const outcome = txt(q(bp, "#ux-simulated-outcome"));
    await select(bp, "ux-language", "de");
    await bp.click(q(bp, "#ux-nav-toggle"));
    bp.window.innerWidth = 800;
    bp.window.dispatchEvent(new bp.window.Event("resize"));
    await wait(150);
    assert.equal(txt(q(bp, "#ux-simulated-outcome")), outcome);
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-actions-close"));
    assert.equal(txt(q(bp, "#ux-simulated-outcome")), outcome);
    await bp.click(q(bp, "#ux-reset"));
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 detached cancellation cannot dismiss a replacement evidence drawer", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    await bp.click(q(bp, "#ux-actions-open"));
    await bp.click(q(bp, "#ux-action-review"));
    const cancel = q(bp, "#ux-cancel-action");
    await bp.click(q(bp, "#ux-review .ev"));
    assert.equal(cancel.isConnected, false);
    assert.match(txt(q(bp, "#drawer-body")), /E06/);
    await bp.click(cancel);
    assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "false",
      "detached cancel must not dismiss the currently owned evidence drawer");
    assert.ok(!bp.doc.querySelector("#ux-simulated-outcome"));
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 inline assistant prompts replace only the assistant and retain pane owners", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-surface", "react-control-plane");
    await bp.click(q(bp, "#ux-actions-open"));
    const main = q(bp, "#ux-app-main"), header = q(bp, "#ux-app-header"), nav = q(bp, "#ux-app-nav");
    const storage = { ...bp.window.localStorage };
    for (const prompt of ["recommendation", "evidence", "gaps"]) {
      const assistant = q(bp, "#ux-assistant");
      await bp.click(q(bp, "#ux-prompt-" + prompt));
      assert.ok(q(bp, "#ux-app-main") === main, "prompt must not replace the task/evidence pane");
      assert.ok(q(bp, "#ux-app-header") === header);
      assert.ok(q(bp, "#ux-app-nav") === nav);
      assert.notEqual(q(bp, "#ux-assistant"), assistant);
      assert.equal(bp.doc.activeElement.id, "ux-prompt-" + prompt);
      assert.equal(q(bp, "#ux-assistant-response").getAttribute("role"), "status");
    }
    assert.deepEqual({ ...bp.window.localStorage }, storage);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});

it("CP13 compact assistant keeps its sheet owner and cannot reopen a replacement drawer", async () => {
  const bp = await open();
  try {
    await select(bp, "ux-role", "UXR-sales");
    await select(bp, "ux-surface", "ios-native");
    await bp.click(q(bp, "#ux-actions-open"));
    const sheet = q(bp, "#ux-context-sheet"), body = q(bp, "#drawer-body");
    const storage = { ...bp.window.localStorage };
    for (const prompt of ["recommendation", "evidence", "gaps"]) {
      await bp.click(q(bp, "#ux-prompt-" + prompt));
      assert.ok(q(bp, "#ux-context-sheet") === sheet, "prompt must not reopen/rebuild the context sheet");
      assert.ok(q(bp, "#drawer-body") === body);
      assert.equal(bp.doc.activeElement.id, "ux-prompt-" + prompt);
    }
    const stale = q(bp, "#ux-prompt-recommendation");
    await bp.click(q(bp, ".ux-work-review .ux-primary-action"));
    await bp.click(q(bp, "#ux-review .ux-agent"));
    const replacement = body.firstElementChild;
    await bp.click(stale);
    assert.equal(body.firstElementChild, replacement);
    assert.equal(bp.doc.querySelector("#ux-context-sheet"), null);
    assert.equal(q(bp, "#drawer").getAttribute("aria-hidden"), "false");
    assert.deepEqual({ ...bp.window.localStorage }, storage);
    assert.deepEqual(bp.errors, []);
  } finally { await bp.close(); }
});
