#!/usr/bin/env python3
"""Vista previa del libro en una sola página (vista/index.html), sin MyST: para enseñarlo antes de publicarlo.

    pip install markdown-it-py && python3 herramientas/vista.py
"""
import json, pathlib, re, shutil, html
from markdown_it import MarkdownIt
RAIZ = pathlib.Path(__file__).resolve().parent.parent; SAL = RAIZ / "vista"
md = MarkdownIt("commonmark", {"html": True}).enable(["table"])
PARTES = [("", ["index", "00-como-leer"]), ("Primeros pasos", ["01-python", "02-variables", "03-decidir", "04-funciones"]), ("De quién es cada dato", ["05-copias", "06-prestar", "07-dar", "08-muere"]), ("Dar forma a los datos", ["09-tipos", "10-listas", "11-traits", "12-comptime"]), ("Ir deprisa", ["13-medir", "14-simd", "15-vectorizar", "16-hilos", "17-cerca"]), ("Con el resto del mundo", ["18-usar-python", "19-desde-python", "20-gpu"]), ("Proyectos", ["21-quijote", "22-mandelbrot"])]
idc = lambda f: "inicio" if f == "index" else "c-" + f
def bloques(lineas):
    """Convierte las directivas de MyST que usa el libro; el resto es Markdown."""
    sal, i, buf = [], 0, []
    def suelta():
        if buf: sal.append(md.render("\n".join(buf))); buf.clear()
    while i < len(lineas):
        l = lineas[i]
        m = re.match(r"^(`{3,}|:{3,})\{(\w+)\}\s*(.*)$", l)
        if not m:
            if re.match(r"^```", l):                       # bloque de código corriente
                j = i + 1
                while not re.match(r"^```\s*$", lineas[j]): j += 1
                buf += lineas[i:j + 1]; i = j + 1; continue
            buf.append(l); i += 1; continue
        suelta(); cierre, tipo, arg = m.groups(); j = i + 1
        while lineas[j].strip() != cierre: j += 1
        dentro = lineas[i + 1:j]; i = j + 1
        while dentro and re.match(r"^:\w+:", dentro[0]): dentro.pop(0)
        if tipo == "anywidget":
            cfg = json.loads("\n".join(dentro) or "{}")
            sal.append(f'<div class="w" data-w="{pathlib.Path(arg).stem}" data-cfg="{html.escape(json.dumps(cfg, ensure_ascii=False))}"></div>')
        elif tipo == "literalinclude": sal.append(f"<pre><code>{html.escape((RAIZ / arg.replace('../', '')).read_text())}</code></pre>")
        elif tipo == "figure":
            svg = (RAIZ / "estilo" / pathlib.Path(arg).name).read_text()
            alt = next((x[6:] for x in lineas if x.startswith(":alt: ")), "")
            svg = svg.replace("<svg ", f'<svg role="img" aria-label="{html.escape(alt)}" ', 1).replace('id="f"', f'id="f{len(sal)}"').replace("url(#f)", f"url(#f{len(sal)})")
            sal.append(f"<figure><div class='scroll'>{svg}</div><figcaption>{md.renderInline(' '.join(dentro).strip())}</figcaption></figure>")
        elif tipo == "div": sal.append(f'<div class="afondo">{bloques(dentro)}</div>')
        else: sal.append(f'<aside class="{tipo}"><b>{md.renderInline(arg)}</b>{bloques(dentro)}</aside>')
    suelta(); return "\n".join(sal)
caps, nav = [], []
for parte, fs in PARTES:
    if parte: nav.append(f"<b>{parte}</b>")
    for f in fs:
        t = (RAIZ / ("index.md" if f == "index" else f"capitulos/{f}.md")).read_text()
        _, fm, cuerpo = t.split("---\n", 2)
        d = {k: v.strip().strip('"') for k, v in re.findall(r"^(\w+):(.*)$", fm, re.M)}
        h = bloques(cuerpo.split("\n"))
        h = re.sub(r'href="(?:capitulos/)?(\d\d-[\w-]+)\.md"', r'href="#c-\1"', h)
        h = h.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
        caps.append((idc(f), d["title"], f'<h1>{html.escape(d["title"])}</h1><p class="sub">{html.escape(d["subtitle"])}</p>{h}'))
        n = "" if f == "index" else f"<i>{int(f[:2])}</i>"
        nav.append(f'<a href="#{idc(f)}">{n}{"Portada" if f == "index" else html.escape(d["title"])}</a>')
arts = []
for k, (i, t, h) in enumerate(caps):
    a = f'<a href="#{caps[k-1][0]}">← {html.escape(caps[k-1][1])}</a>' if k else "<span></span>"
    b = f'<a href="#{caps[k+1][0]}">{html.escape(caps[k+1][1])} →</a>' if k + 1 < len(caps) else ""
    arts.append(f'<article id="{i}"{"" if k == 0 else " hidden"}>{h}<footer>{a}{b}</footer></article>')
logo = (RAIZ / "estilo/acinstitut-linea.svg").read_text(); logo = logo[logo.index("<svg"):].replace("#111111", "currentColor").replace("#6b6b6b", "currentColor").replace("<svg ", '<svg overflow="visible" ', 1)
SAL.mkdir(exist_ok=True)
for c in ("widgets", "datos"): shutil.copytree(RAIZ / c, SAL / c, dirs_exist_ok=True)
(SAL / "index.html").write_text(f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mojo · primeros capítulos</title>
<meta name="claude:search" content="Primeros capítulos del libro de Mojo en español: de Python a Mojo, variables y tipos, decidir y repetir, funciones, copias, préstamos, dueños, tipos propios, colecciones y SIMD. Quien lo lee avanza paso a paso por programas, ve cada dato con su tipo y sus bytes, y hace ejercicios con solucionario.">
<style>
@import url("https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Arimo:ital,wght@0,400;0,700;1,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap");
:root{{color-scheme:light dark;--bg:light-dark(#fff,#161214);--ink:light-dark(#111,#f1ecee);--mut:light-dark(#555,#b9b0b4);--ac:light-dark(#7A1F36,#e79aad);--sua:light-dark(#F6F0EE,#2a2024);--lin:light-dark(#d4d4d4,#443a3e);--cod:light-dark(#f4f4f4,#211b1e)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}article{{scroll-margin-top:80px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 Arimo,Arial,sans-serif;overflow-x:clip}}
h1,h2,h3,nav,header,footer,.sub{{font-family:Montserrat,Arial,sans-serif}}
header{{position:sticky;top:0;z-index:9;display:flex;gap:14px;align-items:center;background:var(--bg);border-bottom:1px solid var(--lin);padding:10px 20px}}
header svg{{height:34px;width:auto;flex:none;color:var(--ink)}}header strong{{font-size:18px}}
.pil{{margin-left:auto;font:600 13px Montserrat,Arial;color:var(--ac);border:1.5px solid var(--ac);border-radius:6px;padding:5px 9px;white-space:nowrap}}header button{{display:none;font:600 15px Montserrat,Arial;min-height:44px;padding:0 16px;border:1px solid var(--ink);border-radius:99px;background:none;color:inherit}}
main{{display:grid;grid-template-columns:220px minmax(0,740px);gap:44px;justify-content:center;max-width:1120px;margin:auto;padding:0 20px}}
nav{{position:sticky;top:62px;align-self:start;max-height:calc(100vh - 62px);overflow:auto;padding:22px 0;font-size:14.5px}}
nav b{{display:block;margin:16px 0 4px;color:var(--ac)}}nav a{{display:flex;gap:8px;padding:6px 8px;color:inherit;text-decoration:none;border-radius:5px;line-height:1.35}}
nav i{{font-style:normal;color:var(--mut);width:1.4em;text-align:right;flex:none}}nav a:hover,nav a[aria-current]{{background:var(--sua)}}nav a[aria-current]{{font-weight:600}}
article{{padding:26px 0 70px}}h1{{font-size:clamp(30px,5vw,40px);line-height:1.1;margin:.3em 0 .2em}}.sub{{color:var(--ac);font-weight:500;font-size:18px;margin:0 0 1.6em}}
h2{{font-size:24px;margin:2em 0 .6em}}h2::before{{content:"";display:inline-block;width:.42em;height:.42em;background:var(--ac);margin-right:.5em;vertical-align:.12em}}h3{{font-size:18.5px;margin:1.9em 0 .5em}}
a{{color:var(--ac)}}code{{font:.88em "IBM Plex Mono",Menlo,monospace;background:var(--cod);padding:.1em .3em;border-radius:3px;overflow-wrap:anywhere}}
pre{{background:var(--cod);padding:14px 16px;overflow-x:auto;border-radius:6px;line-height:1.6;font-size:15px}}pre code{{background:none;padding:0;overflow-wrap:normal}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;font-size:15px;margin:1.2em 0;min-width:min(100%,440px)}}th,td{{text-align:left;vertical-align:top;padding:8px 14px 8px 0;border-bottom:1px solid var(--lin)}}td code{{overflow-wrap:normal}}
aside{{background:var(--sua);padding:14px 18px;margin:1.5em 0;border-radius:6px}}aside>b{{font-family:Montserrat,Arial;color:var(--ac)}}aside p{{margin:.4em 0}}
.afondo{{border-left:3px solid var(--ink);padding:2px 0 2px 18px;margin:1.8em 0}}.afondo::before{{content:"A fondo";display:inline-block;font:700 12px/1 Montserrat,Arial;color:var(--bg);background:var(--ink);border-radius:99px;padding:6px 10px}}html.solo-base .afondo{{display:none}}
figure{{margin:1.6em 0}}figure svg{{width:100%;min-width:620px;height:auto;display:block}}figcaption{{color:var(--mut);font-size:14.5px;margin-top:8px}}
li{{margin:.35em 0}}footer{{display:flex;justify-content:space-between;gap:20px;border-top:1px solid var(--lin);margin-top:50px;padding-top:18px;font-weight:600;font-size:15px}}
@media(max-width:860px){{main{{display:block}}header button{{display:block}}.pil{{display:none}}header strong{{margin-right:auto}}nav{{display:none;position:static;max-height:none}}nav.on{{display:block}}nav a{{padding:11px 8px}}}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important;animation:none!important}}}}
</style></head><body>
<header>{logo}<strong>Mojo</strong><span class="pil">Primeros capítulos</span><button>Capítulos</button></header>
<main><nav aria-label="Capítulos">{"".join(nav)}</nav><div>{"".join(arts)}</div></main>
<script type="module">
import carriles from "./widgets/carriles.mjs"; import datos from "./widgets/datos.mjs"; import rutas from "./widgets/rutas.mjs"; import hilo from "./widgets/hilo.mjs";
const W = {{ carriles, datos, rutas, hilo }};
const N = document.querySelector("nav"), B = document.querySelector("header button");
function ve() {{
  const id = decodeURIComponent(location.hash.slice(1)) || "inicio", a = document.getElementById(id) || document.getElementById("inicio");
  document.querySelectorAll("article").forEach(x => x.hidden = x !== a);
  N.querySelectorAll("a").forEach(x => x.hash === "#" + a.id ? x.setAttribute("aria-current", "page") : x.removeAttribute("aria-current"));
  a.querySelectorAll(".w:empty").forEach(w => {{ const c = JSON.parse(w.dataset.cfg); W[w.dataset.w].render({{ model: {{ get: k => c[k] }}, el: w }}); }});
  N.classList.remove("on"); B.setAttribute("aria-expanded", "false"); scrollTo(0, 0); requestAnimationFrame(() => scrollTo(0, 0));
}}
B.onclick = () => B.setAttribute("aria-expanded", N.classList.toggle("on"));
addEventListener("hashchange", ve); ve();
</script></body></html>
''', "utf-8")
print("vista/index.html", (SAL / "index.html").stat().st_size // 1024, "KB")
