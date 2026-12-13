// Render the book's SVG artwork to PNG with the embedded fonts.
// Usage: node tools/render_art.js [name ...]   (default: all SVGs in design/svg)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..', 'design');
const fontDir = path.join(root, 'fonts');
const svgDir = path.join(root, 'svg');
const outDir = path.join(root, 'images');

// name -> [output width in px, transparent background?]
const jobs = {
  fleuron: [900, true],
  logo: [900, true],
  'chapter-head': [900, true],
  cover: [1600, false],
  map: [2400, false],
  'cover-aww': [1600, false],
  'logo-gate': [900, true],
};

const fontCss = `
@font-face{font-family:'Cinzel';font-weight:400;src:url('file://${fontDir}/Cinzel_400Regular.ttf')}
@font-face{font-family:'Cinzel';font-weight:700;src:url('file://${fontDir}/Cinzel_700Bold.ttf')}
@font-face{font-family:'Cinzel Decorative';font-weight:700;src:url('file://${fontDir}/CinzelDecorative_700Bold.ttf')}
@font-face{font-family:'EB Garamond';font-weight:400;src:url('file://${fontDir}/EBGaramond_400Regular.ttf')}
@font-face{font-family:'EB Garamond';font-style:italic;font-weight:400;src:url('file://${fontDir}/EBGaramond_400Regular_Italic.ttf')}
@font-face{font-family:'EB Garamond';font-weight:600;src:url('file://${fontDir}/EBGaramond_600SemiBold.ttf')}
html,body{margin:0;padding:0;background:transparent}
svg{display:block;width:100%;height:auto}`;

(async () => {
  const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(jobs);
  const browser = await chromium.launch();
  for (const name of names) {
    const file = path.join(svgDir, `${name}.svg`);
    if (!fs.existsSync(file)) { console.log(`skip ${name} (no svg)`); continue; }
    const [width, transparent] = jobs[name] || [1200, true];
    const svg = fs.readFileSync(file, 'utf8');
    const vb = svg.match(/viewBox="([\d.\s-]+)"/)[1].split(/\s+/).map(Number);
    const height = Math.round(width * vb[3] / vb[2]);
    const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${fontCss}</style></head><body>${svg}</body></html>`;
    const tmp = path.join(outDir, `.${name}.html`);
    fs.writeFileSync(tmp, html);
    await page.goto('file://' + tmp);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    const out = path.join(outDir, `${name}.png`);
    await page.screenshot({ path: out, omitBackground: transparent, clip: { x: 0, y: 0, width, height } });
    fs.unlinkSync(tmp);
    await page.close();
    console.log(`${name}.png ${width}x${height}`);
  }
  await browser.close();
})();
