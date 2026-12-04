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
