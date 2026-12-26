// Save every view of a built showcase page as a PNG.
// Usage: node framework/render_views.js industries/bank/dist
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const dist = path.resolve(process.argv[2]);
  const out = path.join(dist, 'views');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1700, height: 1200 }, deviceScaleFactor: 2, colorScheme: 'light' });
  await page.goto('file://' + path.join(dist, 'index.html'), { waitUntil: 'domcontentloaded' });
  await page.addStyleTag({ content: '.sheet{max-height:none!important;overflow:visible!important}.viewer{grid-template-columns:1200px!important}.wrap{max-width:none!important}aside{display:none}' });
  const keys = await page.$$eval('#tabs a', links => links.map(a => a.dataset.k));
  for (const key of keys) {
    await page.evaluate(k => { location.hash = k; }, key);
    await page.waitForFunction(k => document.querySelector(`#tabs a[data-k="${k}"]`).getAttribute('aria-current') === 'true', key);
    const crossing = await page.$$eval('#sheet [data-crosses] > title', titles => titles.map(x => x.textContent));
    crossing.forEach(line => console.log(`note: ${key}: line crosses a box: ${line}`));
    await page.locator('#sheet svg').screenshot({ path: path.join(out, `${key}.png`) });
  }
  await browser.close();
  console.log(`${keys.length} views written to ${out}`);
})();
