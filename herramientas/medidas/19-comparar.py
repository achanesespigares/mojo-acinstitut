"""Python contra Mojo llamado desde Python, en ns: contar primos según n, un viaje casi vacío y sumar los cuadrados de un vector."""
import json, pathlib, sys, time
RAIZ = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(RAIZ / "programas"), str(RAIZ / "herramientas/medidas")]
import mojo.importer, cuentas, viajes, numpy as np

def primos(n):
    cuantos = 0
    for k in range(2, n):
        d = 2
        while d * d <= k and k % d != 0:
            d += 1
        if d * d > k:
            cuantos += 1
    return cuantos

def doble(n): return int(n) * 2

def mediana(f, veces, n=15):
    t = []
    for _ in range(n):
        a = time.perf_counter_ns()
        for _ in range(veces): f()
        t.append((time.perf_counter_ns() - a) / veces)
    return sorted(t)[n // 2]

sal = dict(primos=[], python=sys.version.split()[0], numpy=np.__version__)
for n in (3, 10, 30, 100, 1000, 10000, 100000):
    assert primos(n) == cuentas.primos(n)
    r = 20000 if n <= 30 else 1000 if n <= 100 else 20 if n <= 1000 else 1
    sal["primos"].append(dict(n=n, hay=primos(n), python=round(mediana(lambda: primos(n), r)), mojo=round(mediana(lambda: cuentas.primos(n), r))))
sal["doble"] = dict(python=round(mediana(lambda: doble(7), 100000), 1), mojo=round(mediana(lambda: viajes.doble(7), 100000), 1))
v = np.arange(1_000_000, dtype="float64") / 1000; l = v.tolist()
assert abs(viajes.cuadrados(v) / float((v * v).sum()) - 1) < 1e-9      # el orden de las sumas cambia los últimos decimales
sal["cuadrados"] = dict(python=round(mediana(lambda: sum(x * x for x in l), 1)), numpy=round(mediana(lambda: (v * v).sum(), 5)), mojo=round(mediana(lambda: viajes.cuadrados(v), 5)))
print(json.dumps(sal))
