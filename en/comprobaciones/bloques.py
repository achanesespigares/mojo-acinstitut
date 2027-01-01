"""bloques.py · los programas y los visualizadores de los capítulos ingleses, contra los del español.

    python3 en/comprobaciones/bloques.py [NN…]

  · cada bloque inglés (programas, terminal, dibujos) tiene que ser el español con los nombres de nombres.txt; los pocos que se han
    puesto a mano están en A_MANO, con su porqué;
  · cada visualizador tiene que llevar el mismo archivo y la misma configuración, salvo los textos;
  · en el texto no puede quedar entre comillas de código un nombre del programa en español, ni salir un enlace o un programa que no toque.
"""
import json
import re
import sys
from pathlib import Path

EN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EN)), sys.path.insert(0, str(EN / "comprobaciones"))
import codigo  # noqa: E402
from construye import CAPITULOS, en_ingles  # noqa: E402
from trazas import igual  # noqa: E402

BLOQUE = re.compile(r"^( *)(`{3,})([^\n]*)\n(.*?)^\1\2 *$", re.S | re.M)
TEXTOS = {"etiqueta", "idea", "titulo", "entrada", "texto", "ruta"}
# palabras de la tabla que también son inglesas, o que el libro deja como están
IGUALES = {"total", "x", "y", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "u", "v", "w", "no", "base", "once"}
# bloques puestos a mano: (capítulo, primera línea)
A_MANO = set()
# en el capítulo 21 se habla de palabras del Quijote: van en español, con su significado al lado
ESPANOL = {"21": {"que", "de", "y", "la", "a", "en", "el", "no", "los", "se", "él", "ordenador"}}


def visualizadores(t):
    return [(m[1], json.loads(m[2])) for m in re.finditer(r"```\{anywidget\} \.\./widgets/(?!rutas)([\w-]+)\.mjs\n(.*?)\n\s*```", t, re.S)]


def ambitos(n):
    return [n, *sorted({x for c, _, _ in codigo.REGLAS for x in [c] if c and c.startswith(n + "-")}), *(f"{n}-{k}" for k in range(1, 8))]


def main(solo):
    fallos = n_b = n_v = n_l = 0
    usados = set()
    for n, slug in CAPITULOS.items():
        if solo and n not in solo:
            continue
        es, en, mal = next((EN.parent / "capitulos").glob(f"{n}-*.md")), EN / "chapters" / f"{n}-{slug}.md", []
        te, ti = es.read_text(encoding="utf-8"), en.read_text(encoding="utf-8")
        be, bi = ([m for m in BLOQUE.finditer(t) if "{" not in m[3]] for t in (te, ti))
        if len(be) != len(bi):
            mal.append(f"{len(be)} bloques en español y {len(bi)} en inglés")
        for a, b in zip(be, bi):
            primera = (b[4].strip().splitlines() or [""])[0].strip()
            if (n, primera) in A_MANO:
                usados.add((n, primera))
            elif not any(x == b[4] for amb in ambitos(n) for x in [codigo.traduce(a[4], amb)]) and not any(igual(a[4], b[4], amb) for amb in ambitos(n)):
                mal.append(f"el bloque que empieza por «{primera}» no es el español traducido")
        le, li = (re.findall(r"\{literalinclude\} \.\./(\S+)\n((?:\s*:.*\n)*)", t) for t in (te, ti))
        for (a, x), (b, y) in zip(le, li):
            if f"programs/{en_ingles(Path(a).name)}" != b or x != y:
                mal.append(f"{a} {x!r} · {b} {y!r}")
        ve, vi = visualizadores(te), visualizadores(ti)
        if len(ve) != len(vi) or len(le) != len(li):
            mal.append(f"{len(ve)} visualizadores y {len(le)} programas en español; {len(vi)} y {len(li)} en inglés")
        for (wa, a), (wb, b) in zip(ve, vi):
            f = a.get("archivo", "")
            a["archivo"] = f"datos/trazas/{en_ingles(Path(f).name)}" if "/trazas/" in f else f
            amb = (m := re.search(r"/(\d\d)-\w+-(\d+)\.json", f)) and f"{m[1]}-{m[2]}" or n
            if wa != wb or a.keys() - {"archivo"} != b.keys() - {"archivo"} or a["archivo"] != b.get("archivo", ""):
                mal.append(f"{f}: claves o archivo: {sorted(a.keys() ^ b.keys())} {a['archivo']} · {b.get('archivo')}")
                continue
            for k in a.keys() - TEXTOS - {"archivo"}:
                x, y = a[k], b[k]
                if k == "notas":                                         # una por paso, o {paso: texto}
                    ok = type(x) is type(y) and len(x) == len(y) and (isinstance(x, list) or x.keys() == y.keys())
                elif k == "enCarril":
                    ok = [codigo.traduce(q, amb) for q in x] == y
                elif k == "traduce":
                    ok = isinstance(y, str)
                elif k == "hilos":
                    ok = [h["libro"] for h in x] == [h["libro"] for h in y] and all(h.keys() == g.keys() for h, g in zip(x, y))
                else:
                    ok = x == y or json.loads(json.dumps(x)) == y
                if not ok:
                    mal.append(f"{f}: {k}: {x!r} · {y!r}"[:300])
        # los nombres que se dicen en el texto
        tab = {k: v for amb in ambitos(n) for k, v in codigo.tabla(amb).items() if re.fullmatch(r"\w+", k)}
        ingles = {w for v in tab.values() for w in re.findall(r"\w+", v)}
        prosa = BLOQUE.sub(lambda m: m[4] if "anywidget" in m[3] else "", ti)
        for c in re.findall(r"(?<!`)`([^`\n]+)`(?!`)", prosa):
            for w in re.findall(r"[^\W\d]\w*", re.sub(r'"[^"]*"', "", c)):
                if w in tab and tab[w] != w and w not in ingles | IGUALES | ESPANOL.get(n, set()):
                    mal.append(f"queda «{w}» ({tab[w]}) en `{c[:80]}`")
        n_b, n_v, n_l = n_b + len(bi), n_v + len(vi), n_l + len(li)
        for d in dict.fromkeys(mal):
            print(f"✗ {en.name}: {d}")
        fallos += len(mal)
    if not solo and A_MANO - usados:
        print("A_MANO: sobran", sorted(A_MANO - usados))
    print(f"{n_b} bloques, {n_l} programas y {n_v} visualizadores, {fallos} problemas")
    return fallos


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
