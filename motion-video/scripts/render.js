// Filma uma página quadro a quadro.  PAGE=cena.html node render.js <pasta> [quadros...]
// A página define window.TOTAL (s) e window.renderFrame(t); pode definir window.READY (espera carregar) e FPS.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const out = process.argv[2] || 'frames', only = process.argv.slice(3).map(Number); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('ERRO na página:', e.message));
  await p.goto('file://' + path.resolve(process.env.PAGE || 'scene.html'));
  await p.evaluate(async () => { await document.fonts.ready; for (const f of document.fonts) try { await f.load(); } catch (e) {} });
  await p.waitForFunction(() => window.READY !== 0 && (window.READY === undefined || window.READY), null, { timeout: 180000 });
  await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))));
  const fps = await p.evaluate(() => window.FPS || 30), total = await p.evaluate(() => Math.round(window.TOTAL * (window.FPS || 30)));
  const list = only.length ? only : [...Array(total).keys()];
  for (const i of list) {
    const d = await p.evaluate(t => { renderFrame(t); return document.getElementById('c').toDataURL('image/jpeg', 0.93); }, i / fps);
    fs.writeFileSync(`${out}/f_${String(i).padStart(4, '0')}.jpg`, Buffer.from(d.split(',')[1], 'base64'));
  }
  console.log('quadros', list.length, 'de', total); await b.close();
})();
