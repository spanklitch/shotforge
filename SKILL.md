---
name: shotforge
description: Generate App Store / in-app-purchase screenshots without a Mac. Use when a user needs App Store Connect screenshots, IAP/subscription "review" screenshots, or a device-framed paywall/marketing image, OR needs to resize real device captures to exact App Store Connect pixel dimensions. Renders HTML mocks to device-sized PNGs (Playwright) and resizes/flattens captures (PIL).
---

# ShotForge

A no-Mac toolkit for producing App Store screenshots. Two scripts in this skill's folder.

## When to use
- The user needs an **IAP / subscription review screenshot** for App Store Connect (these are review-only, lenient on size — a representative HTML mock is accepted).
- The user needs **App Store listing screenshots** at an exact required size and has only raw device captures (often the wrong resolution).
- Any time you must turn a design or a capture into a correctly-sized, alpha-free PNG and there's no Mac/simulator available.

## Prerequisite
Playwright Chromium must be available: `npm install playwright` (then `npx playwright install chromium` if needed). PIL/Pillow for Python is required for `resize.py`.

## Tool 1 — render an HTML mock to a device-sized PNG
Design the screen in plain HTML/CSS (full control over copy/colors/fonts), then:
```
node render.js <input.html> <output.png> [--width W] [--height H] [--scale S]
```
Default is 390x844 @3x = 1170x2532 (iPhone 13/14/15 portrait). Match the real app's
design system (colors, fonts, layout) so the mock reads as a genuine screen.
See `examples/paywall.html` for a real example (the Mebit subscription paywall).

## Tool 2 — resize device captures to exact App Store Connect dimensions
```
python3 resize.py <preset|WxH> <input...> --out <dir>
```
Presets in `presets.json` (iphone-6.9, iphone-6.5, ipad-13, ...). It resizes with LANCZOS
and converts to RGB (drops the alpha channel ASC rejects). When source and target share
an aspect ratio (e.g. a 19.5:9 iPhone capture into a 19.5:9 slot) there's no visible
distortion; across very different aspect ratios (iPhone -> iPad) prefer a real capture.

## App Store Connect gotchas worth knowing
- The required listing screenshot size is driven by the **attached build**, not always the newest device. ASC rejects off-by-one-pixel dimensions. Check the size ASC shows for the slot.
- **IAP review screenshots** are review-only (never shown publicly), have no enforced size (640x920 works), and accept a representative mock — they do NOT need a pixel-perfect live capture.
- ASC rejects images with an **alpha channel** — `resize.py` flattens to RGB; if you upload a render directly, convert it to RGB first.
