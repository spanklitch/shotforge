# ShotForge

**Generate App Store screenshots without a Mac.** A two-script toolkit for producing
App Store Connect listing screenshots and in-app-purchase "review" screenshots when all
you have is a Linux box, an iPhone, and HTML.

Built while shipping [Mebit](https://flawedworks.com/mebit) v1.0 from a Linux-only
workflow (XcodeGen → Codemagic → TestFlight → App Store, no Mac in the loop).

## What it does

1. **`render.js`** — renders a plain HTML/CSS mock to a device-sized PNG via headless
   Chromium (Playwright). Great for **IAP / subscription review screenshots** and
   paywall/marketing shots: you control the copy and design exactly, no device needed.

2. **`resize.py`** — resizes real device captures to **exact App Store Connect pixel
   dimensions** and flattens them to RGB (ASC rejects off-by-one sizes and alpha channels).

## Install

```bash
npm install            # playwright
npx playwright install chromium
# Python: Pillow (PIL) required for resize.py  ->  pip install Pillow
```

## Usage

**Render a mock to a phone-sized PNG:**
```bash
node render.js examples/paywall.html paywall.png
# custom size (iPhone 6.9"): 430x932 @3x = 1290x2796
node render.js mock.html out.png --width 430 --height 932 --scale 3
```

**Resize device captures to an App Store size:**
```bash
python3 resize.py iphone-6.5 ~/Downloads/*.png --out ./out      # 1284x2778
python3 resize.py 2064x2752 ipad_home.png --out ./out           # explicit size
```

Presets live in `presets.json` (iphone-6.9, iphone-6.5, ipad-13, …).

## App Store Connect notes (hard-won)

- The required **listing** screenshot size is driven by the **attached build**, not always
  the newest device. ASC rejects dimensions that are even one pixel off.
- **IAP review screenshots** are review-only (never shown on the store), have no enforced
  size (640×920 works), and accept a representative mock — no pixel-perfect device capture
  needed. (`render.js` is ideal for these.)
- ASC rejects images with an **alpha channel** — `resize.py` flattens to RGB; convert any
  direct render to RGB before uploading.
- An app shows an **iPad** screenshot slot only matters if the binary's `UIDeviceFamily`
  includes iPad; an iPhone-only binary doesn't require iPad screenshots.

## Use as a Claude Code skill

This repo doubles as a Claude Code skill — `SKILL.md` carries the instructions. Symlink or
copy the folder into `~/.claude/skills/shotforge/` and Claude can drive both tools for you.

## License

MIT
