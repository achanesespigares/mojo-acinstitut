"""construye.py · monta el libro en inglés en en/_obra y, con --web, lo construye con MyST en /en.

    python3 en/construye.py              capítulos, visualizadores y datos (sin web)
    python3 en/construye.py --web        además, la web en en/_obra/_build/html, lista para copiar a /en
    python3 en/construye.py --programas  vuelve a escribir en/programs, en/checks y en/datos/medidas con nombres.txt y en/textos/medidas.txt
    python3 en/construye.py --graba      lo de --programas y, además, vuelve a ejecutar los programas en inglés: las trazas, con el depurador de
                                         Mojo (en/datos/trazas); la frontera del capítulo 18, y las comprobaciones (en/checks/*.txt)
    python3 en/construye.py --comprobar  lo mismo, sin guardar nada: se para si algo no coincide con lo guardado

Para grabar hacen falta MOJO=…/mojo (Mojo 1.3.0) y MOJO_MAX=…/mojo (el mismo, con el paquete max, NumPy y Python al lado), como en
herramientas/trazar.py y herramientas/medir.py. Lo grabado se guarda en el repositorio: al publicar no hace falta Mojo.

Los programas en inglés son los del español con otros nombres (codigo.py), y los graba la misma herramienta, herramientas/trazar.py.
Los tiempos no se vuelven a medir: son los del ordenador en el que se escribió el libro, y se toman de datos/medidas tal cual.
"""
import json, os, re, shutil, subprocess, sys
from pathlib import Path

EN = Path(__file__).resolve().parent
sys.path.insert(0, str(EN))
import codigo  # noqa: E402

RAIZ, OBRA = EN.parent, EN / "_obra"
WIDGETS = [f"widgets/{n}.mjs" for n in ("datos", "carriles", "deprisa", "buscador", "rutas", "hilo")]
TITULO_A_FONDO = 'content:"A fondo"', 'content:"In depth"'
CAPITULOS = {"00": "how-to-read", "01": "python", "02": "variables", "03": "deciding", "04": "functions", "05": "copies", "06": "borrowing",
             "07": "giving", "08": "last-use", "09": "types", "10": "lists", "11": "traits", "12": "comptime", "13": "measuring", "14": "simd",
             "15": "vectorizing", "16": "threads", "17": "memory", "18": "using-python", "19": "from-python", "20": "gpu", "21": "quixote", "22": "mandelbrot"}
# las comprobaciones y los errores: cada archivo, con su nombre en inglés
CHECKS = {"01-pasos": "01-steps", "05-copiar": "05-copy", "12-primos": "12-primes", "20-doble": "20-double", "22-saltos": "22-jumps", "cuentas2": "calc2",
          "errores": "errors", "02-mezcla": "02-mixing", "03-n-fuera": "03-n-outside", "04-sin-return": "04-no-return", "04-sin-try": "04-no-try",
          "06-for-sin-ref": "06-for-without-ref", "06-solo-mirar": "06-look-only", "07-return-sin-dar": "07-return-without-giving",
          "09-casilla-vacia": "09-empty-field", "10-indice-negativo": "10-negative-index", "14-ancho-tres": "14-width-three",
          "14-anchos-distintos": "14-different-widths", "14-entero": "14-integer", "14-mayor": "14-greater", "15-suma-prestada": "15-borrowed-total",
          "18-traducir": "18-translating"}
CON_MAX = {"16-17", "20-double"}
MOJO, MAX = os.environ.get("MOJO", "mojo"), os.environ.get("MOJO_MAX", "mojo")


def corre(*a, **k):
    subprocess.run([str(x) for x in a], check=True, **k)


def en_ingles(nombre):
    """01-python-1.mojo → 01-python-1.mojo; 03-decidir-4.json → 03-deciding-4.json; cuentas.mojo → calc.mojo."""
    if nombre == "cuentas.mojo":
        return "calc.mojo"
    if nombre == "19-desde-python.py":
        return "19-from-python.py"
    return re.sub(r"^(\d\d)-[a-z]+(?=-\d+\.)", lambda m: f"{m[1]}-{CAPITULOS[m[1]]}", nombre)


def programas():
    """{ruta dentro de en/: texto} de todo lo que sale de una tabla: los programas, las comprobaciones y las medidas."""
    out = {}
    for p in sorted((RAIZ / "programas").iterdir()):
        out["programs/" + en_ingles(p.name)] = codigo.traduce(p.read_text(encoding="utf-8"), codigo.ambito(p.relative_to(RAIZ)))
    for p in sorted((RAIZ / "comprobaciones").rglob("*")):
        if p.suffix in (".mojo", ".py"):
            r = p.relative_to(RAIZ / "comprobaciones")
            partes = [CHECKS.get(x, x) for x in (*r.parts[:-1], p.stem)]
            out["/".join(["checks", *partes]) + p.suffix] = codigo.traduce(p.read_text(encoding="utf-8"), codigo.ambito(p.relative_to(RAIZ)))
    frases = {}
    for l in (EN / "textos" / "medidas.txt").read_text(encoding="utf-8").splitlines():
        if "⟹" in l and l[:2] != "# ":
            a, b = l.split("⟹")
            frases[a] = b
    usadas = set()
    for p in sorted((RAIZ / "datos" / "medidas").iterdir()):
        if p.suffix != ".json":
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        for k in ("que", "como"):
            if not re.fullmatch(r"herramientas/\S+( \w+)?", d[k]):
                if d[k] not in frases:
                    raise SystemExit(f"en/textos/medidas.txt: sin traducir, en {p.name}: {d[k]}")
                usadas.add(d[k])
                d[k] = frases[d[k]].replace("programas/13-medir-2.mojo", "programs/13-measuring-2.mojo")
        if p.name == "18-frontera.json":                                # el programa, con sus nombres; lo comprueba frontera() al grabar
            d["codigo"] = codigo.traduce(d["codigo"], "18-1")
            for x in d["pasos"]:
                x["nombre"] = codigo.tabla("18-1").get(x["nombre"], x["nombre"])
        out["datos/medidas/" + p.name] = json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n"
    if set(frases) - usadas:
        raise SystemExit("en/textos/medidas.txt: ya no están en el original: " + " / ".join(sorted(set(frases) - usadas)))
    return out


def al_dia(guarda):
    """en/programs, en/checks y en/datos/medidas tienen que ser los del español con otros nombres."""
    viejos = []
    for r, t in programas().items():
        f = EN / r
        if not f.exists() or f.read_text(encoding="utf-8") != t:
            viejos.append(r)
            if guarda:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(t, encoding="utf-8")
    for n in ("20-nvidia.ptx", "21-palabras.txt", "22-mandelbrot.png"):    # ni una palabra de español (la lista es la del Quijote)
        a, b = RAIZ / "datos" / "medidas" / n, EN / "datos" / "medidas" / n
        if n == "20-nvidia.ptx":
            continue                                                    # no lo enseña ningún visualizador
        if not b.exists() or a.read_bytes() != b.read_bytes():
            viejos.append("datos/medidas/" + n)
            if guarda:
                shutil.copy(a, b)
    if viejos and not guarda:
        raise SystemExit("ha cambiado el original o una tabla; hay que pasar --programas (y --graba si cambia un programa): " + ", ".join(viejos))
    return viejos


def monta():
    """El libro en inglés en en/_obra: capítulos, programas, datos, estilo y visualizadores."""
    al_dia(False)
    for d in ("chapters", "programs", "datos"):
        shutil.copytree(EN / d, OBRA / d)
    for f in ("index.md", "myst.yml"):
        shutil.copy(EN / f, OBRA / f)
    shutil.copytree(RAIZ / "estilo", OBRA / "estilo")
    css = OBRA / "estilo" / "ac-institut.css"
    texto = css.read_text(encoding="utf-8")
    if texto.count(TITULO_A_FONDO[0]) != 1:
        raise SystemExit("estilo/ac-institut.css: ya no está la cápsula «A fondo»")
    css.write_text(texto.replace(*TITULO_A_FONDO) + (EN / "estilo-en.css").read_text(encoding="utf-8"), encoding="utf-8")
    (OBRA / "node_modules").symlink_to(RAIZ / "node_modules")
    shutil.copy(RAIZ / "package.json", OBRA)
    corre(sys.executable, EN / "traduce.py", *[x for f in WIDGETS for x in (RAIZ / f, EN / "textos" / f"{Path(f).name}.txt", OBRA / f)])
    # todo lo que piden los visualizadores y enlazan los capítulos tiene que estar
    rotos = []
    for c in sorted((EN / "chapters").glob("*.md")):
        t = c.read_text(encoding="utf-8")
        rotos += [f"{c.name}: {a}" for a in re.findall(r'"archivo":"([^"]+)"', t) if not (OBRA / a).exists()]
        rotos += [f"{c.name}: {a}" for a in re.findall(r"\{literalinclude\} \.\./(\S+)", t) if not (OBRA / a).exists()]
        rotos += [f"{c.name}: {a}" for a in re.findall(r"github\.com/achanesespigares/mojo-acinstitut/(?:blob|tree)/main/([^)#\s]+)", t) if not (RAIZ / a).exists()]
    if rotos:
        raise SystemExit("archivos que no están: " + ", ".join(rotos))


def web():
    corre(RAIZ / "node_modules" / ".bin" / "myst", "build", "--html", cwd=OBRA, env={**os.environ, "BASE_URL": "/en"})
    shutil.copytree(OBRA / "datos", OBRA / "_build" / "html" / "datos")


def trazas(solo):
    """Los programas en inglés, por el trazador del libro. Devuelve {ruta dentro de en/: texto}."""
    g = OBRA / "graba"
    for d in ("programas", "datos/trazas", "herramientas"):
        (g / d).mkdir(parents=True)
    t = (RAIZ / "herramientas" / "trazar.py").read_text(encoding="utf-8")
    if t.count('"cu"): continue') != 1:
        raise SystemExit("herramientas/trazar.py: ya no salta «cuentas»")
    (g / "herramientas" / "trazar.py").write_text(t.replace('"cu"): continue', '"ca"): continue'), encoding="utf-8")
    for p in sorted((EN / "programs").glob("*.mojo")):
        if not solo or p.name[:2] in solo:
            shutil.copy(p, g / "programas")
    corre(sys.executable, "herramientas/trazar.py", cwd=g)
    return {f"datos/trazas/{p.name}": p.read_text(encoding="utf-8") for p in sorted((g / "datos" / "trazas").glob("*.json"))}


def frontera():
    """La frontera del capítulo 18, con el programa inglés: tiene que salir lo que dice en/datos/medidas/18-frontera.json."""
    p = OBRA / "frontera.mojo"
    p.write_text(codigo.traduce((RAIZ / "herramientas" / "medidas" / "18-frontera.mojo").read_text(encoding="utf-8"), "18"), encoding="utf-8")
    r = subprocess.run([MAX, "run", str(p)], capture_output=True, text=True, check=True).stdout
    filas = [l.split("|") for l in r.splitlines()]
    pasos = [dict(linea=int(l), nombre=n, tipo=t, bytes=int(b or 0), clase=c, valor=v) for l, n, t, b, c, v in filas]
    d = json.loads((EN / "datos" / "medidas" / "18-frontera.json").read_text(encoding="utf-8"))
    if pasos != d["pasos"] or d["codigo"] != (EN / "programs" / "18-using-python-1.mojo").read_text(encoding="utf-8").rstrip():
        raise SystemExit("la frontera del capítulo 18 no sale igual: " + r)


def comprobaciones(solo):
    """Las comprobaciones que guardan lo que dicen, ejecutadas en inglés."""
    out = {}
    for p in sorted((EN / "checks").iterdir()):
        es = next((k for k, v in CHECKS.items() if v == p.stem), p.stem)
        if p.suffix not in (".mojo", ".py") or not (RAIZ / "comprobaciones" / f"{es}.txt").exists() or solo and p.name[:2] not in solo:
            continue
        orden = [sys.executable, str(p)] if p.suffix == ".py" else [MAX if p.stem in CON_MAX or p.name[:2] == "18" else MOJO, "run", str(p)]
        r = subprocess.run(orden, capture_output=True, text=True, cwd=RAIZ / "textos")
        if r.returncode:
            raise SystemExit(f"{p.name}: {r.stderr[-1500:]}")
        out[f"checks/{p.stem}.txt"] = r.stdout
        print("comprobación", p.name, flush=True)
    return out


if __name__ == "__main__":
    shutil.rmtree(OBRA, ignore_errors=True)
    OBRA.mkdir()
    solo = [a for a in sys.argv[1:] if a[0] != "-"]
    if "--programas" in sys.argv or "--graba" in sys.argv:
        v = al_dia(True)
        print(f"{len(v)} archivos nuevos o cambiados")
    if "--graba" in sys.argv or "--comprobar" in sys.argv:
        al_dia(False)
        frontera()
        nuevos = trazas(solo) | comprobaciones(solo)
        cambian = [r for r, t in nuevos.items() if not (EN / r).exists() or (EN / r).read_text(encoding="utf-8") != t]
        if "--graba" in sys.argv:
            for r in cambian:
                (EN / r).parent.mkdir(parents=True, exist_ok=True)
                (EN / r).write_text(nuevos[r], encoding="utf-8")
            print(f"{len(nuevos)} grabaciones, {len(cambian)} nuevas o cambiadas")
        elif cambian:
            raise SystemExit("no coincide con lo guardado: " + ", ".join(cambian))
        else:
            print(f"{len(nuevos)} grabaciones, iguales que las guardadas")
    elif "--programas" not in sys.argv:
        monta()
        if "--web" in sys.argv:
            web()
