const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const dir = __dirname, out = process.argv[2], pdfOnly = process.argv[3] === 'pdf';
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(dir, 'planner.html'), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(out, 'Planner-ADHD-Fokus-A4.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  if (pdfOnly) { await b.close(); return; }
  // stickers PNG
  const s = await b.newPage({ deviceScaleFactor: 4 });
  await s.goto('file://' + path.join(dir, 'stickers.html'));
  await s.evaluate(() => document.fonts.ready);
  const sd = path.join(out, 'stiker-png'); fs.mkdirSync(sd, { recursive: true });
  await s.addStyleTag({ content: '.stk{border:none!important;padding:5px!important}' });
  const els = await s.$$('.cell .stk');
  for (const e of els) { const id = await e.getAttribute('id'); await e.screenshot({ path: path.join(sd, id.replace('stk-', '') + '.png'), omitBackground: true }); }
  await b.close();
  console.log('done', els.length);
})();
