// narra.cjs · recorre cada visualizador en inglés, paso a paso y con cada botón, y guarda todo lo que se lee en él.
//
//   node en/comprobaciones/narra.cjs SALIDA.txt [OBRA] [05 06…]
//
// Lee en/_obra (o la copia que se le diga; hay que haber pasado antes en/construye.py). Avisa de lo que parece español y de un
// «undefined», y compara con el visualizador español: los mismos botones, los mismos pasos y, en cada uno, las mismas cifras.
// SALIDA.txt lleva, en cada paso, solo lo que cambia.
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path"), http = require("http");
const EN = path.resolve(__dirname, ".."), RAIZ = path.resolve(EN, "..");
const args = process.argv.slice(2), solo = args.filter(a => /^\d\d$/.test(a)), [salida, obra] = args.filter(a => !/^\d\d$/.test(a));
const OBRA = obra || path.join(EN, "_obra");
const RAROS = /[áéíóúñÁÉÍÓÚÑ¿¡«»]/, PALABRAS = /\b(el|la|los|las|del|una|unos|que|para|con|por|está|esta|este|sin|más|como|cuando|línea|fila|paso|pasos|siguiente|vacío|vacía|pendiente|valor|vale|se|su|undefined|NaN|programa|dentro|hilo|hilos|carril|vuelta|dato|datos)\b/;
// lo que va en español a propósito: la frase del Quijote y las palabras que se buscan en él; y las letras de la tabla de bytes del capítulo 2
const ESPANOL = new Set(["21-corte", "21-palabras"]), DEJADO = [/café/g, /ñ/g, /Núñez|García/g];
const sirve = raiz => new Promise(ok => { const s = http.createServer((q, r) => { const f = path.join(raiz, decodeURIComponent(q.url.split("?")[0])); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { "Content-Type": f.endsWith("mjs") ? "text/javascript" : f.endsWith("json") ? "application/json" : "text/html" }); r.end(e ? "" : b); }); }).listen(0, () => ok(s)); });
const visores = (dir, c) => [...fs.readFileSync(path.join(dir, c), "utf8").matchAll(/```\{anywidget\} \.\.\/widgets\/(datos|carriles|deprisa|buscador|hilo)\.mjs\n(.*?)\n\s*```/gs)].map(m => [m[1], JSON.parse(m[2])]);
const recorre = (pag, base, w, d) => pag.evaluate(async ([base, w, d]) => {
  const m = await import(base + "/widgets/" + w + ".mjs"), espera = t => new Promise(r => setTimeout(r, t));
  const el = document.createElement("div"); document.body.innerHTML = ""; document.body.appendChild(el); el.style.width = "760px";
  m.default.render({ model: { get: k => d[k] }, el });
  const sigue = () => el.querySelector(".prim[class*=-sigue]");
  for (let i = 0; i < 150 && !(sigue() || el.querySelector("a, .bu-prueba button") && !/Cargando|Loading/.test(el.innerText)); i++) await espera(20);
  const out = { pasos: [], fin: true };
  const lee = () => {                                   // cada trozo de texto visible, en su orden; los títulos y las etiquetas, también
    const t = el.innerText.split("\n").map(x => x.trim()).filter(Boolean);
    const at = [...el.querySelectorAll("[aria-label], [title], [alt]")].map(e => "@" + (e.getAttribute("aria-label") || e.getAttribute("title") || e.getAttribute("alt")));
    const svg = [...el.querySelectorAll("svg text, svg title")].map(e => "#" + e.textContent.trim());
    return [...t, ...new Set(at), ...svg].filter(x => x.length > 1 || /\w/.test(x));
  };
  const anda = () => {
    out.pasos.push(lee());
    const b = sigue(); if (!b) return;
    let n = 0;
    while (!sigue().disabled && n++ < 3000) { sigue().click(); out.pasos.push(lee()); }
    if (!sigue().disabled) out.fin = false;
  };
  const elige = el.querySelectorAll("[data-o]").length;
  if (elige) for (let i = 0; i < elige; i++) { el.querySelectorAll("[data-o]")[i].click(); out.pasos.push(["◆ botón " + (i + 1) + ": " + el.querySelectorAll("[data-o]")[i].innerText]); anda(); }
  else anda();
  if (w === "buscador") {
    for (const b of el.querySelectorAll(".bu-prueba button")) { b.click(); out.pasos.push(lee()); }
    for (const x of ["", "quijo", "xyzw"]) { const c = el.querySelector("input"); c.value = x; c.dispatchEvent(new Event("input")); out.pasos.push(lee()); }
  }
  const pred = el.querySelector("input[type=checkbox]");        // el modo predicción: lo que tapa
  if (pred && sigue()) { const atras = el.querySelector("[class*=-atras]"); for (let i = 0; i < 3; i++) atras.click(); pred.click(); sigue().click(); out.pasos.push(["◆ modo predicción"], lee()); pred.click(); }
  return out;
}, [base, w, d]).catch(e => ({ pasos: [["ERROR " + e.message]], fin: false }));
(async () => {
  const [si, se] = [await sirve(OBRA), await sirve(RAIZ)], nav = await chromium.launch(), pi = await nav.newPage(), pe = await nav.newPage();
  for (const [p, s] of [[pi, si], [pe, se]]) { await p.goto(`http://127.0.0.1:${s.address().port}/index.md`); p.on("pageerror", e => console.log("✗ pageerror", e.message)); }
  let todo = "", n = 0, v = 0;
  const vistos = [], caps = d => fs.readdirSync(d).filter(f => /^\d\d/.test(f) && (!solo.length || solo.includes(f.slice(0, 2)))).sort();
  const [ei, ee] = [caps(path.join(EN, "chapters")), caps(path.join(RAIZ, "capitulos"))];
  // las cifras, sin decimales de coma ni separador de miles; las letras de los tipos llevan números que se quedan igual
  const cifras = (l, ingles) => { let s = l.join(" | "); s = ingles ? s.replace(/(\d),(?=\d{3}(?!\d))/g, "$1") : s.replace(/(\d)[  ](?=\d{3}(?!\d))/g, "$1").replace(/(\d),(?=\d)/g, "$1."); return (s.match(/\d+(?:\.\d+)?/g) || []).sort().join(" "); };
  for (const [i, cap] of ei.entries()) {
    const [a, b] = [visores(path.join(EN, "chapters"), cap), visores(path.join(RAIZ, "capitulos"), ee[i])];
    for (const [j, [w, d]] of a.entries()) {
      const nombre = (d.archivo || cap + " · " + w).replace(/^.*\/|\.(json|txt)/g, "");
      const x = await recorre(pi, `http://127.0.0.1:${si.address().port}`, w, d), y = await recorre(pe, `http://127.0.0.1:${se.address().port}`, b[j][0], b[j][1]);
      v++; n += x.pasos.length;
      const avisa = t => vistos.push(nombre + ": " + t.slice(0, 300));
      if (!x.fin) avisa("no llega al final");
      if (x.pasos.length !== y.pasos.length) avisa(`${y.pasos.length} pasos en español y ${x.pasos.length} en inglés`);
      else if (w !== "hilo") x.pasos.forEach((p, k) => { const [f, g] = [cifras(p, true), cifras(y.pasos[k], false)]; if (f !== g) avisa(`paso ${k}: otras cifras · ${g} → ${f}`); });
      todo += `\n════ ${nombre}\n`;
      let antes = new Set();
      x.pasos.forEach((p, k) => { const nuevo = p.filter(l => !antes.has(l)); todo += `▸ ${k} · ` + nuevo.join(" | ") + "\n"; antes = new Set(p); });
      if (!ESPANOL.has(nombre)) for (const t of new Set(x.pasos.flat())) { let s = t; for (const r of DEJADO) s = s.replace(r, " "); if (t[0] !== "◆") if (/^ERROR/.test(t) || RAROS.test(s) || PALABRAS.test(s)) avisa("¿español? " + t); }
    }
  }
  fs.writeFileSync(salida, todo);
  const u = [...new Set(vistos)]; u.slice(0, 90).forEach(x => console.log("✗", x));
  console.log(`${v} visualizadores, ${n} pasos, ${u.length} con algo que mirar`);
  await nav.close(); si.close(); se.close(); process.exitCode = u.length ? 1 : 0;
})();
