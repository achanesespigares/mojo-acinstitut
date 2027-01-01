"""programas.py · ejecuta todos los programas del libro en los dos idiomas y mira si dicen lo mismo con otras palabras.

    MOJO_MAX=…/mojo python3 en/comprobaciones/programas.py SALIDA.txt [18 21…]

  · los programas de los capítulos, las comprobaciones sin salida guardada y los errores de en/checks/errors, que no tienen que compilar;
  · las palabras, las de nombres.txt; los números, los mismos, salvo los de los programas que cronometran (TIEMPOS);
  · los errores del compilador que copian los capítulos tienen que salir de verdad en alguno de esos errores;
  · el programa de la GPU (20) solo se compila: aquí no hay tarjeta. Los archivos que escribe un programa (22) tienen que ser iguales.
SALIDA.txt guarda lo que ha dicho cada programa inglés, para leerlo.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

EN = Path(__file__).resolve().parent.parent
RAIZ = EN.parent
sys.path.insert(0, str(EN)), sys.path.insert(0, str(EN / "comprobaciones"))
import codigo  # noqa: E402
from construye import CAPITULOS, CHECKS, en_ingles  # noqa: E402
from trazas import igual, limpio  # noqa: E402

MAX = os.path.abspath(os.environ.get("MOJO_MAX", "mojo")) if "/" in os.environ.get("MOJO_MAX", "") else "mojo"
PYTHON = str(Path(MAX).parent / "python")
TIEMPOS = {"13-1", "13-2", "13-3", "13-4", "16-2", "16-3", "17-1", "19", "c05-copiar", "c01-pasos"}        # dicen cuánto tardan, o una carrera


def ejecuta(ruta):
    """(código, lo que dice, archivos que deja) de un programa, en una carpeta nueva con el Quijote al lado."""
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "quijote.txt").symlink_to(RAIZ / "textos" / "quijote.txt")
        if ruta.suffix == ".py":
            for q in ruta.parent.glob("*.*"):                              # Python compila el módulo de Mojo a su lado: en la carpeta nueva
                if q.stem in ("cuentas", "calc", ruta.stem):
                    shutil.copy(q, d)
            orden = [PYTHON, str(Path(d) / ruta.name)]
        elif "errors" in ruta.parts or "errores" in ruta.parts:
            orden = [MAX, "build", "-o", d + "/x", str(ruta)]
        else:
            orden = [MAX, "run", str(ruta)]
        r = subprocess.run(orden, capture_output=True, text=True, cwd=d, timeout=600)
        hay = {p.name: p.read_bytes() for p in Path(d).iterdir() if p.is_file() and p.suffix not in (".mojo", ".py") and p.name not in ("quijote.txt", "x")}
        err = "".join(l for l in r.stderr.splitlines(True) if "Crashpad" not in l)
        return r.returncode, r.stdout + err.replace(str(ruta.parent) + "/", ""), hay


def main(args):
    salida, solo = args[0], args[1:]
    pares = []
    for p in sorted((RAIZ / "programas").glob("*.*")):
        if p.stem not in ("cuentas", "cuentas2"):                         # los importa Python
            pares.append((p, EN / "programs" / en_ingles(p.name), codigo.ambito(p.relative_to(RAIZ))))
    for p in sorted((RAIZ / "comprobaciones").iterdir()):
        if p.suffix in (".mojo", ".py") and not p.with_suffix(".txt").exists() and p.stem != "cuentas2":
            pares.append((p, EN / "checks" / (CHECKS.get(p.stem, p.stem) + p.suffix), codigo.ambito(p.relative_to(RAIZ))))
    for p in sorted((RAIZ / "comprobaciones" / "errores").iterdir()):
        pares.append((p, EN / "checks" / "errors" / (CHECKS.get(p.stem, p.stem) + p.suffix), codigo.ambito(p.relative_to(RAIZ))))
    pares = [x for x in pares if not solo or x[0].name[:2] in solo]
    with ThreadPoolExecutor(max(2, (os.cpu_count() or 2) // 2)) as t:
        r = list(t.map(ejecuta, [q for p in pares for q in p[:2]]))
    mal, todo, errores = 0, "", ""
    for i, (es, en, amb) in enumerate(pares):
        (ca, a, ha), (cb, b, hb) = r[2 * i], r[2 * i + 1]
        todo += f"════ {en.relative_to(EN)} (sale con {cb})\n{b}\n"
        errores += limpio(b) + "\n" if cb else ""
        if amb in TIEMPOS or en.stem == "19-from-python":
            sin = lambda t: re.sub(r"[\d.]+", "0", t)  # noqa: E731
            a, b = sin(a), sin(b)
        d = []
        if ca != cb or "errors" in en.parts and not cb:
            d.append(f"sale con {ca} en español y con {cb} en inglés: {b[:300]}")
        if en.stem == "22-mandelbrot-2":                                  # corregido: los puntos negros, de 255 (blanco) a 0
            hb = {k: v.replace(b"\x00", b"\xff") for k, v in hb.items()}
        if ha != hb:
            d.append(f"deja otros archivos: {sorted(ha)} {sorted(hb)}")
        la, lb = a.splitlines(), b.splitlines()
        if not igual(a, b, amb) and (len(la) != len(lb) or not all(igual(x, y, amb) for x, y in zip(la, lb))):
            d += [f"{x.strip()}  →  {y.strip()}" for x, y in zip(la, lb) if not igual(x, y, amb)][:6] or [f"{len(la)} líneas y {len(lb)}"]
        if d:
            mal += 1
            print(en.relative_to(EN), *(x[:260] for x in d), sep="\n    ")
    if not solo:                                                          # los mensajes copiados en los capítulos
        trazas = "".join(limpio(p.read_text(encoding="utf-8").replace("\\n", "\n").replace('\\"', '"')) for p in (EN / "datos" / "trazas").glob("*.json"))
        for c in sorted((EN / "chapters").glob("*.md")):
            for m in re.finditer(r"^```text\n(error: .*?)\n```", c.read_text(encoding="utf-8"), re.S | re.M):
                linea = re.sub(r"'self\.\w+'", "'self.y'", limpio(m[1]))     # el del capítulo 9 es el de 09-empty-field, con otra casilla
                if linea not in errores and linea not in trazas:
                    mal += 1
                    print(f"{c.name}: no sale en ningún error: {linea}")
    Path(salida).write_text(todo, encoding="utf-8")
    print(f"{len(pares)} programas en los dos idiomas, {mal} con algo que mirar")
    return mal


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
