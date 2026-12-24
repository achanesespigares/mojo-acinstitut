// deprisa.mjs · Visualizadores de las partes IV y V del libro de Mojo (AC Institut · anywidget para MyST / Jupyter Book 2)
// No calcula tiempos ni resultados: dibuja lo que midieron los programas de herramientas/medidas (datos/medidas/*.json, los escribe herramientas/medir.py).
// Directiva: {"archivo":"datos/medidas/13-medidas.json","tipo":"medidas","titulo":"…","etiqueta":"…","idea":"…","notas":["paso 1","paso 2", …]}
// Tipos: medidas (13) · tandas (15) · hilos y carrera (16) · lineas y escalera (17) · frontera (18) · comparar (19) · gpu (20). Con varias corridas o modos, salen botones para elegir.
const ESTILOS = `
.dp{
  --acento:#7A1F36; --suave:#F6F0EE; --oscuro:#5A1628; --banda:#6B6B6B; --filete:#9A9A9A; --fila:#D4D4D4; --fondo:#F4F4F4; --sub:#333; --tinta:#111; --azul:#2B4C8C;
  --titulo:"Montserrat","Helvetica Neue",Arial,sans-serif; --texto:"Arimo","Liberation Sans",Arial,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  font:400 15px/1.55 var(--texto); color:var(--tinta); background:#fff; display:flex; flex-direction:column; gap:16px; padding:16px; border:1px solid var(--fila); border-radius:10px; margin:1.25rem 0; container-type:inline-size;
}
.dp *{ box-sizing:border-box; } .dp p{ margin:0; }
.dp-cab{ display:flex; justify-content:space-between; align-items:baseline; gap:10px; flex-wrap:wrap; }
.dp-tit{ font:700 18px/1.2 var(--titulo); } .dp-etq{ font:600 12px/1 var(--titulo); color:var(--acento); border:1.5px solid var(--acento); border-radius:6px; padding:5px 8px; }
.dp-idea{ color:var(--sub); max-width:72ch; } .dp code{ font:500 13.5px var(--mono); background:#fff; padding:0 3px; border-radius:3px; }
.dp-mandos{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; } .dp-elige{ display:flex; gap:6px; align-items:center; flex-wrap:wrap; font:600 13px/1.2 var(--titulo); color:var(--sub); }
.dp-b{ font:600 14px/1 var(--titulo); color:var(--tinta); background:#fff; border:1px solid var(--tinta); border-radius:999px; padding:10px 15px; cursor:pointer; }
.dp-b:hover{ background:var(--suave); } .dp-b:focus-visible{ outline:3px solid var(--acento); outline-offset:2px; } .dp-b.prim{ background:var(--acento); border-color:var(--acento); color:#fff; } .dp-b.prim:hover{ background:var(--oscuro); } .dp-b:disabled{ opacity:.35; cursor:default; }
.dp-elige .dp-b{ border-radius:6px; padding:8px 12px; font-size:13px; } .dp-elige .dp-b[aria-pressed=true]{ background:var(--tinta); color:#fff; }
.dp-cuenta{ font:600 13px var(--titulo); color:var(--banda); }
.dp-narr{ padding:10px 12px; background:var(--suave); min-height:5.4em; } @container (max-width:560px){ .dp-narr{ min-height:9.8em; } }
.dp-caja{ border:2px solid var(--tinta); background:#fff; min-width:0; } .dp-barra{ background:var(--tinta); color:#fff; padding:7px 12px; font:600 13px/1.25 var(--titulo); display:flex; justify-content:space-between; gap:8px; } .dp-barra span:last-child{ font-weight:500; text-align:right; } .dp-barra.vino{ background:var(--acento); }
.dp-barras{ position:relative; display:flex; align-items:flex-end; gap:1px; height:230px; padding:28px 10px 0; }
.dp-barras u{ flex:1 1 0; min-width:0; background:var(--filete); text-decoration:none; position:relative; } .dp-barras u.aun{ background:none; } .dp-barras u.ult{ background:var(--acento); } .dp-barras u.rota{ background:var(--acento); }
.dp-barras u.rota::after{ content:""; position:absolute; left:-2px; right:-2px; top:26px; height:7px; background:#fff; transform:skewY(-18deg); border-top:1.5px solid var(--acento); border-bottom:1.5px solid var(--acento); }
.dp-raya{ position:absolute; left:10px; right:10px; border-top:2px solid var(--azul); } .dp-raya span{ position:absolute; bottom:3px; left:0; font:600 13px/1.2 var(--titulo); color:var(--azul); background:#fff; padding:0 4px 1px 0; }
.dp-tope{ position:absolute; top:7px; right:10px; font:600 13px/1.2 var(--titulo); color:var(--acento); }
.dp-pie{ display:flex; justify-content:space-between; padding:5px 10px 8px; border-top:1.5px solid var(--tinta); font-size:13px; color:var(--banda); }
.dp-cifras{ display:grid; grid-template-columns:repeat(4,1fr); border-top:1px solid var(--fila); } .dp-cifras div{ padding:8px 10px; border-left:1px solid var(--fila); } .dp-cifras div:first-child{ border-left:0; } .dp-cifras i{ display:block; font:500 12.5px/1.3 var(--texto); color:var(--banda); } .dp-cifras b{ font:600 15px/1.4 var(--mono); } .dp-cifras .vale b{ color:var(--acento); } .dp-cifras .aun b{ color:transparent; }
@container (max-width:460px){ .dp-cifras{ grid-template-columns:repeat(2,1fr); } .dp-cifras div:nth-child(3){ border-left:0; } .dp-cifras div:nth-child(n+3){ border-top:1px solid var(--fila); } }
.dp-dos{ display:grid; gap:12px; grid-template-columns:minmax(0,1fr) minmax(0,1fr); align-items:start; } @container (max-width:560px){ .dp-dos{ grid-template-columns:minmax(0,1fr); } }
.dp-celdas{ display:grid; grid-template-columns:repeat(10,minmax(0,1fr)); gap:4px; padding:12px; font:500 14px/1 var(--mono); } .dp-celdas span{ display:flex; flex-direction:column; align-items:center; gap:4px; min-width:0; } .dp-celdas b{ width:100%; height:38px; display:grid; place-items:center; font-weight:500; border:1.5px solid var(--filete); } .dp-celdas i{ font:400 11.5px/1 var(--mono); color:var(--banda); } .dp-celdas .hecha b{ background:var(--fondo); } .dp-celdas .lee b{ background:var(--acento); border-color:var(--acento); color:#fff; font-weight:600; }
.dp-lineas{ padding:8px 12px; font:500 13.5px/1.75 var(--mono); min-height:3.6em; } .dp-lineas p{ padding:0 4px; } .dp-lineas p.aun{ color:transparent; } .dp-lineas p.ahora{ background:color-mix(in srgb,var(--acento) 18%,#fff); }
.dp-gantt{ padding:12px; display:flex; flex-direction:column; gap:6px; } .dp-gantt h5{ margin:6px 0 0; font:600 13px/1.3 var(--titulo); color:var(--tinta); display:flex; justify-content:space-between; gap:8px; } .dp-gantt h5:first-child{ margin-top:0; } .dp-gantt h5 span:last-child{ font-family:var(--mono); } .dp-gantt .aun{ color:var(--banda); }
.dp-pista{ position:relative; height:34px; background:var(--fondo); } .dp-pista b{ position:absolute; top:0; bottom:0; display:grid; place-items:center; font:600 13px/1 var(--mono); color:#fff; background:var(--acento); border-right:1.5px solid #fff; overflow:hidden; } .dp-pista b.otro{ background:var(--azul); }
.dp-regla{ position:relative; height:20px; font:400 12px/1 var(--texto); color:var(--banda); } .dp-regla span{ position:absolute; white-space:nowrap; transform:translateX(-50%); top:4px; } .dp-regla span:first-child{ transform:none; } .dp-regla span:last-child{ transform:translateX(-100%); }
.dp-mesa{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px; padding:12px; align-items:start; text-align:center; } .dp-mesa > div{ border:1.5px solid var(--fila); padding:0 0 10px; min-width:0; } .dp-mesa > div.activa{ border-color:var(--acento); }
.dp-mesa h5{ margin:0 0 10px; padding:7px 4px; font:600 13px/1.2 var(--titulo); background:var(--fondo); } .dp-mesa .activa h5{ background:var(--acento); color:#fff; } .dp-mesa b{ display:block; font:600 22px/1.3 var(--mono); } .dp-mesa i{ display:block; font:400 13px/1.35 var(--texto); color:var(--sub); min-height:2.7em; padding:0 4px; } .dp-mesa .caja b.nueva{ color:var(--acento); }
.dp-rejilla{ display:grid; gap:3px; padding:12px; } .dp-rejilla b{ aspect-ratio:1; min-width:0; border:1.5px solid var(--fila); background:#fff; font-size:0; } .dp-rejilla b.par{ background:#EFEFEF; } .dp-rejilla b.vista{ background:#D9C3C9; border-color:#C9A9B1; } .dp-rejilla b.linea{ border-color:var(--acento); border-width:2px; } .dp-rejilla b.ahora{ background:var(--acento); border-color:var(--acento); }
.dp-marcador{ display:grid; grid-template-columns:1fr 1fr; border-top:1px solid var(--fila); } .dp-marcador div{ padding:8px 12px; } .dp-marcador div + div{ border-left:1px solid var(--fila); } .dp-marcador i{ display:block; font:500 12.5px/1.3 var(--texto); color:var(--banda); } .dp-marcador b{ font:600 20px/1.3 var(--mono); }
.dp-esc{ padding:12px; display:grid; grid-template-columns:auto minmax(0,1fr); gap:5px 10px; align-items:center; font:500 13.5px/1.2 var(--mono); } .dp-esc > span{ text-align:right; } .dp-esc > div{ display:flex; align-items:center; gap:8px; height:22px; } .dp-esc u{ height:100%; background:var(--filete); text-decoration:none; } .dp-esc .hoy u{ background:var(--acento); } .dp-esc .aun{ color:transparent; } .dp-esc .aun u{ background:none; }
.dp-cod{ margin:0; padding:6px 0; background:var(--fondo); font:400 13.5px/1.75 var(--mono); overflow:auto; border:0; border-radius:0; } .dp-cod span{ display:block; white-space:pre; padding:0 12px; min-width:max-content; } .dp-cod span i{ display:inline-block; width:2.4ch; margin-right:12px; text-align:right; color:var(--banda); font-style:normal; } .dp-cod .activa{ background:color-mix(in srgb,var(--acento) 20%,#fff); }
.dp-front{ display:grid; grid-template-columns:minmax(0,1fr) 34px minmax(0,1fr); margin-top:12px; border:2px solid var(--tinta); } .dp-front h5{ margin:0; padding:7px 12px; font:600 13px/1.25 var(--titulo); color:#fff; background:var(--acento); } .dp-front h5.m{ background:var(--tinta); } .dp-front h5.py{ background:var(--azul); }
.dp-front > div{ min-height:58px; padding:8px 12px; border-top:1px solid var(--fila); min-width:0; } .dp-front > div b{ display:block; font:600 14px/1.4 var(--mono); overflow-wrap:anywhere; } .dp-front > div i{ font:500 13px/1.3 var(--mono); color:var(--azul); font-style:normal; } .dp-front .fl{ display:grid; place-items:center; padding:0; font:600 18px/1 var(--titulo); background:var(--fondo); } .dp-front .aun *{ color:transparent; } .dp-front .nueva{ background:color-mix(in srgb,var(--acento) 14%,#fff); }
.dp-carrera{ padding:14px 12px; display:grid; grid-template-columns:auto minmax(0,1fr); gap:10px 12px; align-items:center; font:600 14px/1.2 var(--titulo); } .dp-carrera div{ display:flex; align-items:center; gap:8px; height:34px; font:600 14px/1 var(--mono); white-space:nowrap; } .dp-carrera u{ height:100%; min-width:2px; text-decoration:none; background:var(--azul); } .dp-carrera .m u{ background:var(--acento); }
.dp-tarj{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:10px; padding:12px; } @container (max-width:560px){ .dp-tarj{ grid-template-columns:repeat(2,minmax(0,1fr)); } } .dp-tarj > div{ border:1.5px solid var(--tinta); } .dp-tarj h5{ margin:0; padding:5px 8px; font:600 13px/1.3 var(--titulo); background:var(--fondo); } .dp-tarj p{ display:flex; justify-content:space-between; gap:6px; padding:6px 8px; border-top:1px solid var(--fila); font:500 13px/1.3 var(--mono); } .dp-tarj p span{ color:var(--banda); font-family:var(--texto); } .dp-tarj p.on b{ color:var(--acento); } .dp-tarj p.nada b{ color:var(--banda); font-weight:500; }
.dp:fullscreen{ overflow:auto; margin:0; border-radius:0; font-size:20px; padding:24px 32px; } .dp:fullscreen .dp-tit{ font-size:26px; } .dp:fullscreen .dp-barras{ height:52vh; } .dp:fullscreen .dp-lineas, .dp:fullscreen .dp-esc{ font-size:19px; } .dp:fullscreen .dp-rejilla{ max-width:1100px; }
`;
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const md = t => String(t).split("`").map((s, i) => i % 2 ? "<code>" + esc(s) + "</code>" : esc(s).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>")).join("");
const miles = n => { const [e, d] = String(n).split("."); return (e.length > 4 ? e.replace(/\B(?=(\d{3})+$)/g, " ") : e) + (d ? "," + d : ""); };
const tiempo = ns => ns < 1000 ? miles(Math.round(ns)) + " ns" : ns < 1e6 ? miles((ns / 1000).toFixed(ns < 1e4 ? 1 : 0)) + " µs" : miles((ns / 1e6).toFixed(ns < 1e7 ? 1 : 0)) + " ms";
const ms = us => (us / 1000).toFixed(1).replace(".", ",") + " ms";
const barra = (a, b, vino) => '<div class="dp-barra' + (vino ? " vino" : "") + '"><span>' + a + "</span><span>" + b + "</span></div>";
const MEMO = new Map(), DATOS = new Map();

// Cada tipo: opciones (botones para elegir, o nada), pasos(D, o) → cuántos, pinta(D, o, k) → html, datos(D, o, k) → lo que se cambia en las notas; ritmo del botón Reproducir
const TIPOS = {
  medidas: {
    opciones: D => ["Ejecución 1", "Ejecución 2", "Ejecución 3"], pasos: () => 5,
    datos: (D, o) => { const c = D.corridas[o]; return { primera: miles(c.ns[0]), mediana: miles(c.mediana), media: miles(c.media), mayor: miles(c.mayor), menor: miles(c.menor), bajo: c.bajo_la_media }; },
    pinta(D, o, k) {
      const c = D.corridas[o], n = c.ns.length, xs = k < 3 ? c.ns : c.orden, van = [1, 10, n, n, n][k], techo = 12000, alto = x => Math.min(x, techo) / techo * 100, medio = (n - 1) / 2, fuera = xs.slice(0, van).some(x => x > techo);
      const linea = k === 4 ? [c.media, "La media: " + miles(c.media)] : null;
      return '<div class="dp-caja">' + barra(k < 3 ? "Según salieron" : "De menor a mayor", "cada barra, una medida") + '<div class="dp-barras">' +
        xs.map((x, i) => '<u class="' + (i >= van ? "aun" : x > techo ? "rota" : k < 2 && i === van - 1 || k === 3 && i === medio ? "ult" : "") + '" style="height:' + alto(x) + '%"></u>').join("") +
        (fuera ? '<span class="dp-tope">' + (c.mayor > techo ? "la más alta, " + miles(c.mayor) + " ns: no cabe" : "") + "</span>" : "") +
        (linea ? '<div class="dp-raya" style="bottom:calc((100% - 28px) * ' + alto(linea[0]) / 100 + ')"><span>' + linea[1] + "</span></div>" : "") + "</div>" +
        '<div class="dp-pie"><span>' + (k < 3 ? "la primera" : "la más rápida") + "</span><span>" + (k < 3 ? "la " + n : "la más lenta") + "</span></div>" +
        '<div class="dp-cifras">' + [["La primera", c.ns[0], 0], ["La mediana", c.mediana, 3], ["La media", c.media, 4], ["La más lenta", c.mayor, 2]].map(([t, x, desde]) => '<div class="' + (k < desde ? "aun" : t === "La mediana" ? "vale" : "") + '"><i>' + t + "</i><b>" + miles(x) + " ns</b></div>").join("") + "</div></div>";
    } },
  tandas: {
    opciones: () => ["1", "2", "4", "8"].map(n => n + (n === "1" ? " carril" : " carriles")), claves: ["1", "2", "4", "8"], empieza: 2,
    pasos(D, o) { return D.corridas[this.claves[o]].length; },
    datos(D, o, k) { const n = this.claves[o], cs = D.corridas[n], c = cs[k]; return { ancho: c.ancho, desde: c.desde, hasta: c.desde + c.ancho - 1, n, llamadas: cs.length }; },
    nota(D, o, k) { const n = +this.claves[o], cs = D.corridas[n], c = cs[k], d = this.datos(D, o, k), fin = k === cs.length - 1;
      return (c.ancho === 1 ? (n === 1 ? "De uno en uno, como un bucle normal: el " + c.desde + "." : "Ya no llenan una tanda. `vectorize` llama con `ancho` igual a **1**, para el " + c.desde + ".") : "Llama a `tanda` con `ancho` igual a **" + c.ancho + "**: del " + d.desde + " al " + d.hasta + ", de una vez.") + (fin ? " Y ya están los diez: han hecho falta **" + cs.length + " llamadas**." : ""); },
    pinta(D, o, k) {
      const n = this.claves[o], cs = D.corridas[n], c = cs[k];
      return '<div class="dp-dos"><div class="dp-caja">' + barra("La lista v", "llamada " + (k + 1) + " de " + cs.length) + '<div class="dp-celdas">' + D.lista.map((x, i) => '<span class="' + (i >= c.desde && i < c.desde + c.ancho ? "lee" : i < c.desde ? "hecha" : "") + '"><b>' + x + "</b><i>" + i + "</i></span>").join("") + '</div><div class="dp-marcador"><div><i>ancho, esta vez</i><b>' + c.ancho + "</b></div><div><i>suma, hasta aquí</i><b>" + c.suma + "</b></div></div></div>" +
        '<div class="dp-caja">' + barra("En la pantalla", "vectorize[" + n + "]") + '<div class="dp-lineas">' + cs.map((x, i) => '<p class="' + (i > k ? "aun" : i === k ? "ahora" : "") + '">tanda de ' + x.ancho + " desde el " + x.desde + "</p>").join("") + "</div></div></div>";
    } },
  hilos: {
    pasos: () => 3,
    datos: D => ({ uno: ms(D.modos[0].total), dos: ms(D.modos[1].total), tres: ms(D.modos[2].total), libre: ms(D.modos[1].total - Math.min(...[0, 1].map(h => Math.max(...D.modos[1].trozos.filter(t => t.hilo === h).map(t => t.a))))) }),
    pinta(D, o, k) {
      const T = Math.ceil(D.modos[0].total / 1000) * 1000, pc = x => x / T * 100;
      const titulos = ["Uno detrás de otro", "parallelize(trozo, 8)", "parallelize(trozo, 8, 8)"];
      return '<div class="dp-caja">' + barra("Quién hace cada trozo, y cuándo", "ocho trozos, del 0 al 7") + '<div class="dp-gantt">' + D.modos.map((m, j) => { const hs = j ? [0, 1] : [0];
        return "<h5" + (j > k ? ' class="aun"' : "") + "><span>" + (j ? "<code>" + titulos[j] + "</code>" : titulos[j]) + "</span><span>" + (j > k ? "" : ms(m.total)) + "</span></h5>" + hs.map(h => '<div class="dp-pista" aria-label="hilo ' + h + '">' + (j > k ? "" : m.trozos.filter(t => t.hilo === h).map(t => '<b class="' + (h ? "otro" : "") + '" style="left:' + pc(t.de) + "%;width:" + pc(t.a - t.de) + '%">' + t.k + "</b>").join("")) + "</div>").join(""); }).join("") +
        '<div class="dp-regla">' + [0, 10, 20, 30].map(x => '<span style="left:' + pc(x * 1000) + '%">' + x + (x ? " ms" : "") + "</span>").join("") + '</div></div></div>';
    } },
  carrera: {
    ritmo: 2200, pasos: D => D.eventos.length + 1,
    datos: (D, o, k) => ({ antes: miles(D.antes), sumas: D.sumas, van: D.eventos.at(-1).valor - D.antes, final: D.eventos.at(-1).valor }),
    nota(D, o, k) {
      if (!k) return "El contador va por **" + D.antes + "**. Los dos hilos van a sumarle uno, varias veces.";
      const e = D.eventos[k - 1], antes = k > 1 ? D.eventos.slice(0, k - 1).filter(x => x.que === "escribe").at(-1) : null, caja = antes ? antes.valor : D.antes, quien = e.hilo ? "El azul" : "El vino";
      if (e.que === "lee") { const otro = D.eventos.slice(0, k - 1).filter(x => x.hilo !== e.hilo).at(-1); return quien + " lee **" + e.valor + "**." + (otro && otro.que === "lee" ? " El otro también tiene un " + otro.valor + " en la mano, y todavía no ha escrito." : " Se lo lleva para sumarle uno."); }
      const fin = k === D.eventos.length; return quien + " escribe **" + e.valor + "**." + (e.valor === caja ? " ¡Pero ya ponía " + caja + "! Esta suma **se ha perdido**." : " Ha sumado uno.") + (fin ? " En total, " + D.sumas + " sumas hechas y el contador solo ha subido " + (e.valor - D.antes) + "." : "");
    },
    pinta(D, o, k) {
      const ev = D.eventos.slice(0, k), e = ev.at(-1), w = ev.filter(x => x.que === "escribe"), caja = w.length ? w.at(-1).valor : D.antes;
      const mano = h => { const u = ev.filter(x => x.hilo === h).at(-1); return !u ? ["–", "todavía nada"] : u.que === "lee" ? [u.valor, "leído; va a escribir " + (u.valor + 1)] : [u.valor, "escrito"]; };
      const col = h => { const [v, t] = mano(h); return '<div class="' + (e && e.hilo === h ? "activa" : "") + '"><h5>' + (h ? "Hilo azul" : "Hilo vino") + "</h5><b>" + v + "</b><i>" + t + "</i></div>"; };
      return '<div class="dp-caja">' + barra("Dos hilos, un contador", k ? "a los " + e.ns + " ns" : "antes de empezar") + '<div class="dp-mesa">' + col(0) + '<div class="caja"><h5>El contador</h5><b class="' + (e && e.que === "escribe" ? "nueva" : "") + '">' + caja + "</b><i>lo ven los dos</i></div>" + col(1) + '</div><div class="dp-marcador"><div><i>sumas hechas</i><b>' + w.length + "</b></div><div><i>lo que ha subido el contador</i><b>" + (caja - D.antes) + "</b></div></div></div>";
    } },
  lineas: {
    ritmo: 260, opciones: () => ["Por filas", "Por columnas"], salta: true, pasos: D => D.filas * D.columnas,
    orden: (D, o) => Array.from({ length: D.filas * D.columnas }, (_, i) => o ? (i % D.filas) * D.columnas + Math.floor(i / D.filas) : i),
    datos(D, o, k) { return { cambios: this.cambios(D, o, k) }; },
    cambios(D, o, k) { const s = this.orden(D, o).slice(0, k + 1).map(i => D.lineas[i]); return s.filter((l, i) => !i || s[i - 1] !== l).length; },
    nota(D, o, k) { const s = this.orden(D, o), nueva = !k || D.lineas[s[k]] !== D.lineas[s[k - 1]], c = this.cambios(D, o, k), fin = k === s.length - 1;
      return fin ? "Las 96 casillas, leídas. Se ha cambiado de línea **" + c + " veces**." + (o ? " Una por casilla." : " Una por cada ocho casillas.") : nueva ? "Hace falta otra línea. Llega entera, con sus ocho casillas." + (o && k ? " Y de las ocho, solo se usa una." : "") : "Esta casilla ya había llegado con la línea. Sale gratis."; },
    pinta(D, o, k) {
      const s = this.orden(D, o), ya = new Set(s.slice(0, k)), a = s[k];
      return '<div class="dp-caja">' + barra("Una matriz de " + D.filas + " filas y " + D.columnas + " columnas", "casilla " + (k + 1) + " de " + s.length) + '<div class="dp-rejilla" style="grid-template-columns:repeat(' + D.columnas + ',minmax(0,1fr))">' + s.map((_, i) => '<b class="' + (i === a ? "ahora" : (ya.has(i) ? "vista" : D.lineas[i] % 2 ? "par" : "") + (D.lineas[i] === D.lineas[a] ? " linea" : "")) + '"></b>').join("") +
        '</div><div class="dp-marcador"><div><i>casillas leídas</i><b>' + (k + 1) + "</b></div><div><i>cambios de línea</i><b>" + this.cambios(D, o, k) + "</b></div></div></div>";
    } },
  escalera: {
    pasos: () => 4, tramos: [[8, 32], [64, 1024], [2048, 8192], [16384, 131072]],
    datos: () => ({}),
    pinta(D, o, k) {
      const T = Math.max(...D.escalera.map(e => e.ns)), [a, b] = this.tramos[k];
      return '<div class="dp-caja">' + barra("Lo que ocupa la lista", "lo que tarda cada lectura") + '<div class="dp-esc">' + D.escalera.map(e => { const c = e.kb > b ? "aun" : e.kb >= a ? "hoy" : ""; return '<span class="' + c + '">' + (e.kb < 1024 ? e.kb + " KB" : e.kb / 1024 + " MB") + '</span><div class="' + c + '"><u style="width:calc((100% - 74px) * ' + e.ns / T + ')"></u>' + miles(e.ns) + " ns</div>"; }).join("") + "</div></div>";
    } },
  frontera: {
    pasos: D => D.pasos.length, datos: () => ({}),
    pinta(D, o, k) {
      const p = D.pasos[k], vs = D.pasos.filter(x => x.nombre), van = D.pasos.slice(0, k + 1).filter(x => x.nombre).length, sale = p.nombre ? "" : p.valor;
      return '<div class="dp-caja">' + barra("Mojo", "línea " + p.linea, true) + '<pre class="dp-cod">' + D.codigo.split("\n").map((l, i) => '<span class="' + (i + 1 === p.linea ? "activa" : "") + '"><i>' + (i + 1) + "</i>" + (esc(l) || " ") + "</span>").join("") + '</pre></div><div class="dp-front"><h5>En Mojo</h5><h5 class="m"></h5><h5 class="py">En Python</h5>' +
        vs.map((x, i) => { const c = i >= van ? " aun" : i === van - 1 && p.nombre ? " nueva" : "", obj = x.tipo === "PythonObject"; return '<div class="' + c + '"><b>' + esc(x.nombre) + (obj ? "" : " = " + esc(x.valor)) + "</b><i>" + esc(x.tipo) + '</i></div><div class="fl' + (obj ? c : "") + '"><span>' + (obj ? "→" : "") + '</span></div><div class="' + (obj ? c : "") + '">' + (obj ? "<b>" + esc(x.valor) + "</b><i>" + esc(x.clase) + "</i>" : "") + "</div>"; }).join("") + '</div><div class="dp-caja" style="margin-top:12px">' + barra("En la pantalla", "") + '<div class="dp-lineas" style="min-height:0">' + (sale || "&nbsp;") + "</div></div>";
    } },
  comparar: {
    pasos: D => D.primos.length, datos: () => ({}),
    nota(D, o, k) { const x = D.primos[k], z = x.python / x.mojo; return "Primos que hay antes de " + miles(x.n) + ": **" + miles(x.hay) + "**. Mojo tarda **" + (z < 10 ? miles(z.toFixed(1).replace(/\.0$/, "")) : Math.round(z)) + " veces menos**." + (k === 0 ? " Aquí casi no hay nada que calcular: lo que se ve es, sobre todo, lo que cuesta llamar." : k === D.primos.length - 1 ? " Un viaje largo, y muchísimo trabajo a la llegada." : ""); },
    pinta(D, o, k) { const x = D.primos[k]; return '<div class="dp-caja">' + barra("primos(" + miles(x.n) + ")", "lo que tarda una llamada") + '<div class="dp-carrera"><span>Python</span><div><u style="width:calc((100% - 84px) * 1)"></u>' + tiempo(x.python) + '</div><span>Mojo</span><div class="m"><u style="width:calc((100% - 84px) * ' + x.mojo / x.python + ')"></u>' + tiempo(x.mojo) + "</div></div></div>"; } },
  gpu: {
    pasos: () => 4, datos: () => ({}),
    pinta(D, o, k) {
      const t = h => k === 0 ? ["hilo " + h.hilo, ""] : k === 1 ? [h.bloque + " · 4 + " + h.hilo, "i = " + h.i] : k === 2 ? [h.c === "-" ? "i = " + h.i : "i = " + h.i, h.c === "-" ? "nada" : +h.a + " y " + +h.b] : ["c[" + h.i + "]", h.c === "-" ? "nada" : h.c];
      return '<div class="dp-caja">' + barra("4 bloques de 4 hilos", ["cada hilo sabe quién es", "y calcula su sitio", "lee sus dos números", "y escribe la suma"][k]) + '<div class="dp-tarj">' + Array.from({ length: D.bloques }, (_, b) => "<div><h5>Bloque " + b + "</h5>" + D.hilos.filter(h => h.bloque === b).map(h => { const [x, y] = t(h); return '<p class="' + (k > 1 && h.c === "-" ? "nada" : k ? "on" : "") + '"><span>' + x + "</span><b>" + (y || " ") + "</b></p>"; }).join("") + "</div>").join("") + "</div></div>";
    } },
};

function pintaTodo(D, C, el, clave) {
  const T = TIPOS[C.tipo], ops = T.opciones ? T.opciones(D) : [], notas = C.notas || [];
  el.innerHTML = "<style>" + ESTILOS + '</style><div class="dp" tabindex="-1"><div class="dp-cab"><span class="dp-tit"></span><span class="dp-etq"></span></div><p class="dp-idea"></p>' +
    (ops.length ? '<div class="dp-elige" role="group" aria-label="Elige">' + ops.map((t, i) => '<button type="button" class="dp-b" data-o="' + i + '">' + t + "</button>").join("") + "</div>" : "") +
    '<div class="dp-mandos"><button type="button" class="dp-b dp-atras" aria-label="Paso anterior">◀</button><button type="button" class="dp-b prim dp-sigue">Paso ▶</button><button type="button" class="dp-b dp-play">Reproducir</button>' + (T.salta ? '<button type="button" class="dp-b dp-fin">Al final</button>' : "") + '<button type="button" class="dp-b dp-proy" title="Pantalla completa, para clase">Proyectar</button><span class="dp-cuenta"></span></div><p class="dp-narr" aria-live="polite"></p><div class="dp-escena"></div></div>';
  const q = s => el.querySelector(s), raiz = q(".dp");
  q(".dp-tit").textContent = C.titulo || ""; q(".dp-etq").textContent = C.etiqueta || ""; q(".dp-idea").innerHTML = md(C.idea || "");
  let { k, o } = MEMO.get(clave) || { k: 0, o: T.empieza || 0 }, timer = null;
  function pinta() {
    const N = T.pasos(D, o), d = T.datos(D, o, k); let nota = T.nota ? T.nota(D, o, k) : notas[k] || "";
    if (Array.isArray(nota)) nota = nota[o];
    q(".dp-narr").innerHTML = md(nota.replace(/\{(\w+)\}/g, (m, n) => n in d ? d[n] : m));
    q(".dp-escena").innerHTML = T.pinta(D, o, k);
    q(".dp-cuenta").textContent = "Paso " + (k + 1) + " de " + N; q(".dp-atras").disabled = k === 0; q(".dp-sigue").disabled = k === N - 1;
    el.querySelectorAll("[data-o]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.o === o)));
    MEMO.set(clave, { k, o });
  }
  const para = () => { clearInterval(timer); timer = null; q(".dp-play").textContent = "Reproducir"; };
  const avanza = () => { if (k < T.pasos(D, o) - 1) k++; pinta(); };
  q(".dp-sigue").addEventListener("click", () => { para(); avanza(); });
  q(".dp-atras").addEventListener("click", () => { para(); if (k) k--; pinta(); });
  if (T.salta) q(".dp-fin").addEventListener("click", () => { para(); k = T.pasos(D, o) - 1; pinta(); });
  el.querySelectorAll("[data-o]").forEach(b => b.addEventListener("click", () => { para(); o = +b.dataset.o; if (C.tipo !== "medidas") k = 0; pinta(); }));
  q(".dp-play").addEventListener("click", () => { if (timer) return para(); if (k === T.pasos(D, o) - 1) { k = 0; pinta(); } q(".dp-play").textContent = "Pausa"; timer = setInterval(() => { avanza(); if (k === T.pasos(D, o) - 1) para(); }, T.ritmo || 2800); });
  const proy = q(".dp-proy");
  if (!document.fullscreenEnabled || !raiz.requestFullscreen) proy.remove();
  else proy.addEventListener("click", () => { document.fullscreenElement || (raiz.getRootNode() || {}).fullscreenElement ? document.exitFullscreen() : raiz.requestFullscreen().then(() => raiz.focus()).catch(() => {}); });
  raiz.addEventListener("keydown", e => { if (e.ctrlKey || e.metaKey || e.altKey) return; if (e.key === "ArrowRight") { e.preventDefault(); q(".dp-sigue").click(); } if (e.key === "ArrowLeft") { e.preventDefault(); q(".dp-atras").click(); } });
  pinta(); return para;
}
function render({ model, el }) {
  const g = n => model.get(n), archivo = g("archivo"), C = { tipo: g("tipo"), titulo: g("titulo"), etiqueta: g("etiqueta"), idea: g("idea"), notas: g("notas") }, clave = archivo + C.tipo;
  if (DATOS.has(archivo)) return pintaTodo(DATOS.get(archivo), C, el, clave);
  el.textContent = "Cargando el visualizador…"; let limpia = null;
  fetch(new URL("../" + archivo, import.meta.url)).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(D => { DATOS.set(archivo, D); limpia = pintaTodo(D, C, el, clave); }).catch(e => { el.textContent = "No se ha podido cargar el visualizador (" + archivo + "): " + e.message; });
  return () => { if (limpia) limpia(); };
}
export default { render };
