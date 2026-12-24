// datos.mjs · Visualizador de Mojo de AC Institut (anywidget para MyST / Jupyter Book 2)
// Recorre un programa línea a línea y enseña cada dato: su nombre, su tipo, los bytes que ocupa y lo que vale.
// Hay una caja por función; la que está en marcha va en vino. Si el programa no compila, señala la línea y traduce el mensaje.
// No calcula nada: los valores son los que vio el depurador de Mojo (datos/trazas/*.json, los escribe herramientas/trazar.py).
// Cada paso enseña lo que hay DESPUÉS de ejecutar la línea marcada.
// Directiva: {"archivo":"datos/trazas/02-variables-1.json","titulo":"…","etiqueta":"…","idea":"…",
//             "notas":{"6":["primera vez {x}","siguientes {x}"],"4fin":"al salir del bucle"},   {x} se cambia por el valor real de x
//             "bits":true,                      enseña también los bits de los enteros de un byte
//             "monton":true,                    enseña aparte la memoria de las listas, y de quién es cada bloque
//             "muertes":true,                   dice cuándo deja de existir cada dato
//             "tabla":true,                     enseña en qué casilla de su tabla guarda un diccionario cada nombre
//             "desde":12,                       esconde las líneas anteriores del programa (ya explicadas en el texto)
//             "traduce":"lo que quiere decir el error"}                                         solo si no compila

const ESTILOS = `
.dt{
  --acento:#7A1F36; --suave:#F6F0EE; --oscuro:#5A1628; --banda:#5E5E5E; --filete:#9A9A9A; --fila:#D4D4D4; --fondo:#F4F4F4; --sub:#333; --tinta:#111;
  --titulo:"Montserrat","Helvetica Neue",Arial,sans-serif; --texto:"Arimo","Liberation Sans",Arial,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  font:400 15px/1.55 var(--texto); color:var(--tinta); background:#fff; container-type:inline-size;
  display:flex; flex-direction:column; gap:16px; padding:16px; border:1px solid var(--fila); border-radius:10px; margin:1.25rem 0;
}
.dt *{ box-sizing:border-box; } .dt p{ margin:0; }
.dt-cab{ display:flex; justify-content:space-between; align-items:baseline; gap:10px; flex-wrap:wrap; }
.dt-tit{ font:700 18px/1.2 var(--titulo); }
.dt-etq{ font:600 12px/1 var(--titulo); color:var(--acento); border:1.5px solid var(--acento); border-radius:6px; padding:5px 8px; }
.dt-idea{ color:var(--sub); max-width:72ch; }
.dt-mandos{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.dt-b{ font:600 14px/1 var(--titulo); color:var(--tinta); background:#fff; border:1px solid var(--tinta); border-radius:999px; padding:10px 15px; cursor:pointer; }
.dt-b:hover{ background:var(--suave); } .dt-b:focus-visible{ outline:3px solid var(--acento); outline-offset:2px; }
.dt-b.prim{ background:var(--acento); border-color:var(--acento); color:#fff; } .dt-b.prim:hover{ background:var(--oscuro); }
.dt-b:disabled{ opacity:.35; cursor:default; }
.dt-cuenta{ font:600 13px var(--titulo); color:var(--banda); }
.dt-toggle{ font:400 14px var(--texto); display:inline-flex; gap:6px; align-items:center; margin-left:auto; }
.dt-escena{ display:grid; gap:12px; align-items:start; grid-template-columns:minmax(0,1.1fr) minmax(0,1fr); grid-template-areas:"co me" "na me" "sa me"; grid-template-rows:auto auto 1fr; }
.dt-cod{ grid-area:co; } .dt-mem{ grid-area:me; display:flex; flex-direction:column; gap:12px; min-width:0; } .dt-narr{ grid-area:na; } .dt-pan{ grid-area:sa; }
@container (max-width:600px){ .dt-escena{ grid-template-columns:minmax(0,1fr); grid-template-areas:"co" "na" "me" "sa"; grid-template-rows:none; } .dt-toggle{ margin-left:0; flex-basis:100%; } }
.dt-caja{ border:2px solid var(--tinta); background:#fff; min-width:0; }
.dt-barra{ background:var(--acento); color:#fff; padding:7px 12px; font:600 13px/1.25 var(--titulo); display:flex; justify-content:space-between; gap:8px; }
.dt-barra span:last-child{ font-weight:500; text-align:right; }
.dt-barra.negro{ background:var(--tinta); }
pre.dt-codigo{ margin:0; font:400 13.5px/1.75 var(--mono); overflow:auto; max-height:min(420px,56vh); position:relative; background:var(--fondo); padding:6px 0; border:0; border-radius:0; color:var(--tinta); }
.dt .ln{ display:flex; white-space:pre; padding-right:12px; min-width:max-content; }
.dt .ln .no{ width:2.4ch; flex:none; text-align:right; color:var(--banda); margin:0 12px 0 8px; }
.dt .ln.activa{ background:color-mix(in srgb,var(--acento) 20%,#fff); } .dt .ln.activa .no{ color:var(--tinta); font-weight:600; }
.dt .ln.espera{ box-shadow:inset 4px 0 0 var(--filete); }
.dt .kw{ color:var(--acento); font-weight:600; } .dt .cl{ color:#2B4C8C; font-weight:500; }
.dt .aqui{ text-decoration:underline wavy var(--acento); text-decoration-thickness:1.5px; text-underline-offset:4px; font-weight:600; }
.dt-narr{ min-height:6em; padding:10px 12px; background:var(--suave); }
.dt-narr code, .dt-idea code, .dt-dice code{ font:500 13.5px var(--mono); background:#fff; color:var(--tinta); padding:0 3px; border-radius:3px; }
.dt-fun{ border:2px solid var(--tinta); background:#fff; }
.dt-fun.marcha{ border-color:var(--acento); }
.dt-fun.quieta{ border:2px dashed var(--fila); } .dt-fun.quieta .dt-barra{ background:var(--fondo); color:var(--banda); }
.dt-datos{ display:flex; flex-direction:column; }
.dt-dato{ display:grid; grid-template-columns:minmax(0,1fr) auto; gap:2px 10px; align-items:center; padding:9px 12px; border-top:1px solid var(--fila); }
.dt-dato:first-child{ border-top:0; }
.dt-dato > b{ font:600 14px/1.2 var(--mono); }
.dt-dato > i{ font:400 13px/1.2 var(--texto); color:var(--banda); font-style:normal; grid-row:2; }
.dt-dato > i code{ font:500 13px var(--mono); color:#2B4C8C; background:none; padding:0; }
.dt-valor{ display:grid; place-items:center; min-height:44px; grid-row:1 / span 2; grid-column:2; justify-self:end; font:600 15px/1.25 var(--mono); min-width:58px; max-width:100%; text-align:center; padding:8px 10px; border:1.5px solid var(--tinta); background:#fff; overflow-wrap:anywhere; }
.dt-dato.nueva .dt-valor{ border-color:var(--acento); background:color-mix(in srgb,var(--acento) 18%,#fff); }
.dt-dato.aun > b, .dt-dato.aun > i, .dt-dato.aun > i code{ color:#767676; } .dt-dato.aun .dt-valor{ border:1.5px dashed var(--fila); color:transparent; }
.dt-dato.ancha .dt-valor{ grid-row:3; grid-column:1 / -1; justify-self:start; margin-top:4px; }
.dt-bytes{ grid-column:1 / -1; display:flex; gap:3px; margin-top:5px; align-items:center; }
.dt-bytes u{ width:9px; height:9px; background:var(--acento); text-decoration:none; } .dt-dato.aun .dt-bytes u{ background:var(--fila); }
.dt-bits{ grid-column:1 / -1; display:flex; gap:3px; margin-top:6px; font:600 13px/1 var(--mono); }
.dt-bits s{ text-decoration:none; width:24px; height:26px; display:grid; place-items:center; border:1.5px solid var(--filete); } .dt-bits s.uno{ background:var(--acento); border-color:var(--acento); color:#fff; }
.dt-dato.aun .dt-bits s{ color:transparent; border-color:var(--fila); background:none; }
.dt-dato.ida > b, .dt-dato.muerta > b{ text-decoration:line-through; color:var(--banda); }
.dt-dato.ida .dt-valor, .dt-dato.muerta .dt-valor{ border:1.5px dashed var(--filete); background:none; color:var(--banda); font:600 13px/1.3 var(--titulo); }
.dt-dato.ida.nueva .dt-valor, .dt-dato.muerta.nueva .dt-valor{ border-color:var(--acento); color:var(--acento); }
.dt-dato.ida .dt-bytes u, .dt-dato.muerta .dt-bytes u{ background:var(--fila); }
.dt-flecha{ display:inline-flex; align-items:center; gap:6px; } .dt-letra{ flex:none; display:inline-grid; place-items:center; min-width:24px; height:24px; padding:0 4px; background:var(--tinta); color:#fff; font:700 13px/1 var(--titulo); }
.dt-pres{ grid-column:1 / -1; font:600 12.5px/1.3 var(--titulo); color:var(--acento); margin-top:4px; }
.dt-monton{ border:2px solid var(--tinta); background:#fff; }
.dt-bloque{ padding:10px 12px; border-top:1px solid var(--fila); display:grid; grid-template-columns:auto minmax(0,1fr); gap:6px 10px; align-items:center; } .dt-bloque:first-child{ border-top:0; }
.dt-bloque p{ font-size:14px; line-height:20px; min-height:40px; display:flex; align-items:center; } .dt-bloque.libre p{ color:var(--banda); } .dt-bloque.libre .dt-letra{ background:#fff; color:var(--banda); box-shadow:inset 0 0 0 1.5px var(--filete); }
.dt-celdas{ grid-column:1 / -1; display:flex; flex-wrap:wrap; gap:4px; } .dt-celdas b{ min-width:44px; height:32px; padding:0 6px; display:grid; place-items:center; font:600 14px/1 var(--mono); border:1.5px solid var(--tinta); background:#fff; }
.dt-celdas b.nueva{ border-color:var(--acento); background:color-mix(in srgb,var(--acento) 18%,#fff); } .dt-bloque.libre .dt-celdas b{ border:1.5px dashed var(--fila); color:transparent; }
.dt-fichas{ grid-column:1 / -1; display:grid; grid-template-columns:auto minmax(0,1fr); gap:4px; margin-top:4px; justify-self:start; }
.dt-fichas span{ font:500 13px/1.2 var(--mono); padding:7px 10px 7px 0; color:var(--sub); } .dt-fichas b{ font:600 14px/1.2 var(--mono); padding:7px 12px; border:1.5px solid var(--tinta); background:#fff; min-width:58px; text-align:center; overflow-wrap:anywhere; }
.dt-fichas b.nueva{ border-color:var(--acento); background:color-mix(in srgb,var(--acento) 18%,#fff); }
.dt-dato.aun .dt-fichas span{ color:#767676; } .dt-fichas .no-hay{ color:transparent; } .dt-fichas b.no-hay, .dt-dato.aun .dt-fichas b{ border:1.5px dashed var(--fila); color:transparent; background:none; }
.dt-dato.ida .dt-fichas, .dt-dato.muerta .dt-fichas{ display:none; }
.dt-tabla{ display:grid; grid-template-columns:repeat(8,minmax(0,1fr)); gap:4px; padding:12px; } .dt-tabla div{ border:1.5px solid var(--fila); height:48px; display:flex; flex-direction:column; align-items:center; justify-content:center; font:600 12.5px/1.2 var(--mono); min-width:0; overflow:hidden; }
.dt-tabla div i{ font:400 11px/1.2 var(--texto); color:var(--banda); font-style:normal; } .dt-tabla .llena{ border-color:var(--tinta); } .dt-tabla .llena.nueva{ border-color:var(--acento); background:color-mix(in srgb,var(--acento) 18%,#fff); }
.dt-cuenta-hash{ padding:0 12px 12px; font-size:14px; line-height:20px; min-height:52px; }
.dt-nada{ padding:10px 12px; color:var(--banda); font-size:14px; }
.dt-sal{ margin:0; padding:10px 14px; background:#fff; border:0; font:500 13.5px/1.6 var(--mono); white-space:pre-wrap; overflow-wrap:anywhere; color:var(--tinta); }
.dt-tapado{ padding:14px; margin:12px; border:1.5px dashed var(--filete); color:var(--sub); text-align:center; font:600 14px var(--titulo); border-radius:6px; }
.dt-dice{ padding:12px 14px; display:flex; flex-direction:column; gap:10px; }
.dt-dice .orig{ font:500 13.5px/1.5 var(--mono); overflow-wrap:anywhere; } .dt-dice .es{ border-left:4px solid var(--acento); padding-left:12px; }
.dt.falla .dt-escena{ grid-template-columns:minmax(0,1fr); grid-template-areas:"co" "me" "sa"; }
.dt:fullscreen{ overflow:auto; margin:0; border-radius:0; font-size:19px; padding:24px 32px; }
.dt:fullscreen pre.dt-codigo{ font-size:20px; max-height:none; } .dt:fullscreen .dt-valor{ font-size:21px; } .dt:fullscreen .dt-dato > b{ font-size:19px; } .dt:fullscreen .dt-dato > i{ font-size:16px; }
.dt:fullscreen .dt-sal{ font-size:18px; } .dt:fullscreen .dt-tit{ font-size:26px; }
`;

const PLANTILLA = `
<div class="dt" tabindex="-1">
  <div class="dt-cab"><span class="dt-tit"></span><span class="dt-etq"></span></div>
  <p class="dt-idea"></p>
  <div class="dt-mandos">
    <button type="button" class="dt-b dt-atras" aria-label="Paso anterior">◀</button>
    <button type="button" class="dt-b prim dt-sigue">Paso ▶</button>
    <button type="button" class="dt-b dt-play">Reproducir</button>
    <button type="button" class="dt-b dt-proy" title="Pantalla completa, para clase">Proyectar</button>
    <span class="dt-cuenta"></span>
    <label class="dt-toggle"><input type="checkbox" class="dt-pred"> Modo predicción</label>
  </div>
  <div class="dt-escena">
    <div class="dt-caja dt-cod"><div class="dt-barra"><span>Mojo</span><span class="dt-donde"></span></div><pre class="dt-codigo"></pre></div>
    <p class="dt-narr" aria-live="polite"></p>
    <div class="dt-mem"></div>
    <div class="dt-caja dt-pan"><div class="dt-barra negro"><span>En la pantalla</span><span></span></div><pre class="dt-sal"></pre></div>
  </div>
</div>`;

const BYTES = { Int: 8, Float64: 8, Bool: 1, Int8: 1, UInt8: 1, String: 24, Lista: 24, Dict: 64, Optional: 16 };   // size_of de cada tipo en Mojo 1.3
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const md = t => String(t).split("`").map((s, i) => i % 2 ? "<code>" + esc(s) + "</code>" : esc(s).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>")).join("");
const CLAVES = /("[^"]*")|\b(def|var|for|in|if|elif|else|while|return|raises|try|except|break|continue|struct|trait|comptime|from|import|and|or|not|True|False)\b/g;
const colorea = l => l.split(/("[^"]*")/).map((t, i) => i % 2 ? '<span class="cl">' + esc(t) + "</span>" : esc(t).replace(CLAVES, (m, a, k) => k ? '<span class="kw">' + k + "</span>" : m)).join("");
const uno = (x, tipo) => typeof x === "boolean" ? (x ? "True" : "False") : tipo === "Float64" && Number.isInteger(x) ? x + ".0" : String(x);   // como lo escribe Mojo
const suelto = (v, t) => t === "String" ? '"' + v + '"' : uno(v, t);
const parejas = x => x.clase === "objeto" ? Object.entries(x.campos).map(([n, v]) => [n, suelto(v.valor, v.tipo)]) : x.pares.map(([a, b]) => [typeof a === "string" ? '"' + a + '"' : String(a), typeof b === "string" ? '"' + b + '"' : String(b)]);
const valor = x => x.clase === "opcional" ? (x.hay ? "hay valor" : "None") : x.clase === "objeto" || x.clase === "dicc" ? parejas(x).map(p => p.join(": ")).join(", ") : x.clase === "texto" ? '"' + x.valores[0] + '"' : x.clase === "lista" ? "[" + x.valores.map(v => suelto(v, x.tipo)).join(", ") + "]" : uno(x.valores[0], x.tipo);
const tipoDe = x => x.clase === "lista" ? "List[" + x.tipo + "]" : x.tipo;
const MEMO = new Map(), DATOS = new Map();   // el tema de MyST puede volver a montar el visualizador: el paso se guarda aquí

function funciones(codigo) {                 // [{nombre, desde, hasta, vars:[…]}] en el orden del programa; los métodos, como «Hucha.mete»
  const L = codigo.split("\n"), F = [], sang = t => t.length - t.trimStart().length; let tipo = "";
  L.forEach((t, i) => {
    let m;
    if ((m = /^struct (\w+)/.exec(t))) tipo = m[1]; else if (/^\S/.test(t)) tipo = "";
    if ((m = /^(\s*)def (\w+)(?:\[.*?\])?\((.*)\).*:$/.exec(t))) {
      const s = m[1].length, k = L.findIndex((x, j) => j > i && x.trim() && sang(x) <= s);
      F.push({ nombre: (s ? tipo + "." : "") + m[2], desde: i + 1, hasta: k < 0 ? L.length : k, vars: [...m[3].matchAll(/(?:(mut|var|out|deinit) )?(\w+)(?=:|,|$)(?:: ([^,\[]*(?:\[[^\]]*\])?))?/g)].map(a => ({ n: a[2], tipo: a[3], s: s + 4, l: i + 1, modo: a[1] || "mira" })) });
    } else if ((m = /^(\s*)(var|for)(?: ref)? (\w+)/.exec(t))) { const f = F.find(f => i + 1 >= f.desde && i + 1 <= f.hasta); if (f && !f.vars.some(v => v.n === m[3])) f.vars.push({ n: m[3], s: m[1].length + (m[2] === "for" ? 4 : 0), l: i + 1 }); }
  });
  return F.filter(f => !/__(de)?init__$/.test(f.nombre));
}

function pasosDe(D, F) {
  // El depurador se para ANTES de cada línea. El paso k enseña lo que hay después de ejecutarla: lo que se ve en la
  // parada siguiente, más lo que ya estaba y sigue en su bloque (la traza deja de apuntar una variable tras su último uso).
  const L = D.codigo.split("\n"), P = D.pasos, sal = [], visto = {}, sangria = t => t.length - t.trimStart().length;
  const deLinea = l => F.find(f => l >= f.desde && l <= f.hasta).nombre;
  const pila = p => p.pila ? [...p.pila].reverse().map((q, i, a) => ({ f: q.funcion, para: q.para, v: i === a.length - 1 ? p.variables : q.variables || {} })) : [{ f: p.linea ? deLinea(p.linea) : F.at(-1).nombre, v: p.variables }];
  // sigue a la vista si la línea está en su bloque, y si al saltar a la siguiente (sig) no se ha cerrado ese bloque
  const mantiene = (f, viejas, linea, sig) => Object.fromEntries(Object.entries(viejas).filter(([n]) => { const v = F.find(x => x.nombre === f).vars.find(v => v.n === n);
    return v.s <= sangria(L[linea - 1]) && !L.slice(v.l, sig).some(t => t.trim() && sangria(t) < v.s); }));
  let antes = [];
  for (let k = 0; k < P.length - 1; k++) {
    const sig = P[k + 1].linea;
    const linea = P[k].linea, texto = L[linea - 1], ahora = pila(P[k]), luego = P[k + 1].linea ? pila(P[k + 1]) : [{ f: ahora[0].f, v: {} }];
    const marcos = luego.map((m, i) => {
      const sigue = antes[i] && antes[i].f === m.f && i < ahora.length, suya = i < ahora.length - 1 ? P[k].pila.at(-1 - i).linea : linea;
      const queda = x => mantiene(m.f, x, suya, luego.length === 1 && sig || 0), base = sigue ? queda(antes[i].v) : {};
      const v = { ...base, ...(i < ahora.length && ahora[i].f === m.f ? queda(ahora[i].v) : {}), ...m.v };
      Object.keys(base).forEach(n => { if (base[n].ida && !new RegExp("^\\s*(var )?" + n + " = ").test(texto)) v[n] = base[n]; });   // lo dado, dado está
      // si esta línea la cambia y el depurador ya no la ve (se acaba la vuelta), mejor nada que un valor viejo
      const tocada = i === ahora.length - 1 && /^\s*(\w+) [-+*\/%]*= /.exec(texto)?.[1];
      if (tocada && v[tocada] && !v[tocada].ida && !(tocada in m.v) && sig && m.f === ahora[i].f) delete v[tocada];
      return { f: m.f, para: m.para, v };
    });
    const bucle = /^\s*(for|while) /.test(texto), dentro = sig && sig > linea && sangria(L[sig - 1]) > sangria(texto);
    visto[linea] = (visto[linea] || 0) + 1;
    sal.push({ linea, texto, marcos, espera: ahora.length > 1 ? P[k].pila[1].linea : 0, escrito: P[k + 1].escrito, vez: visto[linea], fin: bucle && !dentro });
    // Los que se han dado (a^) y los que han muerto: el depurador ya no los encuentra
    const activo = marcos[ahora.length - 1], dado = /(\w+)\^/.exec(texto);
    if (activo && activo.f === ahora.at(-1).f && dado && activo.v[dado[1]]) {
      const a = /^\s*var (\w+) = \w+\^/.exec(texto), nuevo = a ? a[1] : marcos.length > ahora.length ? marcos.at(-1).f : /(\w+)\(\w+\^\)/.exec(texto)?.[1];
      activo.v[dado[1]] = { ...activo.v[dado[1]], ida: nuevo };
    }
    marcos.forEach((m, i) => Object.entries(m.v).forEach(([n, x]) => {
      if (["objeto", "lista", "texto", "dicc"].includes(x.clase) && !x.ida && !(n in luego[i].v)) m.v[n] = { ...x, muerta: true };
    }));
    antes = marcos;
  }
  return sal;
}

function pintaTodo(D, C, el, clave) {
  el.innerHTML = "<style>" + ESTILOS + "</style>" + PLANTILLA;
  const q = s => el.querySelector(s), raiz = q(".dt"), L = D.codigo.split("\n"), notas = C.notas || {};
  q(".dt-tit").textContent = C.titulo || ""; q(".dt-etq").textContent = C.etiqueta || ""; q(".dt-idea").innerHTML = md(C.idea || "");
  const proy = q(".dt-proy");
  if (!D.pasos.length) {                                                       // no compila: se señala el sitio y se traduce
    const falla = /constraint failed: ([^\n]*)/.exec(D.error), m = falla ? [0, ...(/:(\d+):(\d+): note: call expansion/.exec(D.error).slice(1, 3)), "constraint failed: " + falla[1]] : /:(\d+):(\d+): error: ([^\n]*)/.exec(D.error), li = +m[1], col = +m[2], marca = /\n( *[~^][~^ ]*)/.exec(D.error)[1], largo = /^[~^]*/.exec(marca.slice(col - 1))[0].length || 1;
    raiz.classList.add("falla"); q(".dt-mandos").remove(); q(".dt-narr").remove();
    q(".dt-codigo").innerHTML = L.map((l, i) => i + 1 < (C.desde || 0) ? "" : '<span class="ln' + (i + 1 === li ? " activa" : "") + '"><span class="no">' + (i + 1) + "</span><span>" + (i + 1 === li ? esc(l.slice(0, col - 1)) + '<span class="aqui">' + esc(l.slice(col - 1, col - 1 + largo)) + "</span>" + esc(l.slice(col - 1 + largo)) : colorea(l) || " ") + "</span></span>").join("");
    q(".dt-donde").textContent = "no compila: línea " + li;
    q(".dt-mem").innerHTML = '<div class="dt-caja"><div class="dt-barra negro"><span>El compilador</span><span></span></div><div class="dt-dice"><p class="orig" lang="en">error: ' + esc(m[3]) + '</p><p class="es">' + md(C.traduce || "") + "</p></div></div>";
    q(".dt-sal").innerHTML = '<span style="color:#5E5E5E;font-family:Arimo,Arial,sans-serif">Nada. El programa no ha llegado a empezar.</span>';
    return () => {};
  }
  const F = funciones(D.codigo), P = pasosDe(D, F), N = P.length, tipos = {}, varios = new Set();
  P.forEach(p => p.marcos.forEach(m => Object.entries(m.v).forEach(([n, x]) => { const t = tipos[m.f + "." + n]; if (t && t.tipo !== x.tipo) varios.add(m.f + "." + n);
    if (!t || x.clase === "dicc" && x.pares.length > t.pares.length || x.clase === "objeto" && Object.keys(x.campos).length > Object.keys(t.campos).length) tipos[m.f + "." + n] = x; })));
  const mide = t => t.clase === "lista" ? BYTES.Lista : t.clase === "dicc" ? BYTES.Dict : t.clase === "objeto" ? Object.values(t.campos).reduce((a, c) => a + BYTES[c.tipo], 0) : BYTES[t.tipo];
  const suyo = x => x && !x.es && !x.ida && !x.muerta && x.bloque;                     // de quién es de verdad el bloque
  const bloques = C.monton ? [...new Set(P.flatMap(p => p.marcos.flatMap(m => Object.values(m.v).map(x => x.bloque).filter(Boolean))))].sort() : [];
  const vista = p => bloques.map(b => { const quien = p.marcos.flatMap(m => Object.entries(m.v).map(([n, x]) => ({ n, x, f: m.f }))).filter(o => o.x.bloque === b);
    const modo = o => F.find(f => f.nombre === o.f).vars.find(v => v.n === o.n).modo;
    const due = quien.find(o => modo(o) === "var" && !o.x.ida && !o.x.muerta) || quien.find(o => suyo(o.x)), pres = quien.filter(o => o !== due && o.x.es && !o.x.muerta); return { b, due, pres, modo }; });
  let k = 0, oculto = false, timer = null;
  const ya = MEMO.get(clave); if (ya) { k = ya.k; oculto = ya.oculto; q(".dt-pred").checked = ya.pred; }

  // los campos de un tipo propio o las parejas de un diccionario; los huecos se dibujan desde el principio para que nada salte
  const filasDe = (t, x, y) => { const hay = x ? parejas(x) : [], antes = new Map(y ? parejas(y) : []);
    return parejas(t).map((p, j) => { const h = hay[j]; return '<span class="' + (h || !x && t.clase === "objeto" ? "" : "no-hay") + '">' + esc((h || p)[0]) + '</span><b class="' + (!h ? "no-hay" : antes.get(h[0]) !== h[1] ? "nueva" : "") + '">' + esc((h || p)[1]) + "</b>"; }).join(""); };
  function pinta() {
    const p = P[k], ant = k ? P[k - 1].marcos : [], arriba = p.marcos.at(-1);
    q(".dt-codigo").innerHTML = L.map((l, i) => i + 1 < (C.desde || 0) ? "" : '<span class="ln' + (i + 1 === p.linea ? " activa" : i + 1 === p.espera ? " espera" : "") + '"><span class="no">' + (i + 1) + "</span><span>" + (colorea(l) || " ") + "</span></span>").join("");
    const act = q(".dt-codigo .activa"), caja = q(".dt-codigo");
    if (act && caja.scrollHeight > caja.clientHeight) caja.scrollTop = act.offsetTop - caja.clientHeight / 3;
    q(".dt-donde").textContent = "línea " + p.linea;
    let nota = (p.fin && notas[p.linea + "fin"]) || notas[p.linea] || "";
    if (Array.isArray(nota)) nota = nota[Math.min(p.vez, nota.length) - 1];
    nota = nota.replace(/\{(\w+)\}/g, (m, n) => { for (const f of [...p.marcos].reverse()) if (f.v[n]) return valor(f.v[n]); return m; });
    q(".dt-narr").innerHTML = md(oculto ? "¿Qué cambiará al ejecutar esta línea? Piénsalo y pulsa **Paso ▶**." : nota);
    q(".dt-mem").innerHTML = F.map(f => {
      const i = p.marcos.findIndex(m => m.f === f.nombre), m = p.marcos[i], marcha = m && m === arriba, va = ant.find(a => a.f === f.nombre);
      const filas = f.vars.filter(v => tipos[f.nombre + "." + v.n]).map(v => {
        const t = tipos[f.nombre + "." + v.n], x = m && m.v[v.n], y = va && va.v[v.n], b = mide(x || t), ficha = t.clase === "objeto" || t.clase === "dicc";
        const fuera = x && (x.ida ? "ida" : C.muertes && x.muerta ? "muerta" : ""), antesFuera = y && (y.ida ? "ida" : C.muertes && y.muerta ? "muerta" : "");
        const nueva = fuera ? fuera !== antesFuera : x && (!y || antesFuera || valor(x) !== valor(y) || new RegExp("^\\s*(var |for )?" + v.n + "\\b[^(]*=").test(p.texto) && marcha && !(C.monton && t.bloque));
        const alMonton = C.monton && t.clase === "lista", pone = !x ? "–" : fuera === "ida" ? "dada a " + esc(x.ida) : fuera ? "ya no existe" : alMonton ? '<span class="dt-flecha">→ <span class="dt-letra">' + x.bloque + "</span></span>" : esc(valor(x));
        const presta = v.modo && (C.monton && t.clase === "lista" || t.clase === "objeto" && !C.muertes) ? '<span class="dt-pres">' + ({ mira: "prestada, solo para mirar", mut: "prestada, y se puede cambiar", var: "es suya" })[v.modo] + "</span>" : "";
        return '<div class="dt-dato' + (x ? (nueva ? " nueva " : " ") + (fuera || "") : " aun") + (t.clase === "lista" && !alMonton ? " ancha" : "") + '"><b>' + esc(v.n) + "</b><i><code>" + esc(x ? tipoDe(x) : varios.has(f.nombre + "." + v.n) ? v.tipo : tipoDe(t)) + "</code> · " + (!x && varios.has(f.nombre + "." + v.n) ? "según qué sea" : b + (b > 1 ? " bytes" : " byte")) + "</i>" + (ficha && !fuera ? "" : '<span class="dt-valor">' + pone + "</span>") + presta + (ficha ? '<span class="dt-fichas">' + filasDe(t, x, y && !antesFuera ? y : null) + "</span>" : "") +
          (C.bits && t.bits ? '<span class="dt-bits" aria-label="bits">' + (x || t).bits.split("").map(c => '<s class="' + (x && c === "1" ? "uno" : "") + '">' + c + "</s>").join("") + "</span>" :
            '<span class="dt-bytes" aria-hidden="true">' + "<u></u>".repeat(b) + "</span>") + "</div>";
      }).join("");
      const estado = !m ? "sin llamar" : marcha ? "en marcha" : "espera";
      return '<div class="dt-fun' + (m ? marcha ? " marcha" : "" : " quieta") + '"><div class="dt-barra' + (marcha ? "" : " negro") + '"><span>' + esc(f.nombre) + (m && m.para ? " · para " + esc(m.para) : "") + "</span><span>" + (F.length > 1 ? estado : "sus datos") + '</span></div><div class="dt-datos">' +
        (oculto && marcha ? '<div class="dt-tapado">¿Qué habrá aquí?</div>' : filas || '<div class="dt-nada">No guarda ningún dato.</div>') + "</div></div>";
    }).join("") + (bloques.length ? '<div class="dt-monton"><div class="dt-barra negro"><span>El montón</span><span>las listas, por dentro</span></div>' + vista(p).map(({ b, due, pres }, i) => {
      const va = k ? vista(P[k - 1])[i].due : null, xs = due ? due.x.valores : null, hay = Math.max(...P.flatMap(z => z.marcos.flatMap(m => Object.values(m.v).filter(x => x.bloque === b).map(x => x.valores.length))));
      const ya = P.slice(0, k + 1).some(z => vista(z)[i].due);
      const dice = due ? "Es de <b>" + esc(due.n) + "</b>" + (pres.length ? ". La usa, prestada, <b>" + esc(pres[0].n) + "</b>." : ".") : ya ? "Devuelto. Ya no es de nadie." : "Todavía no se ha pedido.";
      return '<div class="dt-bloque' + (due ? "" : " libre") + '"><span class="dt-letra">' + b + '</span><p><span>' + dice + '</span></p><span class="dt-celdas">' + Array.from({ length: hay }, (_, j) => '<b class="' + (xs && xs[j] !== undefined && (!va || va.x.valores[j] !== xs[j]) ? "nueva" : "") + '">' + (xs && xs[j] !== undefined ? uno(xs[j], due.x.tipo) : "–") + "</b>").join("") + "</span></div>";
    }).join("") + "</div>" : "") + (C.tabla ? (() => {
      const d = Object.values(arriba.v).find(x => x.clase === "dicc" && x.casillas), va = k ? Object.values(P[k - 1].marcos.at(-1).v).find(x => x.clase === "dicc" && x.casillas) : null, n = (d || Object.values(tipos).find(x => x.casillas)).caben;
      const nuevos = d ? d.pares.map((q, j) => j).filter(j => !va || !va.casillas.includes(d.casillas[j])) : [], j = nuevos.at(-1);
      return '<div class="dt-monton"><div class="dt-barra negro"><span>La tabla</span><span>' + n + ' casillas</span></div><div class="dt-tabla">' + Array.from({ length: n }, (_, i) => { const q = d ? d.casillas.indexOf(i) : -1; return '<div class="' + (q < 0 ? "" : "llena" + (nuevos.includes(q) ? " nueva" : "")) + '"><i>' + i + "</i>" + (q < 0 ? "" : esc(d.pares[q][0])) + "</div>"; }).join("") +
        '</div><p class="dt-cuenta-hash">' + (j === undefined ? "" : "El número de <b>" + esc(d.pares[j][0]) + "</b> es " + d.hash[j] + ". Entre " + n + ", sobran <b>" + d.casillas[j] + "</b>.") + "</p></div>";
    })() : "");
    const total = D.salida.replace(/\n$/, "").split("\n"), van = total.slice(0, oculto ? (k ? P[k - 1].escrito : 0) : p.escrito);
    q(".dt-sal").textContent = total.map((t, j) => van[j] ?? " ").join("\n");
    MEMO.set(clave, { k, oculto, pred: q(".dt-pred").checked });
    q(".dt-cuenta").textContent = "Paso " + (k + 1) + " de " + N;
    q(".dt-atras").disabled = k === 0; q(".dt-sigue").disabled = k === N - 1 && !oculto;
  }
  const para = () => { clearInterval(timer); timer = null; q(".dt-play").textContent = "Reproducir"; };
  function avanza() { if (oculto) oculto = false; else if (k < N - 1) { k++; oculto = q(".dt-pred").checked; } pinta(); }
  q(".dt-sigue").addEventListener("click", () => { para(); avanza(); });
  q(".dt-atras").addEventListener("click", () => { para(); oculto = false; if (k) k--; pinta(); });
  q(".dt-pred").addEventListener("change", () => { oculto = false; pinta(); });
  q(".dt-play").addEventListener("click", () => {
    if (timer) return para();
    if (k === N - 1) { k = 0; pinta(); }
    q(".dt-play").textContent = "Pausa";
    timer = setInterval(() => { avanza(); if (oculto || k === N - 1) para(); }, 2600);
  });
  if (!document.fullscreenEnabled || !raiz.requestFullscreen) proy.remove();
  else proy.addEventListener("click", () => { document.fullscreenElement || (raiz.getRootNode() || {}).fullscreenElement ? document.exitFullscreen() : raiz.requestFullscreen().then(() => raiz.focus()).catch(() => {}); });
  raiz.addEventListener("keydown", e => {
    if (e.target.matches("input") || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === "ArrowRight") { e.preventDefault(); q(".dt-sigue").click(); }
    if (e.key === "ArrowLeft") { e.preventDefault(); q(".dt-atras").click(); }
  });
  pinta();
  return para;
}

function render({ model, el }) {
  const g = n => model.get(n), archivo = g("archivo"), C = Object.fromEntries(["titulo", "etiqueta", "idea", "notas", "bits", "traduce", "monton", "muertes", "desde", "tabla"].map(n => [n, g(n)]));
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
