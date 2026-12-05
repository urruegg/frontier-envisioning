// Actual repository reference assets, never a synthetic ROOT or header-only PNG.
import { test, expect } from "@playwright/test";
import { readFile } from "node:fs/promises";
import { createHash } from "node:crypto";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const sha = bytes => createHash("sha256").update(bytes).digest("hex");

test("nine actual skill references decode with distinct pixels and matching silhouettes", async ({ page }, info) => {
  const manifest = JSON.parse(await readFile(path.join(ROOT, "docs/brandkit/manifest.json"), "utf8"));
  expect(manifest.schema).toBe("frontier-skill-brandkit/1.0");
  expect(manifest.skills).toHaveLength(9);
  const requests = [];
  await page.route("**/*", route => {
    requests.push(route.request().url());
    return route.abort();
  });
  await page.setContent('<main aria-label="Skill reference"><h1>Nine skill reference illustrations</h1></main>');
  const pngPixelHashes = new Set();
  for (const skill of manifest.skills) {
    const decoded = {};
    for (const kind of ["svg", "png"]) {
      const asset = skill[kind];
      expect(asset.path).toBe(`assets/${skill.name}.${kind}`);
      const bytes = await readFile(path.join(ROOT, "docs/brandkit", asset.path));
      expect(bytes.length).toBe(asset.bytes);
      expect(sha(bytes)).toBe(asset.sha256);
      const uri = `data:image/${kind === "svg" ? "svg+xml" : "png"};base64,${bytes.toString("base64")}`;
      const pixels = await page.evaluate(async ({ uri, label }) => {
        const image = new Image();
        image.alt = label;
        image.src = uri;
        await image.decode();
        const canvas = document.createElement("canvas");
        canvas.width = canvas.height = 192;
        const ctx = canvas.getContext("2d");
        ctx.drawImage(image, 0, 0, 192, 192);
        const rgba = Array.from(ctx.getImageData(0, 0, 192, 192).data);
        const figure = document.createElement("figure");
        const caption = document.createElement("figcaption");
        caption.textContent = label;
        figure.append(image, caption);
        document.querySelector("main").append(figure);
        return { width: image.naturalWidth, height: image.naturalHeight, rgba };
      }, { uri, label: `${skill.name} ${kind.toUpperCase()} reference illustration` });
      expect([pixels.width, pixels.height]).toEqual([192, 192]);
      expect(pixels.rgba).toHaveLength(192 * 192 * 4);
      const dark = [];
      for (let i = 0; i < pixels.rgba.length; i += 4) {
        if (pixels.rgba[i] < 128 && pixels.rgba[i + 3] === 255) dark.push(i / 4);
      }
      expect(dark.length).toBeGreaterThan(50);
      expect(dark.length).toBeLessThan(192 * 192 / 2);
      decoded[kind] = new Set(dark);
      if (kind === "png") pngPixelHashes.add(sha(Buffer.from(pixels.rgba)));
    }
    const union = new Set([...decoded.svg, ...decoded.png]);
    const intersection = [...decoded.svg].filter(pixel => decoded.png.has(pixel));
    expect(intersection.length / union.size).toBeGreaterThan(0.9);
  }
  expect(pngPixelHashes.size).toBe(9);
  expect(requests).toEqual([]);
  await expect(page.getByRole("main", { name: "Skill reference" }).getByRole("img")).toHaveCount(18);
  await page.screenshot({ path: info.outputPath("nine-skill-reference.png"), fullPage: true });
});
