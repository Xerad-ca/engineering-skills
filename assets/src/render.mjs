// Renders each assets/src/*.html to its PNG in assets/.
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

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
const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
for (const j of jobs.filter((x) => !only.length || only.some((n) => x.html.startsWith(n)))) {
  const page = await browser.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.scale });
  await page.goto("file://" + join(src, j.html), { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  // Fail loudly if the web fonts did not load.
  const fonts = await page.evaluate(() => ({
    inter: document.fonts.check("500 72px Inter"),
    mono: document.fonts.check("400 17px 'JetBrains Mono'"),
    loaded: [...document.fonts].filter((f) => f.status === "loaded").map((f) => `${f.family} ${f.weight}`),
  }));
  if (!fonts.inter || !fonts.mono || fonts.loaded.length === 0) throw new Error(`${j.html}: fonts missing ${JSON.stringify(fonts)}`);
  await page.locator("#frame").screenshot({ path: join(src, "..", j.png), omitBackground: j.transparent });
  console.log(`${j.png}  fonts: ${[...new Set(fonts.loaded)].join(", ")}`);
  await page.close();
}
await browser.close();
