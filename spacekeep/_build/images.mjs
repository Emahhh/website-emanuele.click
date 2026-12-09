// Builds the web images for /spacekeep/ from the SpaceKeep marketing assets:
// responsive AVIF + WebP screenshots, icon sizes, favicon and the 1200×630 OG image.
// Usage: node spacekeep/_build/images.mjs   (needs sharp + playwright; see README in this folder)
import {createRequire} from 'node:module';
import {fileURLToPath, pathToFileURL} from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const require = createRequire(import.meta.url);
const fallback = path.join(process.env.HOME, '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules');
const load = n => { try { return require(n); } catch { return require(path.join(fallback, n)); } };
const sharp = load('sharp');

const here = path.dirname(fileURLToPath(import.meta.url));
const out = path.resolve(here, '..', 'assets');
const SRC = process.env.SPACEKEEP_MARKETING || path.join(process.env.HOME, 'projects/SpaceKeep/marketing/app-store');
const shots = path.join(SRC, 'exports/en-US/iphone-6.9');
const icon = path.join(SRC, 'assets/icon.png');
fs.mkdirSync(path.join(out, 'screens'), {recursive: true});

const names = ['01-hero', '02-swipe', '03-shrink', '04-best-shot', '05-review', '06-private'];
for (const n of names) {
  for (const w of [360, 720]) {
    const img = sharp(path.join(shots, n + '.png')).resize({width: w});
    await img.clone().webp({quality: 80, effort: 6}).toFile(path.join(out, 'screens', `${n}-${w}.webp`));
    await img.clone().avif({quality: 55, effort: 6}).toFile(path.join(out, 'screens', `${n}-${w}.avif`));
  }
}
await sharp(icon).resize(180).png({compressionLevel: 9, palette: true, quality: 90}).toFile(path.join(out, 'icon-180.png'));
await sharp(icon).resize(64).png({compressionLevel: 9, palette: true, quality: 90}).toFile(path.join(out, 'icon-64.png'));
await sharp(icon).resize(32).png({compressionLevel: 9, palette: true, quality: 90}).toFile(path.join(out, 'favicon-32.png'));
await sharp(icon).resize(192).webp({quality: 85}).toFile(path.join(out, 'icon-192.webp'));

// OG image: rendered from og.html with Playwright, then saved as JPEG.
const playwright = load('playwright');
const cache = path.join(process.env.HOME, 'Library/Caches/ms-playwright');
const shell = fs.existsSync(cache) ? fs.readdirSync(cache).filter(n => n.startsWith('chromium_headless_shell-')).sort().reverse()[0] : null;
const executablePath = process.env.CHROMIUM_EXECUTABLE || (shell ? path.join(cache, shell, 'chrome-headless-shell-mac-arm64/chrome-headless-shell') : undefined);
const browser = await playwright.chromium.launch({headless: true, executablePath});
const page = await browser.newPage({viewport: {width: 1200, height: 630}, deviceScaleFactor: 1});
const tpl = fs.readFileSync(path.join(here, 'og.html'), 'utf8')
  .replaceAll('{{SHOTS}}', pathToFileURL(shots).href)
  .replaceAll('{{ICON}}', pathToFileURL(icon).href);
const tmp = path.join(here, '.og-render.html');
fs.writeFileSync(tmp, tpl);
await page.goto(pathToFileURL(tmp).href);
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(300);
const png = await page.screenshot({type: 'png'});
await browser.close();
fs.unlinkSync(tmp);
await sharp(png).jpeg({quality: 86, mozjpeg: true}).toFile(path.join(out, 'og.jpg'));
console.log('done');
