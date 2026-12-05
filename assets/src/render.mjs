// Renders each assets/src/*.html to its PNG in assets/.
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const require = createRequire(import.meta.url);
const { chromium } = (() => {
  try { return require("playwright-core"); } catch { return require("playwright"); }
})();

const src = dirname(fileURLToPath(import.meta.url));
const jobs = [
  { html: "banner-light.html", png: "banner-light.png", w: 1280, h: 320, scale: 2, transparent: true },
  { html: "banner-dark.html", png: "banner-dark.png", w: 1280, h: 320, scale: 2, transparent: true },
  { html: "social-card.html", png: "social-card.png", w: 1280, h: 640, scale: 1, transparent: false },
];

const only = process.argv.slice(2); // optional: names to render, e.g. banner-dark
const todo = jobs.filter((x) => !only.length || only.some((n) => x.html.startsWith(n)));
if (!todo.length) throw new Error(`no job matches: ${only.join(" ")}`);
const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
for (const j of todo) {
  const page = await browser.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.scale });
  await page.goto(pathToFileURL(join(src, j.html)).href, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  // Fail loudly unless each family and weight loaded; fonts.check() returns true on a failed load.
  const loaded = await page.evaluate(() =>
    [...document.fonts].filter((f) => f.status === "loaded")
      .map((f) => `${f.family.replace(/["']/g, "")} ${f.weight === "normal" ? "400" : f.weight}`));
  const need = ["Inter 400", "Inter 500", "JetBrains Mono 400", "JetBrains Mono 500"];
  const missing = need.filter((n) => !loaded.includes(n));
  if (missing.length) throw new Error(`${j.html}: fonts missing: ${missing.join(", ")}; loaded: ${JSON.stringify(loaded)}`);
  await page.locator("#frame").screenshot({ path: join(src, "..", j.png), omitBackground: j.transparent });
  console.log(`${j.png}  fonts: ${[...new Set(loaded)].join(", ")}`);
  await page.close();
}
await browser.close();
