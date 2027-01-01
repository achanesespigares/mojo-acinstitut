// web.cjs · recorre la web inglesa entera a dos anchos: abre cada página, lleva cada visualizador hasta el final, pulsa sus botones
// y las rutas, y busca errores, desbordes y español en pantalla. Con la web servida en /en (python3 -m http.server 8123, desde una
// carpeta en la que en/ sea _build/html):
//     node en/comprobaciones/web.cjs [http://localhost:8123/en]
// Al final mira la cabecera, de 320 a 1440 px de 5 en 5. Lo que se lee en los visualizadores, entero, lo guarda narra.cjs.
const { chromium } = require('playwright');
const fs = require('fs');
const S = __dirname, BASE = process.argv.slice(2).find(a => a.startsWith('http')) || 'http://localhost:8123/en';
const ES = /\b(el|la|los|las|una|unos|que|para|con|por|está|este|esta|más|como|cuando|línea|fila|paso|pasos|vuelta|siguiente|todavía|nuevo|cambia|valor|también|del|se|su|sus|función|programa|página|montón|pantalla|aviso|sin)\b/gi;
(async () => {
  const b = await chromium.launch();
  let mal = 0;
  for (const ancho of [1280, 390]) {
    const ctx = await b.newContext({ viewport: { width: ancho, height: 900 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    const errores = [];
    p.on('pageerror', e => errores.push('pageerror: ' + e.message.slice(0, 160)));
    p.on('console', m => { if (m.type() === 'error') errores.push('console: ' + m.text().slice(0, 160)); });
    p.on('response', r => { if (r.status() >= 400 && r.url().includes('localhost')) errores.push(r.status() + ' ' + r.url()); });
    const paginas = ['', ...fs.readdirSync(S + '/../chapters').filter(f => f.endsWith('.md')).sort().map(f => 'chapters/' + f.replace(/^\d+-|\.md$/g, ''))];
    let visores = 0, pasos = 0;
    for (const u of paginas) {
      errores.length = 0;
      await p.goto(BASE + '/' + u, { waitUntil: 'load' });
      await p.waitForTimeout(1200);
      const r = await p.evaluate(async () => {
        const cajas = []; const rec = r => r.querySelectorAll('*').forEach(e => { if (e.shadowRoot) { cajas.push(e.shadowRoot); rec(e.shadowRoot); } }); rec(document);
        const out = { n: 0, pasos: 0, pestanas: 0, falla: [], t: new Set(), vacios: 0 };
        for (const c of cajas) {
          const coge = () => [...c.querySelectorAll('*')].forEach(e => { if (e.tagName !== 'STYLE' && (!e.children.length || e.childNodes.length > e.children.length)) (e.innerText || '').split('\n').forEach(l => l.trim() && out.t.add(l.trim())); });
          const texto = c.textContent.trim();
          if (texto.length < 40) { out.vacios++; continue; }
          out.n++;
          const anda = () => {                                   // hasta el final, con el botón «Step»
            coge();
            const sig = () => c.querySelector('.prim[class*=-sigue]');
            let k = 0;
            if (sig()) { while (!sig().disabled && k < 2100) { sig().click(); k++; coge(); } if (!sig().disabled) out.falla.push('un visor no llega al final'); }
            out.pasos += k;
            if ([...c.querySelectorAll('div')].some(x => x.scrollWidth > x.clientWidth + 1 && x.clientWidth && getComputedStyle(x).overflowX === 'visible' && x.getBoundingClientRect().left + x.scrollWidth > innerWidth)) out.falla.push('un visor se sale de su caja: ' + c.querySelector('[class$=-tit]')?.textContent);
          };
          anda();
          for (const s of ['[data-o]', '.rt-sw button', '.bu-prueba button'])    // al pulsar, algunos se vuelven a dibujar: se busca cada vez
            for (let i = 0; i < c.querySelectorAll(s).length; i++) { c.querySelectorAll(s)[i].click(); out.pestanas++; await new Promise(r => setTimeout(r, 5)); anda(); }
        }
        return { ...out, t: [...out.t], desborde: document.documentElement.scrollWidth - document.documentElement.clientWidth, cuerpo: document.body.innerText, lang: document.documentElement.lang,
          enlaces: [...document.querySelectorAll('article a[href], main a[href]')].map(a => a.getAttribute('href')) };
      });
      visores += r.n; pasos += r.pasos;
      const esp = [...new Set([...r.t, ...r.cuerpo.split('\n')])].filter(x => (x.match(ES) || []).length >= 2 || /[¿¡]/.test(x)).slice(0, 8);
      const errs = [...new Set(errores)].filter(e => !/cdn\.jsdelivr|net::ERR_/.test(e));   // la hoja de KaTeX del tema, si aquí no hay red
      if (r.lang !== 'en') errs.push('lang=' + r.lang);
      const rotos = [...new Set(r.enlaces.filter(h => /^\/capitulos|^\/(?!en\b)/.test(h)))];
      if (rotos.length) errs.push('enlaces fuera de /en: ' + rotos.join(' '));
      if (r.desborde > 0 || r.falla.length || errs.length) mal++;
      console.log(ancho, u || '(portada)', '· visores', r.n, 'pasos', r.pasos, 'botones', r.pestanas, r.vacios ? '· vacíos ' + r.vacios : '', r.desborde > 0 ? '· DESBORDA ' + r.desborde : '',
        r.falla.length ? '· ' + [...new Set(r.falla)].join('; ') : '', errs.slice(0, 3).join(' | '), esp.length ? '\n    ES? ' + esp.map(x => x.slice(0, 150)).join('\n    ES? ') : '');
    }
    console.log(ancho, 'visores en total:', visores, '· pasos:', pasos);
    await ctx.close();
  }
  const p = await b.newPage(), anchos = [];
  await p.goto(BASE + '/chapters/python', { waitUntil: 'load' });
  for (let w = 320; w <= 1440; w += 5) {
    await p.setViewportSize({ width: w, height: 800 }); await p.waitForTimeout(30);
    const d = await p.evaluate(() => { const c = document.querySelector('.myst-top-nav, header, nav'), e = document.documentElement; return Math.max(e.scrollWidth - e.clientWidth, c ? c.scrollWidth - c.clientWidth : 0); });
    if (d > 0) anchos.push(w + ':' + d);
  }
  if (anchos.length) mal++;
  console.log('cabecera, de 320 a 1440:', anchos.length ? 'se sale en ' + anchos.join(' ') : 'cabe siempre');
  await b.close();
  console.log(mal ? '✗ ' + mal + ' con problemas' : '✓ sin problemas');
  process.exitCode = mal ? 1 : 0;
})();
