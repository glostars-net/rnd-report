#!/usr/bin/env node
// Capture product screenshots headlessly with Playwright.
//
//   node shoot.mjs shots.json
//
// shots.json:
//   {
//     "base": "http://localhost:3000" | "file:///abs/dir/",
//     "out": "figures",                      // relative to shots.json
//     "defaults": { "viewport": "desktop", "format": "jpg", "quality": 88 },
//     "shots": [{
//       "name": "home-desktop", "path": "/",
//       "viewport": [1440, 900] | "desktop" | "laptop" | "tablet" | "phone",
//       "scale": 2, "fullPage": false, "clip": null | {"x":0,"y":0,"width":800,"height":600},
//       "hide": ["selector"], "css": "extra css", "waitFor": "selector", "delay": 300,
//       "colorScheme": "light", "reducedMotion": "reduce", "animations": false,
//       "format": "jpg" | "png", "quality": 88
//     }]
//   }
// Output pixel size = viewport x scale. Presets (viewport x scale):
//   desktop 1440x900 @2, laptop 1280x800 @2, tablet 834x1112 @2, phone 390x844 @3.
// Playwright is resolved from the current project's node_modules or NODE_PATH. If it is
// missing:  npm i --prefix "${TMPDIR:-/tmp}/rnd-pw" playwright && npx --prefix "${TMPDIR:-/tmp}/rnd-pw" playwright install chromium
//           then run with NODE_PATH="${TMPDIR:-/tmp}/rnd-pw/node_modules" (never install into a client's project)

import { createRequire } from "node:module";
import { readFileSync, mkdirSync, writeFileSync } from "node:fs";
import { dirname, resolve, delimiter, join } from "node:path";
import { pathToFileURL } from "node:url";

const PRESETS = {
  desktop: { viewport: [1440, 900], scale: 2 },
  laptop: { viewport: [1280, 800], scale: 2 },
  tablet: { viewport: [834, 1112], scale: 2 },
  phone: { viewport: [390, 844], scale: 3 },
};

const NO_ANIMATION_CSS =
  "*,*::before,*::after{animation-duration:0s!important;animation-delay:0s!important;" +
  "transition-duration:0s!important;transition-delay:0s!important;scroll-behavior:auto!important;caret-color:transparent!important}";

function loadPlaywright() {
  const bases = [process.cwd(), ...(process.env.NODE_PATH ? process.env.NODE_PATH.split(delimiter) : [])];
  for (const base of bases) {
    const dir = resolve(base);
    for (const probe of [join(dir, "noop.js"), join(dir, "node_modules", "noop.js")]) {
      try {
        return createRequire(probe)("playwright");
      } catch {
        /* try the next place */
      }
    }
  }
  console.error(
    "shoot.mjs: playwright was not found in this project's node_modules or NODE_PATH.\n" +
      "Install it outside the project:  npm i --prefix \"${TMPDIR:-/tmp}/rnd-pw\" playwright && npx --prefix \"${TMPDIR:-/tmp}/rnd-pw\" playwright install chromium, then run with NODE_PATH=\"${TMPDIR:-/tmp}/rnd-pw/node_modules\"",
  );
  process.exit(2);
}

function imageSize(buf) {
  if (buf.length > 24 && buf.readUInt32BE(0) === 0x89504e47) return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
  let i = 2;
  while (i < buf.length) {
    if (buf[i] !== 0xff) { i++; continue; }
    const marker = buf[i + 1];
    if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker)) {
      return [buf.readUInt16BE(i + 7), buf.readUInt16BE(i + 5)];
    }
    i += 2 + buf.readUInt16BE(i + 2);
  }
  return [0, 0];
}

function resolveViewport(shot) {
  let { viewport, scale } = shot;
  if (typeof viewport === "string") {
    const preset = PRESETS[viewport];
    if (!preset) throw new Error(`unknown viewport preset "${viewport}" (use ${Object.keys(PRESETS).join(", ")} or [w, h])`);
    viewport = preset.viewport;
    scale = scale ?? preset.scale;
  }
  viewport = viewport ?? PRESETS.desktop.viewport;
  if (scale === undefined) scale = viewport === PRESETS.desktop.viewport ? PRESETS.desktop.scale : 1;
  return { viewport: { width: viewport[0], height: viewport[1] }, scale };
}

function targetUrl(base, path) {
  if (/^https?:\/\//.test(path) || path.startsWith("file:")) return path;
  if (base.startsWith("file:")) return new URL(path.replace(/^\/+/, "") || "index.html", base.endsWith("/") ? base : base + "/").href;
  return new URL(path, base).href;
}

async function main() {
  const configPath = process.argv[2];
  if (!configPath) {
    console.error("usage: node shoot.mjs shots.json");
    process.exit(2);
  }
  const config = JSON.parse(readFileSync(configPath, "utf8"));
  if (!config.base || !Array.isArray(config.shots) || !config.shots.length) {
    console.error('shoot.mjs: shots.json needs "base" and a non-empty "shots" array');
    process.exit(2);
  }
  const outDir = resolve(dirname(resolve(configPath)), config.out ?? "figures");
  mkdirSync(outDir, { recursive: true });

  const { chromium } = loadPlaywright();
  let browser;
  try {
    browser = await chromium.launch();
  } catch (err) {
    console.error(`shoot.mjs: could not start Chromium (${err.message.split("\n")[0]}).\nRun: npx playwright install chromium`);
    process.exit(2);
  }
  let failed = 0;
  for (const raw of config.shots) {
    const shot = { ...(config.defaults ?? {}), ...raw };
    try {
      if (!shot.name) throw new Error("a shot has no name");
      const { viewport, scale } = resolveViewport(shot);
      const context = await browser.newContext({
        viewport,
        deviceScaleFactor: scale,
        colorScheme: shot.colorScheme ?? "light",
        reducedMotion: shot.reducedMotion ?? "reduce",
        isMobile: viewport.width < 500,
        hasTouch: viewport.width < 500,
      });
      const page = await context.newPage();
      await page.goto(targetUrl(config.base, shot.path ?? "/"), { waitUntil: "load" });
      if (shot.animations !== true) await page.addStyleTag({ content: NO_ANIMATION_CSS });
      if (shot.css) await page.addStyleTag({ content: shot.css });
      if (shot.hide?.length) {
        await page.addStyleTag({ content: `${shot.hide.join(",")}{display:none!important}` });
      }
      if (shot.waitFor) await page.waitForSelector(shot.waitFor, { timeout: 15000 });
      await page.evaluate(() => document.fonts && document.fonts.ready);
      if (shot.delay) await page.waitForTimeout(shot.delay);
      const format = (shot.format ?? "jpg").toLowerCase();
      const jpeg = format === "jpg" || format === "jpeg";
      const buffer = await page.screenshot({
        type: jpeg ? "jpeg" : "png",
        ...(jpeg ? { quality: shot.quality ?? 88 } : {}),
        fullPage: Boolean(shot.fullPage),
        ...(shot.clip ? { clip: shot.clip } : {}),
        scale: "device",
      });
      const file = join(outDir, `${shot.name}.${jpeg ? "jpg" : "png"}`);
      writeFileSync(file, buffer);
      const [w, h] = imageSize(buffer);
      console.log(`${file}  ${w}x${h}  (${(buffer.length / 1024).toFixed(0)} KB)`);
      await context.close();
    } catch (err) {
      failed++;
      console.error(`shoot.mjs: ${shot.name ?? "(unnamed)"} failed: ${err.message.split("\n")[0]}`);
    }
  }
  await browser.close();
  process.exit(failed ? 1 : 0);
}

main();
