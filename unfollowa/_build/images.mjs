// Landing art for /unfollowa/: the App Store slides' own artwork, without headline or
// background. Usage: node unfollowa/_build/images.mjs   (needs sharp + playwright)
import {createRequire} from 'node:module';
import {fileURLToPath, pathToFileURL} from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
const require = createRequire(import.meta.url);
const fallback = path.join(process.env.HOME, '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules');
const load = n => { try { return require(n); } catch { return require(path.join(fallback, n)); } };
const sharp = load('sharp'), playwright = load('playwright');
const out = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../assets/art');
const SRC = path.join(process.env.UNFOLLOWA_APP || path.join(process.env.HOME, 'projects/Unfollowa'), 'marketing/app-store');
fs.mkdirSync(out, {recursive: true});
const cache = path.join(process.env.HOME, 'Library/Caches/ms-playwright');
const shell = fs.existsSync(cache) ? fs.readdirSync(cache).filter(n => n.startsWith('chromium_headless_shell-')).sort().reverse()[0] : null;
const executablePath = process.env.CHROMIUM_EXECUTABLE || (shell ? path.join(cache, shell, 'chrome-headless-shell-mac-arm64/chrome-headless-shell') : '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome');
const browser = await playwright.chromium.launch({headless: true, executablePath});
const page = await browser.newPage({viewport: {width: 1320, height: 2868}});
for (const [slide, clip, css] of [
  ['01-hero', {x: 20, y: 790, width: 1290, height: 1510}, ''],
  ['03-not-following-back', {x: 0, y: 620, width: 1320, height: 1790}, ''],
  ['04-history', {x: 0, y: 880, width: 1320, height: 1440}, '.phone,.trend{display:none!important}'],
]) {
  await page.goto(pathToFileURL(path.join(SRC, 'slides', slide + '.html')).href);
  await page.addStyleTag({content: `html,body,.canvas{background:transparent!important}.canvas::before,.canvas::after,.head{display:none!important}${css}`});
  await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
  const png = await page.screenshot({type: 'png', omitBackground: true, clip});
  await sharp(png).resize({width: 960}).webp({quality: 82, alphaQuality: 90}).toFile(path.join(out, slide + '.webp'));
}
await browser.close();
