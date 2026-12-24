"""Compila y ejecuta los programas de medida de las partes IV y V y guarda lo que sale en datos/medidas/*.json.

    MOJO=…/mojo MOJO_MAX=…/mojo python3 herramientas/medir.py [13] [15] [16] [17]

MOJO_MAX es un Mojo con el paquete max instalado (pip install max): hace falta para `parallelize`.
Nada de lo que dibujan los visualizadores se calcula en el navegador: sale de aquí.
"""
import datetime, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from statistics import mean, median

RAIZ = Path(__file__).resolve().parent.parent
MOJO, MAX = os.environ.get("MOJO", "mojo"), os.environ.get("MOJO_MAX", "mojo")
DIR = Path(tempfile.mkdtemp())
CPU = re.search(r"model name\s*: (.*)", open("/proc/cpuinfo").read())[1]


def compila(ruta, con=MOJO):
    fuera = DIR / Path(ruta).stem
    subprocess.run([con, "build", str(RAIZ / ruta), "-o", str(fuera)], check=True, capture_output=True)
    return lambda: subprocess.run([str(fuera)], check=True, capture_output=True, text=True).stdout


def guarda(nombre, que, como, **datos):
    d = dict(que=que, como=como, procesador=CPU, nucleos=os.cpu_count(), mojo="1.3.0", fecha=str(datetime.date.today()), **datos)
    (RAIZ / "datos/medidas" / (nombre + ".json")).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")
    print("bien", nombre)


def cap13():
    corre = compila("programas/13-medir-2.mojo")
    todas = [json.loads(corre()) for _ in range(60)]
    raras = [t for t in todas if max(t) > 3 * median(t)]
    lisa = min(todas, key=max)
    gorda = max(todas, key=max)
    media = sorted(raras, key=max)[len(raras) // 2] if raras else todas[1]
    f = lambda t: dict(ns=t, orden=sorted(t), media=round(mean(t)), mediana=round(median(t)), menor=min(t), mayor=max(t), bajo_la_media=sum(x < mean(t) for x in t))
    guarda("13-medidas", "61 medidas seguidas de la suma de 10 000 decimales, en ns (programas/13-medir-2.mojo)",
           "60 ejecuciones; se guardan la que tuvo el tropiezo más grande, una con un tropiezo mediano y la más tranquila",
           ejecuciones=60, con_tropiezo=len(raras), corridas=[f(gorda), f(media), f(lisa)])
    print("  con tropiezo", len(raras), "de 60; medianas", min(map(median, todas)), max(map(median, todas)), "medias", round(min(map(mean, todas))), round(max(map(mean, todas))))


def cap15():
    filas = [l.split() for l in compila("herramientas/medidas/15-tandas.mojo")().splitlines()]
    c = {}
    for n, a, i, s in filas:
        c.setdefault(n, []).append(dict(ancho=int(a), desde=int(i), suma=s))
    corre, ts = compila("herramientas/medidas/15-tiempos.mojo"), {}
    for _ in range(9):
        for l in corre().splitlines():
            n, x = l.split(); ts.setdefault(n, []).append(int(x))
    guarda("15-tandas", "las llamadas de vectorize con diez números, para cada ancho", "lo que escribe herramientas/medidas/15-tandas.mojo", lista=list(range(1, 11)), corridas=c)
    guarda("15-tiempos", "8192 números, en ns: cambiarlos todos y sumar sus cuadrados", "nueve ejecuciones; de cada una, la mediana de 1001", medianas={n: median(x) for n, x in ts.items()}, todas=ts)
    print("  ", {n: median(x) for n, x in ts.items()})


def cap16():
    guarda("16-contar", "contar un millón de notas, en ns: un hilo, dos con su cuenta, dos con un contador atómico, y poner en marcha dos hilos que no hacen nada", "cinco ejecuciones de la mediana de 51", medianas=sueltas("herramientas/medidas/16-contar.mojo", MAX))
    corre, modos = compila("herramientas/medidas/16-hilos.mojo", MAX), {}
    for _ in range(31):
        actual = None
        for l in corre().splitlines():
            p = l.split()
            if p[0] == "modo": actual = dict(total=int(p[2]), trozos=[]); modos.setdefault(p[1], []).append(actual)
            else: actual["trozos"].append([int(x) for x in p])
    elegidas = []
    for m in "012":
        r = min(modos[m], key=lambda r: r["total"])
        ids = []
        for t in r["trozos"]:
            if t[1] not in ids: ids.append(t[1])
        elegidas.append(dict(total=r["total"], trozos=[dict(k=k, hilo=ids.index(h), de=a, a=b, primos=n) for k, h, a, b, n in r["trozos"]]))
        print("  modo", m, r["total"], [x["total"] for x in sorted(modos[m], key=lambda r: r["total"])][::6])
    guarda("16-hilos", "quién cuenta los primos de cada trozo y cuándo, en µs: uno detrás de otro, parallelize(trozo, 8) y parallelize(trozo, 8, 8)",
           "31 ejecuciones; de cada modo, la más rápida", modos=elegidas)
    # el contador compartido, cien veces
    corre = compila("programas/16-hilos-2.mojo", MAX); veces = []
    for _ in range(100):
        a, b = [int(l.split()[-1]) for l in corre().splitlines()]; veces.append(b)
    bien = sum(x == a for x in veces)
    # y por dentro: un rato de verdad en el que se pierde una suma
    corre = compila("herramientas/medidas/16-carrera.mojo", MAX)
    for intento in range(200):
        l = corre().splitlines(); fin = int(l[0]); ev = []
        for x in l[1:]:
            h, v, t1, t2 = map(int, x.split()); ev += [(t1, h, "lee", v), (t2, h, "escribe", v + 1)]
        ev.sort(); caja, bueno = 0, []
        for e in ev:                                    # se repite en orden: si lo leído no cuadra con lo último escrito, los relojes no dan para ordenarlo
            ok = e[2] == "escribe" or e[3] == caja
            if e[2] == "escribe": caja = e[3]
            bueno.append(ok)
        for i in range(len(ev) - 9):
            v = ev[i:i + 10]
            if not all(bueno[i:i + 10]) or v[0][2] != "lee" or not bueno[i - 1]: continue
            q = [(h, a, n) for _, h, a, n in v]
            ini = {h: next(a for g, a, _ in q if g == h) if any(g == h for g, _, _ in q) else None for h in (0, 1)}
            pierde = sum(a == "escribe" for _, a, _ in q) - (max(n for _, a, n in q if a == "escribe") - q[0][2])
            if ini == {0: "lee", 1: "lee"} and pierde == 2 and q[-1][1] == "escribe" and q[1][0] == q[0][0] and all(sum(1 for g, a, _ in q if g == h and a == "lee") == sum(1 for g, a, _ in q if g == h and a == "escribe") for h in (0, 1)):
                t0 = v[0][0]
                eventos = [dict(hilo=h, que=a, valor=n, ns=t - t0) for t, h, a, n in v]
                guarda("16-carrera", "un rato de verdad de dos hilos que suman a la vez en el mismo contador (herramientas/medidas/16-carrera.mojo)",
                       "se ordenan por el reloj las lecturas y escrituras apuntadas, y se elige un rato en el que cuadran todas",
                       antes=q[0][2], eventos=eventos, sumas=sum(a == "escribe" for _, a, _ in q), debidas=6000, final=fin,
                       programa=dict(correcto=a_correcto(), veces=100, bien=bien, menor=min(veces), mayor=max(veces), mediana=median(veces)))
                print("  intento", intento, eventos); print("  cien veces: bien", bien, min(veces), median(veces), max(veces)); return
    raise SystemExit("no ha salido ninguna carrera clara")


def sueltas(ruta, con, veces=5):
    corre, t = compila(ruta, con), {}
    for _ in range(veces):
        for l in corre().splitlines():
            if l.startswith("min") or l.strip().isdigit(): continue
            for n, x in re.findall(r"([a-z-]+) (\d+)", l): t.setdefault(n, []).append(int(x))
    return {n: median(x) for n, x in t.items()}


def a_correcto():
    return sum(i * 7919 % 11 >= 5 for i in range(1_000_000))


def cap17():
    guarda("17-fichas", "sumar dos millones de notas, en ns: de una lista de fichas de 64 bytes, de una lista de notas, y copiar la matriz de 4096 × 4096", "cinco ejecuciones; medianas de 21 y de 9", medianas=sueltas("herramientas/medidas/17-fichas.mojo", MOJO))
    casillas = [l.split() for l in compila("herramientas/medidas/17-lineas.mojo")().splitlines()[1:]]
    corre, f, c = compila("programas/17-cerca-1.mojo"), [], []
    for _ in range(15):
        a, b = [int(re.search(r"(\d+) µs", l)[1]) for l in corre().splitlines()]; f.append(a); c.append(b)
    guarda("17-lineas", "en qué línea de 64 bytes cae cada casilla de una matriz de 6 × 16, por su dirección", "herramientas/medidas/17-lineas.mojo",
           filas=6, columnas=16, bytes=[int(x[1]) for x in casillas], lineas=[int(x[2]) for x in casillas], matriz_grande=dict(lado=4096, por_filas=median(f), por_columnas=median(c), unidad="µs", veces=15))
    corre, e = compila("herramientas/medidas/17-escalera.mojo"), {}
    for _ in range(7):
        for l in corre().splitlines():
            k, x = l.split(); e.setdefault(int(k), []).append(float(x))
    cache = {k: subprocess.run(["getconf", k], capture_output=True, text=True).stdout.strip() for k in ("LEVEL1_DCACHE_SIZE", "LEVEL2_CACHE_SIZE", "LEVEL3_CACHE_SIZE")}
    guarda("17-escalera", "ns por lectura, en desorden, según lo que ocupa la lista", "siete ejecuciones, la mediana; en cada una, la menor de cinco", cache=cache, escalera=[dict(kb=k, ns=round(median(v), 1)) for k, v in e.items()])
    print("  ", median(f), median(c), cache, {k: round(median(v), 1) for k, v in e.items()})


def cap18():
    filas = [l.split("|") for l in compila("herramientas/medidas/18-frontera.mojo", MAX)().splitlines()]
    guarda("18-frontera", "qué variable nace en cada línea de 18-python-1, su tipo en Mojo y lo que hay detrás en Python", "herramientas/medidas/18-frontera.mojo",
           codigo=(RAIZ / "programas/18-python-1.mojo").read_text().rstrip(), pasos=[dict(linea=int(l), nombre=n, tipo=t, bytes=int(b or 0), clase=c, valor=v) for l, n, t, b, c, v in filas])
    m = sueltas("herramientas/medidas/18-cruzar.mojo", MAX, 9)
    guarda("18-cruzar", "un millón de veces, en ns", "nueve ejecuciones, la mediana", medianas=m); print("  ", m)


def cap19():
    corridas = [json.loads(subprocess.run([str(Path(MAX).parent / "python"), str(RAIZ / "herramientas/medidas/19-comparar.py")], check=True, capture_output=True, text=True).stdout) for _ in range(5)]
    m = lambda f: median(f(c) for c in corridas)
    d = dict(python=corridas[0]["python"], numpy=corridas[0]["numpy"],
             primos=[dict(n=x["n"], hay=x["hay"], python=m(lambda c: c["primos"][i]["python"]), mojo=m(lambda c: c["primos"][i]["mojo"])) for i, x in enumerate(corridas[0]["primos"])],
             doble={k: m(lambda c: c["doble"][k]) for k in ("python", "mojo")}, cuadrados={k: m(lambda c: c["cuadrados"][k]) for k in ("python", "numpy", "mojo")})
    guarda("19-comparar", "ns por llamada desde Python: contar primos, un viaje casi vacío y la suma de los cuadrados de un millón de decimales", "cinco ejecuciones; en cada una, la mediana de 15", **d); print("  ", d)


def cap20():
    filas = [l.split() for l in compila("herramientas/medidas/20-bloques.mojo", MAX)().splitlines()]
    guarda("20-bloques", "lo que calcula cada hilo del programa 20-gpu-1, hecho en el procesador de uno en uno", "herramientas/medidas/20-bloques.mojo",
           bloques=4, por_bloque=4, n=14, hilos=[dict(bloque=int(b), hilo=int(h), i=int(i), a=a, b=x, c=c) for b, h, i, a, x, c in filas])
    # el mismo programa, compilado para tres familias de GPU: no se ejecuta, pero se ve lo que recibiría la tarjeta
    for gpu in ("sm_80", "gfx942", "apple-m4"):
        subprocess.run([MAX, "build", "--target-accelerator", gpu, str(RAIZ / "programas/20-gpu-1.mojo"), "-o", str(DIR / gpu)], check=True, capture_output=True); print("  compila para", gpu)
    texto = (DIR / "sm_80").read_bytes().decode("latin-1"); ini = texto.index(".visible .entry"); cuerpo = texto[texto.index("{", ini) + 1:texto.index("\n}", ini)]
    (RAIZ / "datos/medidas/20-nvidia.ptx").write_text(re.sub(r"gpu_1?_?\w*_param_", "param_", re.sub(r"\[\w+_param_", "[param_", cuerpo)).strip("\n") + "\n")


for c in sys.argv[1:] or ["13", "15", "16", "17", "18", "19", "20"]: globals()["cap" + c]()
