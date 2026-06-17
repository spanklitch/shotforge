#!/usr/bin/env node
// ShotForge — render an HTML mock to a device-sized PNG via headless Chromium (Playwright).
//
// Use it to produce App Store paywall / in-app-purchase "review" screenshots, or any
// device-framed marketing shot, WITHOUT a Mac, simulator, or physical device. You design
// the screen in plain HTML/CSS (full control over fonts, colors, copy) and this renders it
// at an exact device pixel size.
//
// Usage:
//   node render.js <input.html> <output.png> [--width W] [--height H] [--scale S]
//
// Defaults: 390 x 844 logical @ 3x  ->  1170 x 2532 px  (iPhone 13/14/15 portrait, 19.5:9)
//
// Examples:
//   node render.js examples/paywall.html out.png
//   node render.js mock.html out.png --width 430 --height 932 --scale 3   # 1290x2796 (6.9")

const { chromium } = require('playwright');
const path = require('path');

function arg(flag, fallback) {
  const i = process.argv.indexOf(flag);
  return i !== -1 && process.argv[i + 1] ? Number(process.argv[i + 1]) : fallback;
}

(async () => {
  const input = process.argv[2];
  const output = process.argv[3];
  if (!input || !output) {
    console.error('Usage: node render.js <input.html> <output.png> [--width W] [--height H] [--scale S]');
    process.exit(1);
  }
  const width = arg('--width', 390);
  const height = arg('--height', 844);
  const scale = arg('--scale', 3);

  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width, height },
    deviceScaleFactor: scale,
  });
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  // Headless Chromium occasionally throws a transient "Unable to capture screenshot"
  // protocol error; one retry clears it.
  try {
    await page.screenshot({ path: path.resolve(output) });
  } catch {
    await page.waitForTimeout(250);
    await page.screenshot({ path: path.resolve(output) });
  }
  await browser.close();
  console.log(`rendered ${output}  (${width * scale} x ${height * scale} px)`);
})();
