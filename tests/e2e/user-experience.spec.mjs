import { test, expect } from "@playwright/test";
import axe from "axe-core";

const CASES = [
  ["UXR-requester", "m365-copilot", null],
  ["UXR-requester", "teams", null],
  ["UXR-requester", "react-control-plane", null],
  ["UXR-sales", "ios-native", "iphone"],
  ["UXR-sales", "ios-native", "ipad"]
];

async function choose(page, role, surface, device) {
  await page.locator("#ux-role").selectOption(role);
  await page.locator("#ux-surface").selectOption(surface);
  if (device) await page.locator("#ux-device").selectOption(device);
  await expect(page.locator("#ux-preview")).toHaveAttribute("data-surface", surface);
  // Drain coalesced resize/layout events before taking live control/geometry snapshots.
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
}

async function review(page) {
  await page.locator("#ux-action-review").click();
  await expect(page.locator("#ux-review")).toBeVisible();
  await expect(page.locator("#ux-simulated-outcome")).toHaveCount(0);
  await page.locator("#ux-request-confirmation").click();
  await expect(page.locator("#ux-confirmation")).toBeVisible();
  await expect(page.locator("#ux-confirm-action")).toBeFocused();
  await expect(page.locator("#ux-simulated-outcome")).toHaveCount(0);
}

async function capture(page, info, name) {
  const image = info.outputPath(name + ".png");
  await page.screenshot({ path: image, fullPage: true });
  await info.attach(name, { path: image, contentType: "image/png" });
}

async function captureViewport(page, info, name) {
  const image = info.outputPath(name + ".png");
  await page.screenshot({ path: image, fullPage: false });
  await info.attach(name, { path: image, contentType: "image/png" });
}

async function touchTargets(page, selector) {
  for (const control of await page.locator(selector).all()) {
    const rect = await control.boundingBox();
    expect(rect, "visible control has live geometry").not.toBeNull();
    expect(rect.height, await control.getAttribute("id")).toBeGreaterThanOrEqual(44);
    expect(rect.width, await control.getAttribute("id")).toBeGreaterThanOrEqual(44);
  }
}

async function fontStress(page, selector) {
  return page.locator(selector).evaluate(app => {
    const elements = [app, ...app.querySelectorAll("*")].filter(el => el instanceof HTMLElement);
    const sizes = elements.map(el => [el, parseFloat(getComputedStyle(el).fontSize)]);
    const previous = elements.map(el => [el, el.style.fontSize]);
    try {
      for (const [el, size] of sizes) el.style.fontSize = `${size * 2}px`;
      return {
        doubled: sizes.every(([el, size]) => Math.abs(parseFloat(getComputedStyle(el).fontSize) - size * 2) < 0.1),
        fits: document.documentElement.scrollWidth <= innerWidth + 1,
        minimum: Math.min(...sizes.map(([, size]) => size)),
        sheetFits: app.scrollWidth <= app.clientWidth + 1
      };
    } finally {
      for (const [el, value] of previous) el.style.fontSize = value;
    }
  });
}

async function boundaryContext(page, info, name, change, screenshot = false) {
  const dimensions = await page.locator(".ux-app").evaluate(app => {
    const style = getComputedStyle(app);
    const edges = ["borderLeftWidth", "borderRightWidth", "paddingLeft", "paddingRight"]
      .reduce((sum, key) => sum + parseFloat(style[key]), 0);
    return {
      borderBox: app.getBoundingClientRect().width,
      contentBox: parseFloat(style.width) - (style.boxSizing === "border-box" ? edges : 0),
      phone: app.classList.contains("ux-iphone"),
      layout: getComputedStyle(app.querySelector(".ux-planes")).display
    };
  });
  const sheet = dimensions.phone || dimensions.contentBox < 760;
  expect.soft(dimensions.layout, `${name}: content-box query has no fractional gap`).toBe(sheet ? "flex" : "grid");
  await page.locator("#ux-actions-open").press("Enter");
  await expect(page.locator("#ux-actions-open")).toHaveAttribute("aria-expanded", "true");
  const inlineCount = await page.locator("#ux-app-action-body:visible").count();
  const sheetCount = await page.locator("#ux-context-sheet:visible").count();
  expect(inlineCount + sheetCount, `${name}: exactly one reachable inline context or sheet`).toBe(1);
  expect(sheetCount, `${name}: disclosure uses the actual app content box`).toBe(sheet ? 1 : 0);
  await expect(page.locator(sheet ? "#drawer-close" : "#ux-actions-close")).toBeFocused();
  await expect(page.locator("#ux-prompt-recommendation")).toBeVisible();
  await page.locator("#ux-prompt-recommendation").click();
  const summary = await page.locator("#bp-data").evaluate(el => {
    const data = JSON.parse(el.textContent);
    return data.user_experience.scenarios.find(sc => sc.id === document.querySelector("#ux-scenario").value)
      .recommendation.summary;
  });
  await expect(page.locator("#ux-assistant-response")).toContainText(summary);
  await touchTargets(page, sheet ? "#drawer button:visible" : ".ux-app button:visible, .ux-app select:visible");
  await info.attach(`ux1130-renderer-${name}-content-box`, {
    body: JSON.stringify({ ...dimensions, sheet, inlineCount, sheetCount }), contentType: "application/json"
  });
  if (screenshot) await capture(page, info, `ux1130-renderer-${name}`);
  if (sheet) await page.keyboard.press("Escape");
  else await page.locator("#ux-actions-close").press("Enter");
  await expect(page.locator("#ux-actions-open")).toBeFocused();
  await expect(page.locator("#ux-actions-open")).toHaveAttribute("aria-expanded", "false");

  await page.locator("#ux-actions-open").click();
  const action = page.locator(change ? "#ux-action-review" : ".ux-work-review .ux-primary-action");
  if (change) await review(page);
  else {
    await action.click();
    await expect(page.locator("#ux-review")).toBeVisible();
    await expect(page.locator("#ux-request-confirmation")).toHaveCount(0);
  }
  await expect(page.locator("#ux-context-sheet")).toHaveCount(0);
  await expect(page.locator('[role="dialog"]:visible')).toHaveCount(1);
  await page.locator("#ux-cancel-action").press("Enter");
  await expect(page.locator("#ux-actions-open")).toBeFocused();
  await expect(page.locator("#ux-simulated-outcome")).toHaveCount(0);

  await page.locator("#ux-actions-open").click();
  await action.click();
  await expect(page.locator("#ux-review")).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(sheet ? page.locator("#ux-actions-open") : action).toBeFocused();
  if (!sheet) await page.locator("#ux-actions-close").click();
  await expect(page.locator("#ux-actions-open")).toBeFocused();
}

for (const width of [903, 904, 905, 906, 907]) {
  test(`CP13 content-box viewport boundary ${width}`, async ({ page }, info) => {
    await page.setViewportSize({ width, height: 900 });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    // The first app render follows a shell-free widget; no previous app frame can supply its size.
    await choose(page, "UXR-requester", "react-control-plane");
    await boundaryContext(page, info, `boundary-react-${width}`, true, width === 904 || width === 905);
  });
}

test("CP13 content-box native frame changes and resize boundary", async ({ page }, info) => {
  for (const width of [904, 906]) {
    await page.setViewportSize({ width, height: 900 });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    await choose(page, "UXR-sales", "ios-native", "iphone");
    await boundaryContext(page, info, `boundary-iphone-${width}`, false);
    await page.locator("#ux-device").selectOption("ipad");
    await boundaryContext(page, info, `boundary-ipad-${width}`, false, width === 906);
    await page.locator("#ux-device").selectOption("iphone");
    await boundaryContext(page, info, `boundary-iphone-return-${width}`, false);
  }
  await page.locator("#ux-device").selectOption("ipad");
  await page.locator("#ux-role").focus();
  await page.setViewportSize({ width: 905, height: 900 });
  await expect(page.locator("#ux-actions-open")).toBeFocused(); // Existing 100ms settled resize.
  await boundaryContext(page, info, "boundary-ipad-resize-905", false);
});

for (const content of [759.25, 759.75, 760, 760.25]) {
  test(`CP13 content-box fractional boundary ${content} with frame edges`, async ({ page }, info) => {
    await page.setViewportSize({ width: 1000, height: 900 });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    await choose(page, "UXR-requester", "react-control-plane");
    // A local CSSOM rule persists through app rerenders; exercise real fractional layout,
    // padding and borders, not a mocked width or a special viewport exception.
    await page.evaluate(width => {
      const sheet = document.querySelector("style").sheet;
      sheet.insertRule(`.ux-app.ux-workspace {
        box-sizing:content-box; width:${width}px; padding:3.5px; border-width:2px;
      }`, sheet.cssRules.length);
    }, content);
    await boundaryContext(page, info, `boundary-fractional-${content}`, true);
  });
}

for (const colorScheme of ["light", "dark"]) {
  test(`CP13 R2 pointer-only tooltip gap crossing (${colorScheme})`, async ({ page }, info) => {
    await page.emulateMedia({ colorScheme });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    await choose(page, "UXR-requester", "react-control-plane");
    await page.locator("#ux-nav-toggle").click();
    await page.locator("#ux-surface").focus();
    const trigger = page.locator('#ux-app-nav [data-scenario="UXS-buy"]');
    await trigger.scrollIntoViewIfNeeded();
    const r = await trigger.boundingBox();
    await page.mouse.move(r.x + r.width / 2, r.y + r.height / 2);
    await expect(trigger).not.toBeFocused(); // This is real hover, not a keyboard-focused tooltip.
    const tooltip = page.locator("#" + await trigger.getAttribute("aria-describedby"));
    await expect(tooltip).toBeVisible();
    const t = await tooltip.boundingBox();
    const gap = t.x - (r.x + r.width);
    expect(gap, "exercise the real nonzero placement gap").toBeGreaterThan(0);
    const y = (Math.max(r.y, t.y) + Math.min(r.y + r.height, t.y + t.height)) / 2;
    for (const fraction of [0.25, 0.5, 0.75]) {
      await page.mouse.move(r.x + r.width + gap * fraction, y, { steps: 3 });
      await expect(tooltip).toBeVisible();
      await expect(trigger).not.toBeFocused();
    }
    await page.mouse.move(t.x + t.width / 2, t.y + t.height / 2, { steps: 5 });
    await expect(tooltip).toBeVisible();
    await expect(page.locator(".ux-nav-tip:popover-open")).toHaveCount(1);
    await captureViewport(page, info, `ux1130-renderer-r2-pointer-${colorScheme}`);
    for (const fraction of [0.75, 0.5, 0.25]) {
      await page.mouse.move(r.x + r.width + gap * fraction, y, { steps: 3 });
      await expect(tooltip).toBeVisible();
    }
    await page.mouse.move(r.x + r.width / 2, r.y + r.height / 2, { steps: 4 });
    await expect(tooltip).toBeVisible();
    await page.mouse.move(r.x - 20, r.y - 20, { steps: 4 });
    await expect(tooltip).toBeHidden();
    await page.mouse.move(r.x + r.width / 2, r.y + r.height / 2, { steps: 4 });
    await expect(tooltip).toBeVisible();
    const focus = await page.evaluate(() => document.activeElement.id);
    await page.keyboard.press("Escape");
    await expect(tooltip).toBeHidden();
    expect(await page.evaluate(() => document.activeElement.id)).toBe(focus);

    // Focus and pointer occupancy are independent; blur alone cannot dismiss an occupied trigger.
    await trigger.focus();
    await expect(tooltip).toBeVisible();
    await page.locator("#ux-surface").evaluate(el => el.focus({ preventScroll: true }));
    await expect(trigger).not.toBeFocused();
    await expect(tooltip).toBeVisible();
    await page.mouse.move(r.x - 20, r.y - 20, { steps: 4 });
    await expect(tooltip).toBeHidden();
    await expect(trigger).toHaveAttribute("title", "Review a proposed buying channel");
    await expect(trigger).toHaveAttribute("aria-label", "Review a proposed buying channel");
    await expect(page.locator('[role="dialog"]:visible')).toHaveCount(0);
    await info.attach(`ux1130-renderer-r2-pointer-${colorScheme}-facts`, {
      body: JSON.stringify({ trigger: r, tooltip: t, gap, pointerOnly: true, focus, crossings: 6 }),
      contentType: "application/json"
    });
  });

  for (const prompt of ["recommendation", "evidence", "gaps"]) {
    test(`CP13 R2 inline assistant preserves main for ${prompt} (${colorScheme})`, async ({ page }, info) => {
      await page.emulateMedia({ colorScheme });
      await page.goto("/blueprint-user-experience.html#/user-experience");
      await choose(page, "UXR-requester", "react-control-plane");
      await page.locator("#ux-actions-open").click();
      const main = await page.locator("#ux-app-main").elementHandle();
      const storage = await page.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
      await main.evaluate(el => { el.scrollTop = 400; });
      expect(await main.evaluate(el => el.scrollTop), "real scrollable main starts at400").toBe(400);
      await page.locator("#ux-prompt-" + prompt).click();
      const same = await main.evaluate(el => el === document.getElementById("ux-app-main"));
      const scrollTop = await page.locator("#ux-app-main").evaluate(el => el.scrollTop);
      await info.attach(`ux1130-renderer-r2-${prompt}-${colorScheme}-pane-facts`, {
        body: JSON.stringify({ same, before: 400, scrollTop }), contentType: "application/json"
      });
      expect.soft(same, "assistant updates preserve the original main DOM node").toBe(true);
      expect(scrollTop, "prompt must not reset task/evidence scrolling").toBe(400);
      await expect(page.locator("#ux-prompt-" + prompt)).toBeFocused();
      await expect(page.locator("#ux-assistant-response")).toHaveAttribute("role", "status");
      await expect(page.locator("#ux-assistant-response")).not.toBeEmpty();
      expect(await page.evaluate(() => Object.fromEntries(Object.entries(localStorage)))).toEqual(storage);
      await captureViewport(page, info, `ux1130-renderer-r2-${prompt}-${colorScheme}`);
    });
  }

  test(`CP13 R2 compact assistant keeps modal owners (${colorScheme})`, async ({ page }, info) => {
    await page.emulateMedia({ colorScheme });
    await page.setViewportSize({ width: 320, height: 900 });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    await choose(page, "UXR-sales", "ios-native", "iphone");
    await page.locator("#ux-actions-open").click();
    const sheet = await page.locator("#ux-context-sheet").elementHandle();
    const body = await page.locator("#drawer-body").elementHandle();
    const storage = await page.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
    for (const prompt of ["recommendation", "evidence", "gaps"]) {
      await page.locator("#ux-prompt-" + prompt).click();
      expect(await sheet.evaluate(el => el === document.getElementById("ux-context-sheet"))).toBe(true);
      expect(await body.evaluate(el => el === document.getElementById("drawer-body"))).toBe(true);
      await expect(page.locator("#ux-prompt-" + prompt)).toBeFocused();
      await expect(page.locator('[role="dialog"]:visible')).toHaveCount(1);
    }
    await captureViewport(page, info, `ux1130-renderer-r2-compact-assistant-${colorScheme}`);
    await page.locator(".ux-work-review .ux-primary-action").click();
    await page.locator("#ux-review .ux-agent").click();
    await expect(page.locator("#ux-context-sheet")).toHaveCount(0);
    await expect(page.locator("#drawer-body")).toContainText("Display name");
    await expect(page.locator('[role="dialog"]:visible')).toHaveCount(1);
    await page.keyboard.press("Escape");
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    expect(await page.evaluate(() => Object.fromEntries(Object.entries(localStorage)))).toEqual(storage);
  });

  test(`CP13 full-width planes, fitting rails and presentation state (${colorScheme})`, async ({ page }, info) => {
    await page.emulateMedia({ colorScheme });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    await choose(page, "UXR-requester", "react-control-plane");
    const box = selector => page.locator(selector).boundingBox();
    const shell = await box(".ux-app");
    for (const selector of ["#ux-app-header", "#ux-app-footer"]) {
      const plane = await box(selector);
      expect(Math.abs(plane.x - shell.x)).toBeLessThanOrEqual(2);
      expect(Math.abs(plane.width - shell.width)).toBeLessThanOrEqual(2);
    }
    const left = await box("#ux-app-nav"), main = await box("#ux-app-main"), right = await box("#ux-app-actions");
    expect(left.x + left.width).toBeLessThanOrEqual(main.x + 2);
    expect(main.x + main.width).toBeLessThanOrEqual(right.x + 2);
    await expect(page.locator("main")).toHaveCount(1);
    await expect(page.locator("#ux-app-header #ux-role")).toHaveCount(1);
    await expect(page.locator("#ux-actions-open")).toHaveAttribute("aria-expanded", "false");
    await page.locator("#ux-nav-toggle").press("Enter");
    await expect(page.locator("#ux-nav-toggle")).toBeFocused();
    const rail = await box("#ux-app-nav"), toggle = await box("#ux-nav-toggle");
    expect(toggle.width).toBeLessThanOrEqual(rail.width);
    expect(toggle.height).toBeLessThanOrEqual(56);
    const destination = page.locator('#ux-app-nav [data-scenario="UXS-buy"]');
    await destination.focus();
    const tooltip = page.locator("#" + await destination.getAttribute("aria-describedby"));
    await expect(tooltip).toBeVisible();
    const tip = await tooltip.boundingBox();
    expect(tip.x).toBeGreaterThanOrEqual(0);
    expect(tip.x + tip.width).toBeLessThanOrEqual(1440);
    expect(await tooltip.evaluate(el => {
      const r = el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2));
    })).toBe(true);
    await page.keyboard.press("Escape");
    await expect(tooltip).toBeHidden();
    await expect(destination).toBeFocused();
    await page.locator("#ux-nav-toggle").focus();
    await capture(page, info, `ux1130-renderer-control-plane-compact-${colorScheme}`);
    await page.locator("#ux-actions-open").press("Enter");
    await expect(page.locator("#ux-actions-close")).toBeFocused();
    await touchTargets(page, ".ux-app button:visible, .ux-app select:visible");
    await page.locator("#ux-prompt-recommendation").click();
    await expect(page.locator("#ux-assistant-response")).toContainText("single front door");
    await capture(page, info, `ux1130-renderer-control-plane-actions-${colorScheme}`);
    await expect(page.locator("#ux-actions-open")).toHaveAttribute("aria-expanded", "true",
      { timeout: 1000 });
    await page.locator("#ux-actions-close").press("Enter");
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    await page.locator("#ux-actions-open").click();
    await review(page);
    await page.locator("#ux-confirm-action").click();
    const outcome = await page.locator("#ux-simulated-outcome").textContent();
    await page.locator("#ux-language").selectOption("de");
    await expect(page.locator("#ux-language-notice")).toContainText("Originalsprache");
    await page.locator("#ux-nav-toggle").click();
    await page.setViewportSize({ width: 1024, height: 768 });
    await expect(page.locator("#ux-simulated-outcome")).toHaveText(outcome);
    await page.locator("#ux-role").selectOption("UXR-sales");
    await page.locator("#ux-surface").selectOption("ios-native");
    await expect(page.locator("#ux-simulated-outcome")).toHaveCount(0);
    await capture(page, info, `ux1130-renderer-control-plane-role-${colorScheme}`);
  });

  test(`CP13 distinct mobile planes, 44px targets and actual font stress (${colorScheme})`, async ({ page }, info) => {
    await page.emulateMedia({ colorScheme });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    const facts = [];
    await page.setViewportSize({ width: 320, height: 900 });
    await choose(page, "UXR-sales", "ios-native", "iphone");
    const stress = await fontStress(page, ".ux-app");
    expect(stress.doubled, "every app text/control font is actually doubled").toBe(true);
    expect(stress.fits, "320px actual doubled fonts reflow without hiding overflow").toBe(true);
    expect.soft(stress.minimum, "normal app text is not made tiny to fit").toBeGreaterThanOrEqual(12.5);
    for (const [device, width, height] of [
      ["iphone", 390, 844], ["iphone", 844, 390],
      ["ipad", 768, 1024], ["ipad", 1024, 768], ["ipad", 320, 900]
    ]) {
      await page.setViewportSize({ width, height });
      await choose(page, "UXR-sales", "ios-native", device);
      await expect(page.locator(".ux-" + device)).toHaveCount(1);
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)).toBe(true);
      await touchTargets(page, ".ux-app button:visible, .ux-app select:visible");
      const main = await page.locator("#ux-app-main").boundingBox(), nav = await page.locator("#ux-app-nav").boundingBox();
      if (device === "iphone" || width <= 768) expect(main.y).toBeLessThan(nav.y);
      if (device === "ipad" && width === 1024) expect(nav.x + nav.width).toBeLessThanOrEqual(main.x + 2);
      facts.push({ device, width, height, main, nav });
      if ((device === "iphone" && width === 390) || (device === "ipad" && width === 1024))
        await capture(page, info, `ux1130-renderer-ios-native-${device}-${colorScheme}-${width}`);
    }
    await info.attach("ux1130-renderer-mobile-geometry-font-facts", {
      body: JSON.stringify({ colorScheme, facts, stress }, null, 2), contentType: "application/json"
    });
  });

  test(`CP13 compact context sheet stays reachable and replaces review without stacking (${colorScheme})`, async ({ page }, info) => {
    await page.emulateMedia({ colorScheme });
    await page.setViewportSize({ width: 320, height: 900 });
    await page.goto("/blueprint-user-experience.html#/user-experience");
    await choose(page, "UXR-requester", "react-control-plane");
    await page.locator("#ux-actions-open").click();
    await expect(page.locator("#ux-context-sheet")).toBeVisible();
    await expect(page.locator('[role="dialog"]:visible')).toHaveCount(1);
    const stress = await fontStress(page, "#drawer");
    expect(stress.doubled).toBe(true);
    expect(stress.fits).toBe(true);
    expect(stress.sheetFits).toBe(true);
    await info.attach("ux1130-renderer-sheet-font-facts", { body: JSON.stringify(stress), contentType: "application/json" });
    await touchTargets(page, "#drawer button:visible");
    await page.locator("#ux-prompt-gaps").click();
    await expect(page.locator("#ux-assistant-response")).toBeVisible();
    await page.locator("#drawer-close").focus();
    await page.keyboard.press("Shift+Tab");
    await expect(page.locator("#ux-prompt-gaps")).toBeFocused();
    await page.keyboard.press("Tab");
    await expect(page.locator("#drawer-close")).toBeFocused();
    await page.keyboard.press("Escape");
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    await expect(page.locator("#ux-actions-open")).toHaveAttribute("aria-expanded", "false");
    await page.locator("#ux-actions-open").click();
    await review(page);
    await expect(page.locator("#ux-context-sheet")).toHaveCount(0);
    await expect(page.locator('[role="dialog"]:visible')).toHaveCount(1);
    await page.locator("#ux-cancel-action").click();
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    await page.locator("#ux-actions-open").click();
    await page.locator("#drawer-close").click();
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    await page.locator("#ux-actions-open").click();
    await page.locator("#scrim").click({ position: { x: 1, y: 1 } });
    await expect(page.locator("#ux-actions-open")).toBeFocused();
    await page.locator("#ux-actions-open").click();
    await page.setViewportSize({ width: 844, height: 390 });
    await expect(page.locator("#drawer")).toHaveAttribute("aria-hidden", "true");
    await expect(page.locator("#ux-actions-open")).toBeFocused();
  });
}

for (const colorScheme of ["light", "dark"]) {
  test(`UX1 actual hosted widgets, local review and responsive concepts (${colorScheme})`, async ({ page, baseURL }, info) => {
    test.setTimeout(180_000);
    const errors = [], external = [];
    const origin = new URL(baseURL).origin;
    page.on("pageerror", (error) => errors.push(error.message));
    page.on("console", (message) => { if (message.type() === "error") errors.push(message.text()); });
    await page.route("**/*", (route) => {
      const url = new URL(route.request().url());
      if (/^https?:$/.test(url.protocol) && url.origin !== origin) {
        external.push(url.href);
        return route.abort();
      }
      return route.continue();
    });
    await page.emulateMedia({ colorScheme });
    const response = await page.goto("/blueprint-user-experience.html#/user-experience");
    const csp = response.headers()["content-security-policy"];
    expect(csp).toContain("default-src 'none'");
    expect(csp).toMatch(/script-src 'sha256-/);
    expect(csp).toContain("connect-src 'none'");
    await expect(page.locator("#ux-notice")).toContainText("Offline simulation");
    const storage = await page.evaluate(() => Object.fromEntries(Object.entries(localStorage)));

    await page.locator("#ux-surface").focus();
    await page.keyboard.press("ArrowDown");
    await page.keyboard.press("Enter");
    await expect(page.locator("#ux-surface")).toHaveValue("teams");
    await expect(page).toHaveURL(/#\/user-experience$/);
    await expect(page.locator("#ux-host-support")).toContainText("preview");
    await choose(page, "UXR-requester", "m365-copilot");
    const evidence = page.locator("#ux-evidence .ev").first();
    await evidence.click();
    await expect(page.locator("#drawer")).toHaveAttribute("aria-hidden", "false");
    await page.keyboard.press("Escape");
    await expect(evidence).toBeFocused();
    await review(page);
    await page.locator("#ux-cancel-action").click();
    await expect(page.locator("#ux-simulated-outcome")).toHaveCount(0);
    await review(page);
    await page.locator("#ux-confirm-action").press("Enter");
    await expect(page.locator("#ux-simulated-outcome")).toBeFocused();
    await expect(page.locator("#ux-simulated-outcome")).toContainText("no business change");
    await page.locator("#ux-reset").click();
    await expect(page.locator("#ux-simulated-outcome")).toHaveCount(0);

    for (const mode of ["loading", "empty", "error", "denied"]) {
      await page.locator("#ux-demo-state").selectOption(mode);
      await expect(page.locator("#ux-demo-status")).toContainText("Not an observed service state");
      await expect(page.locator("#ux-action-review")).toBeDisabled();
      if (mode === "error") {
        await page.locator("#ux-recover").click();
        await expect(page.locator("#ux-demo-state")).toBeFocused();
      } else {
        await page.locator("#ux-demo-state").selectOption("normal");
      }
    }

    await page.evaluate(axe.source);
    for (const [role, surface, device] of CASES) {
      for (const width of [1440, 320]) {
        await page.setViewportSize({ width, height: 900 });
        await choose(page, role, surface, device);
        if (surface === "teams") await expect(page.locator("#ux-preview")).toContainText("Preview");
        if (device) await expect(page.locator("#ux-preview")).toContainText("not running SwiftUI");
        if (["m365-copilot", "teams"].includes(surface)) {
          expect(await page.locator(".ux-inline-widget .ux-primary-action").count()).toBeLessThanOrEqual(2);
          await expect(page.locator(".ux-inline-widget select, .ux-inline-widget input, .ux-inline-widget nav")).toHaveCount(0);
        }
        const scan = await page.evaluate(async () => window.axe.run(document, {
          runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] }
        }));
        expect(scan.violations).toEqual([]);
        expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)).toBe(true);
        const name = `ux-${surface}-${device || "desktop"}-${colorScheme}-${width}`;
        const screenshot = info.outputPath(name + ".png");
        await page.screenshot({ path: screenshot, fullPage: true });
        await info.attach(name, { path: screenshot, contentType: "image/png" });
      }
    }

    await choose(page, "UXR-requester", "m365-copilot");
    await review(page); // Physical narrow-screen hit testing, not only DOM dispatch.
    await page.locator("#ux-cancel-action").click();
    await page.reload();
    await expect(page.locator("#ux-simulated-outcome")).toHaveCount(0);
    expect(await page.evaluate(() => Object.fromEntries(Object.entries(localStorage)))).toEqual(storage);
    expect(external).toEqual([]);
    expect(errors).toEqual([]);
  });
}
