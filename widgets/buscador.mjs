// buscador.mjs · «¿Cuántas veces sale…?» (AC Institut · anywidget para MyST / Jupyter Book 2)
// Busca en la lista que escribió Mojo: una palabra y sus veces por línea, de más a menos (datos/medidas/21-palabras.txt, lo escribe herramientas/medir.py).
// Directiva: {"archivo":"datos/medidas/21-palabras.txt","titulo":"…","etiqueta":"…","idea":"…","prueba":["quijote","sancho"]}
const ESTILOS = `
.bu{ font:400 15px/1.55 "Arimo","Liberation Sans",Arial,sans-serif; color:#111; background:#fff; border:1px solid #D4D4D4; border-radius:10px; padding:16px; margin:1.25rem 0; display:flex; flex-direction:column; gap:14px; }
.bu *{ box-sizing:border-box; } .bu p{ margin:0; } .bu-cab{ display:flex; justify-content:space-between; align-items:baseline; gap:10px; flex-wrap:wrap; font:700 18px/1.2 "Montserrat",Arial,sans-serif; } .bu-cab span:last-child{ font-weight:600; font-size:12px; line-height:1; color:#7A1F36; border:1.5px solid #7A1F36; border-radius:6px; padding:5px 8px; }
.bu label{ font:600 14px/1.3 "Montserrat",Arial,sans-serif; display:flex; flex-direction:column; gap:6px; } .bu input{ font:500 18px/1.3 "IBM Plex Mono",monospace; padding:10px 12px; border:2px solid #111; border-radius:0; background:#fff; color:#111; width:100%; max-width:22em; } .bu input:focus-visible, .bu button:focus-visible{ outline:3px solid #7A1F36; outline-offset:2px; }
.bu-prueba{ display:flex; gap:6px; flex-wrap:wrap; } .bu button{ font:600 13px/1 "Montserrat",Arial,sans-serif; background:#fff; color:#111; border:1px solid #111; border-radius:6px; padding:8px 12px; cursor:pointer; } .bu button:hover{ background:#F6F0EE; }
.bu-sal{ background:#F6F0EE; padding:12px 14px; min-height:5.6em; } .bu-sal b{ font:700 22px/1.3 "Montserrat",Arial,sans-serif; color:#7A1F36; display:block; }
`;
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])), miles = n => n < 10000 ? String(n) : String(n).replace(/\B(?=(\d{3})+$)/g, " ");
const pelada = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "");      // sin tildes ni la virgulilla de la ñ, solo para sugerir
let DATOS = null, ULTIMA = "";
function render({ model, el }) {
  const g = n => model.get(n), url = new URL("../" + g("archivo"), import.meta.url);
  el.innerHTML = "<style>" + ESTILOS + '</style><div class="bu"><div class="bu-cab"><span>' + esc(g("titulo") || "") + "</span><span>" + esc(g("etiqueta") || "") + "</span></div><p>" + esc(g("idea") || "") + '</p><label>Escribe una palabra<input type="text" autocomplete="off" autocapitalize="none" spellcheck="false"></label><div class="bu-prueba">' + (g("prueba") || []).map(p => '<button type="button">' + esc(p) + "</button>").join("") + '</div><p class="bu-sal" aria-live="polite">Cargando la lista…</p></div>';
  const caja = el.querySelector("input"), sal = el.querySelector(".bu-sal");
  const busca = () => {
    const p = caja.value.trim().toLowerCase().normalize("NFC"); ULTIMA = caja.value;
    if (!p) { sal.innerHTML = "Hay " + miles(DATOS.orden.length) + " palabras distintas esperando."; return; }
    const x = DATOS.veces.get(p);
    if (x) { sal.innerHTML = "<b>" + esc(p) + ": " + miles(x.n) + (x.n === 1 ? " vez" : " veces") + "</b>Es la número " + miles(x.puesto) + " de " + miles(DATOS.orden.length) + "."; return; }
    const parecidas = DATOS.orden.filter(q => pelada(q) === pelada(p) || q.startsWith(p)).slice(0, 6);
    sal.innerHTML = "<b>" + esc(p) + ": ninguna</b>" + (parecidas.length ? "¿Buscabas " + parecidas.map(q => "«" + esc(q) + "»").join(", ") + "?" : "Cervantes no la usa ni una vez.");
  };
  const listo = () => { caja.value = ULTIMA; caja.addEventListener("input", busca); el.querySelectorAll("button").forEach(b => b.addEventListener("click", () => { caja.value = b.textContent; busca(); })); busca(); };
  if (DATOS) return listo();
  fetch(url).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(t => {
    const orden = [], veces = new Map(); t.trimEnd().split("\n").forEach((l, i) => { const [p, n] = l.split(" "); orden.push(p); veces.set(p, { n: +n, puesto: i + 1 }); });
    DATOS = { orden, veces }; listo();
  }).catch(e => { sal.textContent = "No se ha podido cargar la lista: " + e.message; });
}
export default { render };
