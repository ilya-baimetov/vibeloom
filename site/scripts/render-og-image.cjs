#!/usr/bin/env node
// Render site/og-image-source.html to site/public/method/assets/og-image.png at 1200x630.
//
// Uses headless Chrome's own --screenshot with a virtual-time budget, which lets the
// Google Fonts in the source page load before capture. No dev server needed.
//
// Usage (from the repo root or site/): node site/scripts/render-og-image.cjs

const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { pathToFileURL } = require('url');

const SITE = path.resolve(__dirname, '..');
const SOURCE = path.join(SITE, 'og-image-source.html');
const OUT = path.join(SITE, 'public', 'method', 'assets', 'og-image.png');
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'og-chrome-'));

try {
  execFileSync(CHROME, [
    '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
    `--user-data-dir=${profile}`, '--window-size=1200,630', '--virtual-time-budget=8000',
    `--screenshot=${OUT}`, pathToFileURL(SOURCE).href,
  ], { stdio: ['ignore', 'ignore', 'inherit'] });
  console.log(`wrote ${path.relative(process.cwd(), OUT)}`);
} finally {
  fs.rmSync(profile, { recursive: true, force: true });
}
