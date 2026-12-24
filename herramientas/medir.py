"""Compila y ejecuta los programas de medida de las partes IV, V y VI y guarda lo que sale en datos/medidas/*.json.

    MOJO=…/mojo MOJO_MAX=…/mojo python3 herramientas/medir.py [13] [15] [16] [17]

MOJO_MAX es un Mojo con el paquete max instalado (pip install max): hace falta para `parallelize`.
Nada de lo que dibujan los visualizadores se calcula en el navegador: sale de aquí.
"""
import datetime, json, os, re, subprocess, sys, tempfile, time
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


def corre_en(exe, *args, donde=RAIZ / "textos"):
    return subprocess.run([str(exe), *args], check=True, capture_output=True, text=True, cwd=donde).stdout


def reloj(orden, n=41):
    t = []
    for _ in range(n):
        a = time.perf_counter(); subprocess.run(orden, check=True, capture_output=True, cwd=RAIZ / "textos"); t.append((time.perf_counter() - a) * 1e3)
    return round(median(t), 1)


def cap21():
    filas = [l.split(" ") for l in compila("herramientas/medidas/21-corte.mojo")().splitlines()]
    bytes_ = [int(f[1]) for f in filas if f[0] == "byte"]
    guarda("21-corte", "cómo recorre el programa los bytes de «¡Él, SEÑOR!», ya en minúsculas", "herramientas/medidas/21-corte.mojo",
           texto=next(f for f in filas if f[0] == "texto")[1:], bytes=bytes_, pasos=[dict(que=f[0], i=int(f[1]), j=int(f[2]), mide=int(f[3]), palabra=f[4] if len(f) > 4 else "") for f in filas if f[0] in ("letra", "palabra", "nada")])
    compila("herramientas/medidas/21-etapas.mojo", MAX); exe = DIR / "21-etapas"
    v, listas = {}, {}
    for _ in range(41):
        for l in corre_en(exe).splitlines(): p = l.split(); v.setdefault(p[1], []).append([int(x) for x in p[2:]])
    for l in corre_en(exe, "lista").splitlines():
        if l.startswith("version "): actual = listas.setdefault(l.split()[1], [])
        else: actual.append(l)
    assert listas["1"] == listas["2"] == listas["3"] == listas["4"] and len(listas["1"]) == 22943, "las versiones no coinciden"
    (RAIZ / "datos/medidas/21-palabras.txt").write_text("\n".join(listas["1"]) + "\n")
    versiones = [dict(etapas=[round(median(c)) for c in zip(*r)], total=round(median(sum(x) for x in r)), menor=min(sum(x) for x in r), mayor=sorted(sum(x) for x in r)[-3]) for r in (v[k] for k in "1234")]
    # programas enteros, con el arranque: Python, C y Rust (los de los libros hermanos) y los dos de este
    for p in ("programas/21-quijote-1.mojo", "programas/21-quijote-3.mojo", "programas/21-quijote-4.mojo"): compila(p, MAX)
    py = str(Path(MAX).parent / "python"); subprocess.run(["rustc", "-O", str(RAIZ / "herramientas/medidas/21-palabras.rs"), "-o", str(DIR / "rs")], check=True, capture_output=True)
    ordenes = dict(python=[py, str(RAIZ / "herramientas/medidas/21-palabras.py")], rust=[str(DIR / "rs")], mojo_1=[str(DIR / "21-quijote-1")], mojo_3=[str(DIR / "21-quijote-3")], mojo_4=[str(DIR / "21-quijote-4")])
    if os.environ.get("LIBRO_C"): subprocess.run(["gcc", "-O3", os.environ["LIBRO_C"] + "/programas/26-palabras-6.c", "-o", str(DIR / "c")], check=True); ordenes["c"] = [str(DIR / "c")]
    bien = [l.split() for l in corre_en(*ordenes["mojo_1"]).splitlines()]
    for n, o in ordenes.items(): assert [l.split() for l in corre_en(*o).splitlines()][:11] == bien, n
    t = {n: reloj(o) for n, o in ordenes.items()}
    guarda("21-etapas", "las cuatro versiones por etapas (leer, minúsculas, contar y ordenar), en µs, y los programas enteros, en ms", "41 ejecuciones, la mediana", versiones=versiones, programas=t); print("  ", versiones, t)


def cap22():
    from PIL import Image
    compila("herramientas/medidas/22-tiempos.mojo", MAX); exe = DIR / "22-tiempos"; ts = {}
    for _ in range(21):
        for l in corre_en(exe).splitlines(): n, x = l.split(); ts.setdefault(n, []).append(int(x))
    assert set(ts.pop("distintos")) == {0}
    m = {n: median(x) for n, x in ts.items()}
    py = [l.split() for l in subprocess.run([str(Path(MAX).parent / "python"), str(RAIZ / "herramientas/medidas/22-mandelbrot.py")], check=True, capture_output=True, text=True).stdout.splitlines()]
    v = [int(x) for x in corre_en(exe, "imagen").split()]
    assert {int(p[2]) for p in py} == {sum(v)}, "no salen las mismas vueltas que en Python"
    for p in py: m[p[0]] = round(float(p[1]) * 1000)
    # los colores se ponen aquí; las vueltas son las de Mojo
    from math import log
    claro, vino, tinta = (246, 240, 238), (122, 31, 54), (17, 17, 17)
    mezcla = lambda a, b, t: tuple(round(x + (y - x) * t) for x, y in zip(a, b))
    color = [tinta if n == 200 else mezcla(claro, vino, min(1, log(max(n, 1)) / log(60))) for n in range(201)]
    im = Image.new("RGB", (960, 720)); im.putdata([color[n] for n in v]); im.quantize(64).save(RAIZ / "datos/medidas/22-mandelbrot.png", optimize=True)
    orb = []
    for l in corre_en(exe, "orbitas").splitlines():
        p = l.split()
        if p[0] == "c": orb.append(dict(c=[float(p[1]), float(p[2])], vueltas=int(p[3]), z=[]))
        else: orb[-1]["z"].append([round(float(p[1]), 4), round(float(p[2]), 4)])
    f, c = 615, 664; g = [int(l.split()[1]) for l in corre_en(exe, "tanda", str(f), str(c)).splitlines()]
    assert g == v[f * 960 + c:f * 960 + c + 8]
    guarda("22-orbitas", "el camino de z para seis puntos, hasta 40 vueltas", "herramientas/medidas/22-tiempos.mojo orbitas", puntos=orb)
    guarda("22-tanda", "las vueltas de ocho puntos vecinos, y cuánto del trabajo de las tandas de ocho es útil en todo el dibujo", "herramientas/medidas/22-tiempos.mojo tanda", vueltas=g, util=round(sum(v) / sum(8 * max(v[i:i + 8]) for i in range(0, len(v), 8)), 3))
    guarda("22-tiempos", "el dibujo de 960 × 720 con 200 vueltas como mucho, en µs", "21 ejecuciones, la mediana; Python y NumPy, una", total_vueltas=sum(v), medianas=m); print("  ", m)


for c in sys.argv[1:] or ["13", "15", "16", "17", "18", "19", "20", "21", "22"]: globals()["cap" + c]()
