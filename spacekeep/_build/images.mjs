// Builds every web image for /spacekeep/ from the app's "Sun" App Store campaign:
// screenshots for the guides, the landing page art, icon sizes and the 1200×630 OG image.
// Usage: node spacekeep/_build/images.mjs   (needs sharp + playwright; see README in this folder)
import {createRequire} from 'node:module';
import {fileURLToPath, pathToFileURL} from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const require = createRequire(import.meta.url);
const fallback = path.join(process.env.HOME, '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules');
const load = n => { try { return require(n); } catch { return require(path.join(fallback, n)); } };
const sharp = load('sharp');
const playwright = load('playwright');

const here = path.dirname(fileURLToPath(import.meta.url));
const out = path.resolve(here, '..', 'assets');
const APP = process.env.SPACEKEEP_APP || path.join(process.env.HOME, 'projects/SpaceKeep');
const SRC = path.join(APP, 'marketing/app-store-sun');
const icon = path.join(APP, 'SpaceKeep/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png');
for (const d of ['screens', 'art']) fs.mkdirSync(path.join(out, d), {recursive: true});

// Screenshots, used in the guides.
for (const n of ['01-hero', '02-shrink', '03-clean', '04-swipe', '05-keeper', '06-yoursay', '07-private'])
  for (const w of [360, 720]) {
    const img = sharp(path.join(SRC, 'exports/en-US/iphone-6.9', n + '.png')).resize({width: w});
    await img.clone().webp({quality: 78, effort: 6}).toFile(path.join(out, 'screens', `${n}-${w}.webp`));
    await img.clone().avif({quality: 52, effort: 5}).toFile(path.join(out, 'screens', `${n}-${w}.avif`));
  }

// Icons.
const square = size => sharp(icon).resize(size);
const rounded = size => square(size).composite([{input: Buffer.from(`<svg width="${size}" height="${size}"><rect width="${size}" height="${size}" rx="${size * .225}"/></svg>`), blend: 'dest-in'}]);
await square(180).png({palette: true}).toFile(path.join(out, 'icon-180.png'));
await rounded(64).png().toFile(path.join(out, 'icon-64.png'));
await rounded(32).png().toFile(path.join(out, 'favicon-32.png'));
await square(192).webp({quality: 88}).toFile(path.join(out, 'icon-192.webp'));

// The Shrink comparison: the original and the copy the campaign made from it.
for (const [src, name] of [['pos3', 'before'], ['pos3-after', 'after']])
  await sharp(path.join(SRC, 'assets/photos', src + '.jpg')).resize({width: 760, height: 760, fit: 'cover', position: 'bottom'}).webp({quality: 72, effort: 6}).toFile(path.join(out, 'art', name + '.webp'));

// Landing art: the slides' own artwork without headline or background, on transparency.
const cache = path.join(process.env.HOME, 'Library/Caches/ms-playwright');
const shell = fs.existsSync(cache) ? fs.readdirSync(cache).filter(n => n.startsWith('chromium_headless_shell-')).sort().reverse()[0] : null;
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const executablePath = process.env.CHROMIUM_EXECUTABLE || (shell ? path.join(cache, shell, 'chrome-headless-shell-mac-arm64/chrome-headless-shell') : chrome);
const browser = await playwright.chromium.launch({headless: true, executablePath});
const settle = p => p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });

const page = await browser.newPage({viewport: {width: 1320, height: 2868}});
async function art(slide, name, clip, width, css = '') {
  await page.goto(pathToFileURL(path.join(SRC, 'slides', slide + '.html')).href);
  await page.addStyleTag({content: `html,body,.canvas{background:transparent!important}.canvas::after,.head,.hh,.btns,.cta{display:none!important}${css}`});
  await settle(page);
  const png = await page.screenshot({type: 'png', omitBackground: true, clip});
  await sharp(png).resize({width}).webp({quality: 80, alphaQuality: 90, effort: 6}).toFile(path.join(out, 'art', name + '.webp'));
}
// Sizes in the slides are made up, so the site shows the piles without them.
await art('03-clean', 'piles', {x: 40, y: 640, width: 1240, height: 1960}, 900, '.l b{display:none}.pile[style*="top:1700px"]{top:1590px!important}');
await art('04-swipe', 'swipe', {x: 0, y: 690, width: 1320, height: 1760}, 900);
await art('05-keeper', 'keeper', {x: 40, y: 600, width: 1240, height: 2110}, 900);
await art('06-yoursay', 'yoursay', {x: 40, y: 590, width: 1240, height: 1740}, 900);

// The hero wall: photos pressing down on the free space, as on the app's Home screen.
const wall = 'fw4|dol4|lsun2|bch4:20% 50%|con4|road2|alf3|med1|pos2:80% 50%|face20:50% 30%|bch2:50% 60%|tram1:55% 70%|face06:60% 40%|dol2|med6:50% 60%|con1:45% 60%|road1:12% 60%|frd1:40% 75%|med5|pos3:60% 70%';
for (const [name, cols, rows, w, gap] of [['wall-wide', 9, '34 62 112 190 280', 2200, 7], ['wall-phone', 4, '24 44 76 128 190', 900, 6]]) {
  const h = rows.split(' ').reduce((a, b) => a + +b, 0) + gap * 4;
  await page.setViewportSize({width: w, height: h});
  const tmp = path.join(here, '.render.html');
  const base = pathToFileURL(path.join(SRC, 'slides/x.html')).href;
  fs.writeFileSync(tmp, `<base href="${base}"><style>*{box-sizing:border-box;margin:0}body{background:#fff}img{display:block;width:100%;height:100%;object-fit:cover}</style><div data-wall="${wall}" data-cols="${cols}" data-rows="${rows}" data-gap="${gap}"></div><script src="../kit.js"></script>`);
  await page.goto(pathToFileURL(tmp).href);
  await settle(page);
  await sharp(await page.screenshot({type: 'png'})).webp({quality: 74, effort: 6}).toFile(path.join(out, 'art', name + '.webp'));
  fs.unlinkSync(tmp);
}

// OG image.
await page.setViewportSize({width: 1200, height: 630});
const tmp = path.join(here, '.render.html');
fs.writeFileSync(tmp, fs.readFileSync(path.join(here, 'og.html'), 'utf8')
  .replaceAll('{{ART}}', pathToFileURL(path.join(out, 'art')).href).replaceAll('{{ICON}}', pathToFileURL(path.join(out, 'icon-192.webp')).href));
await page.goto(pathToFileURL(tmp).href);
await settle(page);
await sharp(await page.screenshot({type: 'png'})).jpeg({quality: 84, mozjpeg: true}).toFile(path.join(out, 'og.jpg'));
fs.unlinkSync(tmp);
await browser.close();
console.log('done');
