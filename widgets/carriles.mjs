// carriles.mjs · Visualizador de Mojo de AC Institut (anywidget para MyST / Jupyter Book 2)
// Recorre un programa línea a línea y enseña los vectores SIMD por carriles, uno debajo de otro.
// No calcula nada: los valores son los que vio el depurador de Mojo (datos/trazas/*.json, los escribe herramientas/trazar.py).
// Cada paso enseña lo que hay DESPUÉS de ejecutar la línea marcada.
// Directiva: {"archivo":"datos/trazas/14-simd-3.json","titulo":"…","etiqueta":"…","idea":"…",
//             "enCarril":["x"],                 números sueltos que se dibujan como vector de un carril
//             "notas":{"6":["primera vez {x}","siguientes {x}"]}}   {x} se cambia por el valor real de x

const ESTILOS = `
.cr{
  --acento:#7A1F36; --suave:#F6F0EE; --oscuro:#5A1628; --banda:#6B6B6B; --filete:#9A9A9A; --fila:#D4D4D4;
  --fondo:#F4F4F4; --sub:#333; --tinta:#111; --si:#2D5A48; --sisuave:#E8F1EC; --amb:#7A4B00; --ambsuave:#FBF1DC;
  --titulo:"Montserrat","Helvetica Neue",Arial,sans-serif; --texto:"Arimo","Liberation Sans",Arial,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  font:400 15px/1.55 var(--texto); color:var(--tinta); background:#fff;
  display:flex; flex-direction:column; gap:16px; padding:16px; border:1px solid var(--fila); border-radius:10px; margin:1.25rem 0;
}
.cr *{ box-sizing:border-box; }
.cr p{ margin:0; }
.cr-cab{ display:flex; justify-content:space-between; align-items:baseline; gap:10px; flex-wrap:wrap; }
.cr-tit{ font:700 18px/1.2 var(--titulo); }
.cr-etq{ font:600 12px/1 var(--titulo); color:var(--acento); border:1.5px solid var(--acento); border-radius:6px; padding:5px 8px; }
.cr-idea{ color:var(--sub); max-width:72ch; }
.cr{ container-type:inline-size; }
.cr-barra{ background:var(--acento); color:#fff; padding:7px 12px; font:600 13px/1.25 var(--titulo); display:flex; justify-content:space-between; gap:8px; }
.cr-barra span:first-child{ white-space:nowrap; }
.cr-barra span:last-child{ font-weight:500; opacity:.92; text-align:right; }
.cr-barra.negro{ background:var(--tinta); }
pre.cr-codigo{ margin:0; font:400 13.5px/1.75 var(--mono); overflow:auto; max-height:min(400px,52vh); position:relative; background:var(--fondo); padding:6px 0; border:0; border-radius:0; }
.cr .ln{ display:flex; white-space:pre; padding-right:12px; min-width:max-content; }
.cr .ln .no{ width:2.4ch; flex:none; text-align:right; color:var(--banda); margin:0 12px 0 8px; }
.cr .ln.activa{ background:color-mix(in srgb,var(--acento) 20%,#fff); }
.cr .ln.activa .no{ color:var(--tinta); font-weight:600; }
.cr .kw{ color:var(--acento); font-weight:600; }
.cr .cl{ color:#2B4C8C; font-weight:500; }
.cr .cm{ color:var(--banda); font-style:italic; }
.cr-narr{ min-height:7.2em; padding:10px 12px; background:var(--suave); }
.cr-narr code, .cr-idea code{ font:500 13.5px var(--mono); background:#fff; padding:0 3px; border-radius:3px; }
.cr-cuerpo{ padding:10px 12px; min-height:3.6em; }
.cr-caja{ border:2px solid var(--tinta); background:#fff; min-width:0; }
.cr-escena{ display:grid; gap:12px; align-items:start; grid-template-columns:minmax(0,1.15fr) minmax(0,1fr); grid-template-areas:"li li" "co co" "ca na" "ca sa"; grid-template-rows:auto auto auto 1fr; }
.cr-clista{ grid-area:li; } .cr-cod{ grid-area:co; } .cr-car{ grid-area:ca; } .cr-narr{ grid-area:na; } .cr-pan{ grid-area:sa; }
@container (max-width:560px){ .cr-escena{ grid-template-columns:minmax(0,1fr); grid-template-areas:"li" "ca" "na" "co" "sa"; grid-template-rows:none; } }
@container (min-width:900px){ .cr-escena{ grid-template-areas:"li li" "co ca" "na ca" "na sa"; } }
.cr-lista{ display:flex; flex-wrap:wrap; gap:4px 3px; padding:10px 12px; font:500 13.5px/1 var(--mono); }
.cr-lista span{ display:flex; flex-direction:column; align-items:center; gap:4px; }
.cr-lista i{ font:400 11.5px/1 var(--mono); color:#555; }
.cr-lista b{ font-weight:500; min-width:44px; height:32px; display:grid; place-items:center; border:1.5px solid var(--filete); background:#fff; }
.cr-lista .lee b{ background:var(--acento); border-color:var(--acento); color:#fff; font-weight:600; }
.cr-lista .lee i{ color:var(--acento); font-weight:600; }
.cr-lista .hecho b{ background:var(--fondo); }
.cr-marco{ overflow-x:auto; padding:8px 10px 10px; }
.cr table.cr-t{ border-collapse:separate; border-spacing:4px; margin:0; width:100%; font:500 13.5px/1 var(--mono); display:table; }
.cr .cr-t th, .cr .cr-t td{ border:0; padding:0; text-align:center; vertical-align:middle; background:none; }
.cr .cr-t thead th{ font:600 11.5px/1.2 var(--titulo); color:#555; padding-bottom:2px; }
.cr .cr-t tbody th{ font:500 13.5px/1 var(--mono); text-align:right; padding-right:6px; width:1%; white-space:nowrap; }
.cr .cr-t td{ height:36px; min-width:42px; border:1.5px solid var(--tinta); background:#fff; }
.cr .cr-t td.vacia{ border:1.5px dashed var(--fila); }
.cr .cr-t td.nueva{ border-color:var(--acento); background:color-mix(in srgb,var(--acento) 18%,#fff); font-weight:600; }
.cr .cr-t td.no{ color:#767676; background:var(--fondo); }
.cr-chips{ display:flex; flex-wrap:wrap; gap:6px; padding:0 14px 12px; }
.cr-chip{ display:inline-flex; border:1px solid var(--filete); border-radius:4px; font:500 13.5px/1.5 var(--mono); overflow:hidden; }
.cr-chip b{ background:var(--fondo); padding:3px 7px; font-weight:500; } .cr-chip i{ font-style:normal; padding:3px 8px; min-width:4.2ch; text-align:center; }
.cr-chip.nueva{ border-color:var(--acento); } .cr-chip.nueva i{ background:color-mix(in srgb,var(--acento) 18%,#fff); font-weight:600; }
.cr-chip.vacia{ border-style:dashed; border-color:var(--fila); } .cr-chip.vacia b, .cr-chip.vacia i{ color:#767676; background:none; }
.cr-sal{ margin:0; padding:10px 14px; background:#fff; border:0; font:500 13.5px/1.6 var(--mono); white-space:pre-wrap; overflow-wrap:anywhere; color:var(--tinta); }
.cr-tapado{ padding:14px; margin:10px 12px; border:1.5px dashed var(--filete); color:var(--sub); text-align:center; font:600 14px var(--titulo); border-radius:6px; }
@container (max-width:460px){ .cr-lista span{ flex:0 0 calc((100% - 21px) / 8); } .cr-lista b{ min-width:0; width:100%; font-size:12.5px; } .cr-toggle{ margin-left:0; flex-basis:100%; } }
.cr-tapado{ padding:14px; border:1.5px dashed var(--filete); color:var(--sub); text-align:center; font:600 14px var(--titulo); border-radius:6px; }
.cr-mandos{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.cr-b{ font:600 14px/1 var(--titulo); color:var(--tinta); background:#fff; border:1px solid var(--tinta); border-radius:999px; padding:10px 15px; cursor:pointer; }
.cr-b:hover{ background:var(--suave); }
.cr-b:focus-visible{ outline:3px solid var(--acento); outline-offset:2px; }
.cr-b.prim{ background:var(--acento); border-color:var(--acento); color:#fff; }
.cr-b.prim:hover{ background:var(--oscuro); }
.cr-b:disabled{ opacity:.35; cursor:default; }
.cr-cuenta{ font:600 13px var(--titulo); color:var(--banda); }
.cr-toggle{ font:400 14px var(--texto); display:inline-flex; gap:6px; align-items:center; margin-left:auto; }
.cr:fullscreen{ overflow:auto; margin:0; border-radius:0; font-size:19px; padding:24px 32px; }
.cr:fullscreen pre.cr-codigo, .cr:fullscreen table.cr-t, .cr:fullscreen .cr-lista, .cr:fullscreen .cr-chip, .cr:fullscreen .cr-sal{ font-size:18px; }
.cr:fullscreen pre.cr-codigo{ max-height:none; }
.cr:fullscreen .cr-tit{ font-size:26px; }
`;

const PLANTILLA = `
<div class="cr" tabindex="-1">
  <div class="cr-cab"><span class="cr-tit"></span><span class="cr-etq"></span></div>
  <p class="cr-idea"></p>
  <div class="cr-mandos">
    <button type="button" class="cr-b cr-atras" aria-label="Paso anterior">◀</button>
    <button type="button" class="cr-b prim cr-sigue">Paso ▶</button>
    <button type="button" class="cr-b cr-play">Reproducir</button>
    <button type="button" class="cr-b cr-proy" title="Pantalla completa, para clase">Proyectar</button>
    <span class="cr-cuenta"></span>
    <label class="cr-toggle"><input type="checkbox" class="cr-pred"> Modo predicción</label>
  </div>
  <div class="cr-escena">
    <div class="cr-caja cr-clista"><div class="cr-barra"><span class="cr-nlista"></span><span class="cr-vuelta"></span></div><div class="cr-lista"></div></div>
    <div class="cr-caja cr-cod"><div class="cr-barra"><span>Mojo</span><span class="cr-donde"></span></div><pre class="cr-codigo"></pre></div>
    <div class="cr-caja cr-car"><div class="cr-barra negro"><span>Los carriles</span><span class="cr-ancho"></span></div><div class="cr-marco"></div><div class="cr-chips"></div></div>
    <p class="cr-narr" aria-live="polite"></p>
    <div class="cr-caja cr-pan"><div class="cr-barra negro"><span>En la pantalla</span><span></span></div><pre class="cr-sal"></pre></div>
  </div>
</div>`;

const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const md = t => String(t).split("`").map((s, i) => i % 2 ? "<code>" + esc(s) + "</code>" : esc(s).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>")).join("");
const CLAVES = /\b(def|var|for|in|if|elif|else|while|return|struct|trait|comptime|from|import|and|or|not|True|False)\b/g;
const colorea = l => esc(l).replace(CLAVES, '<span class="kw">$1</span>');
// Como lo escribe Mojo: un Float64 siempre lleva decimales
const num = (x, tipo) => tipo === "Bool" ? (x ? "True" : "False") : tipo === "Float64" && Number.isInteger(x) ? x + ".0" : String(x);
const MEMO = new Map(), DATOS = new Map();   // el tema de MyST puede volver a montar el visualizador: el paso se guarda aquí

function pasosDe(D) {
  // El depurador se para ANTES de cada línea. El paso k enseña lo que hay después de ejecutarla: lo que se ve en la
  // parada siguiente, más lo que ya estaba y sigue en su bloque (la traza deja de apuntar una variable tras su último uso).
  const L = D.codigo.split("\n"), P = D.pasos, sal = [], visto = {}, sangria = t => t.length - t.trimStart().length, bloque = {};
  L.forEach(t => { const m = /^\s*(var|for) (\w+)/.exec(t); if (m) bloque[m[2]] = sangria(t) + (m[1] === "for" ? 4 : 0); });
  let antes = {}; const vueltas = {}; let ultimo = 0;
  for (let k = 0; k < P.length - 1; k++) {
    const linea = P[k].linea, texto = L[linea - 1], bucle = /^\s*for (\w+)/.exec(texto), entra = bucle && bucle[1] in P[k + 1].variables;
    const v = Object.fromEntries(Object.entries({ ...antes, ...P[k].variables }).filter(([n]) => bloque[n] <= sangria(texto)));
    Object.assign(v, P[k + 1].variables);
    if (bucle) ultimo = linea; if (entra) vueltas[linea] = (vueltas[linea] || 0) + 1;
    visto[linea] = (visto[linea] || 0) + 1;
    sal.push({ linea, texto, v, escrito: P[k + 1].escrito, vez: visto[linea], vuelta: bucle || sangria(texto) > 4 ? vueltas[ultimo] : 0, fin: !!bucle && !entra });
    antes = v;
  }
  return sal;
}

function pintaTodo(D, C, el, clave) {
  el.innerHTML = "<style>" + ESTILOS + "</style>" + PLANTILLA;
  const q = s => el.querySelector(s), raiz = q(".cr"), P = pasosDe(D), N = P.length, L = D.codigo.split("\n");
  const enCarril = new Set(C.enCarril || []), notas = C.notas || {};
  q(".cr-tit").textContent = C.titulo || ""; q(".cr-etq").textContent = C.etiqueta || ""; q(".cr-idea").innerHTML = md(C.idea || "");
  // Todas las filas del programa se dibujan desde el principio, vacías: así nada salta al avanzar
  const todas = new Map();
  P.forEach(p => Object.entries(p.v).forEach(([n, x]) => { if (!todas.has(n)) todas.set(n, x); }));
  const orden = [...todas.keys()].sort((a, b) => D.codigo.search(new RegExp("(var|for) " + a + "\\b")) - D.codigo.search(new RegExp("(var|for) " + b + "\\b")));
  const filas = orden.filter(n => todas.get(n).clase === "simd" || enCarril.has(n));
  const sueltos = orden.filter(n => todas.get(n).clase === "numero" && !enCarril.has(n));
  const lista = orden.find(n => todas.get(n).clase === "lista"), ancho = Math.max(...filas.map(n => todas.get(n).valores.length));
  if (!lista) q(".cr-clista").remove(); else q(".cr-nlista").textContent = "La lista " + lista;
  q(".cr-ancho").textContent = ancho === 1 ? "de uno en uno" : ancho + " a la vez";
  let k = 0, oculto = false, timer = null;
  const ya = MEMO.get(clave); if (ya) { k = ya.k; oculto = ya.oculto; q(".cr-pred").checked = ya.pred; }

  function pinta() {
    const p = P[k], ant = k ? P[k - 1].v : {};
    const cambia = (n, j) => { const x = p.v[n], a = ant[n]; return x && (!a || a.valores[j] !== x.valores[j] || new RegExp("^\\s*(var |for )?" + n + "\\b").test(p.texto) && !p.fin); };
    q(".cr-codigo").innerHTML = L.map((l, i) => '<span class="ln' + (i + 1 === p.linea ? " activa" : "") + '"><span class="no">' + (i + 1) + "</span><span>" + (colorea(l) || " ") + "</span></span>").join("");
    const act = q(".cr-codigo .activa"), caja = q(".cr-codigo");
    if (act && caja.scrollHeight > caja.clientHeight) caja.scrollTop = act.offsetTop - caja.clientHeight / 3;
    q(".cr-donde").textContent = "línea " + p.linea;
    let nota = notas[p.linea] || "";
    if (p.fin && notas[p.linea + "fin"]) nota = notas[p.linea + "fin"];
    if (Array.isArray(nota)) nota = nota[Math.min(p.vez, nota.length) - 1];
    nota = nota.replace(/\{(\w+)\}/g, (m, n) => p.v[n] ? p.v[n].valores.map(x => num(x, p.v[n].tipo)).join(", ") : m);
    q(".cr-narr").innerHTML = md(oculto ? "¿Qué cambiará al ejecutar esta línea? Piénsalo y pulsa **Paso ▶**." : nota);
    if (lista) {
      const xs = todas.get(lista).valores, i = p.v.i ? p.v.i.valores[0] : null, x = p.v.x;
      const n = oculto || i === null ? 0 : x ? x.valores.length : /\[i\]/.test(p.texto) ? 1 : 0;
      q(".cr-lista").innerHTML = xs.map((e, j) => '<span class="' + (n && j >= i && j < i + n ? "lee" : "") + '"><b>' + num(e, todas.get(lista).tipo) + "</b><i>" + j + "</i></span>").join("");
      q(".cr-vuelta").textContent = p.vuelta && !p.fin ? "vuelta " + p.vuelta : p.fin ? "bucle terminado: " + p.vuelta + " vueltas" : "";
    }
    if (oculto) q(".cr-marco").innerHTML = '<div class="cr-tapado">¿Qué habrá en cada carril?</div>', q(".cr-chips").innerHTML = "";
    else {
      q(".cr-marco").innerHTML = '<table class="cr-t"><thead><tr><th></th>' + Array.from({ length: ancho }, (_, j) => '<th scope="col">' + (ancho > 1 ? "carril " + j : "valor") + "</th>").join("") + "</tr></thead><tbody>" +
        filas.map(n => '<tr><th scope="row">' + esc(n) + "</th>" + Array.from({ length: ancho }, (_, j) => { const x = p.v[n];
          return x ? '<td class="' + (cambia(n, j) ? "nueva" : "") + (x.valores[j] === false ? " no" : "") + '">' + num(x.valores[j], x.tipo) + "</td>" : '<td class="vacia"></td>'; }).join("") + "</tr>").join("") + "</tbody></table>";
      q(".cr-chips").innerHTML = sueltos.map(n => { const x = p.v[n]; return '<span class="cr-chip' + (x ? cambia(n, 0) ? " nueva" : "" : " vacia") + '"><b>' + esc(n) + "</b><i>" + (x ? num(x.valores[0], x.tipo) : "") + "</i></span>"; }).join("");
    }
    q(".cr-chips").hidden = !sueltos.length;
    const total = D.salida.replace(/\n$/, "").split("\n"), van = total.slice(0, oculto ? P[Math.max(k - 1, 0)].escrito * (k > 0) : p.escrito);
    q(".cr-sal").textContent = total.map((t, j) => van[j] ?? " ").join("\n");
    MEMO.set(clave, { k, oculto, pred: q(".cr-pred").checked });
    q(".cr-cuenta").textContent = "Paso " + (k + 1) + " de " + N;
    q(".cr-atras").disabled = k === 0; q(".cr-sigue").disabled = k === N - 1 && !oculto;
  }
  const para = () => { clearInterval(timer); timer = null; q(".cr-play").textContent = "Reproducir"; };
  function avanza() { if (oculto) oculto = false; else if (k < N - 1) { k++; oculto = q(".cr-pred").checked; } pinta(); }
  q(".cr-sigue").addEventListener("click", () => { para(); avanza(); });
  q(".cr-atras").addEventListener("click", () => { para(); oculto = false; if (k) k--; pinta(); });
  q(".cr-pred").addEventListener("change", () => { oculto = false; pinta(); });
  q(".cr-play").addEventListener("click", () => {
    if (timer) return para();
    if (k === N - 1) { k = 0; pinta(); }
    q(".cr-play").textContent = "Pausa";
    timer = setInterval(() => { avanza(); if (oculto || k === N - 1) para(); }, 2600);
  });
  const proy = q(".cr-proy");
  if (!document.fullscreenEnabled || !raiz.requestFullscreen) proy.remove();
  else proy.addEventListener("click", () => { document.fullscreenElement || (raiz.getRootNode() || {}).fullscreenElement ? document.exitFullscreen() : raiz.requestFullscreen().then(() => raiz.focus()).catch(() => {}); });
  raiz.addEventListener("keydown", e => {
    if (e.target.matches("input") || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === "ArrowRight") { e.preventDefault(); q(".cr-sigue").click(); }
    if (e.key === "ArrowLeft") { e.preventDefault(); q(".cr-atras").click(); }
  });
  pinta();
  return para;
}

function render({ model, el }) {
  const g = n => model.get(n), archivo = g("archivo"), C = { titulo: g("titulo"), etiqueta: g("etiqueta"), idea: g("idea"), enCarril: g("enCarril"), notas: g("notas") };
  if (DATOS.has(archivo)) return pintaTodo(DATOS.get(archivo), C, el, archivo);
  el.textContent = "Cargando el visualizador…";
  let limpia = null;
  fetch(new URL("../" + archivo, import.meta.url))
    .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(D => { DATOS.set(archivo, D); limpia = pintaTodo(D, C, el, archivo); })
    .catch(e => { el.textContent = "No se ha podido cargar el visualizador (" + archivo + "): " + e.message; });
  return () => { if (limpia) limpia(); };
}
export default { render };
