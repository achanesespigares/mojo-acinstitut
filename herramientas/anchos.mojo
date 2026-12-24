# Mide cuánto tarda la suma de cuadrados con cada ancho. Escribe una línea por ancho: ancho y mediana en ns.
from std.time import perf_counter_ns
from std.benchmark import keep

def suma_cuadrados[ancho: Int](v: List[Float64]) -> Float64:
    var p = v.unsafe_ptr()
    var sumas = SIMD[DType.float64, ancho](0)
    for i in range(0, len(v), ancho):
        var x = p.unsafe_load[width=ancho](i)
        sumas += x * x
    return sumas.reduce_add()

def mide[ancho: Int](v: List[Float64]):
    var t = List[Int]()
    for _ in range(1001):
        var a = perf_counter_ns()
        var r = suma_cuadrados[ancho](v)
        var b = perf_counter_ns()
        keep(r)
        t.append(Int(b - a))
    sort(t)
    print(ancho, t[500], suma_cuadrados[ancho](v))

def main():
    var v = List[Float64](capacity=8192)
    for i in range(8192):
        v.append(Float64(i % 100))
    mide[1](v)
    mide[2](v)
    mide[4](v)
    mide[8](v)
    mide[16](v)
    mide[32](v)
    mide[64](v)
