# Quién hace cada trozo y cuándo (µs desde el principio): modo, total y, por trozo, hilo, inicio y fin.
from max.algorithm import parallelize
from std.ffi import external_call
from std.time import perf_counter_ns

def primos(desde: Int, hasta: Int) -> Int:
    var cuantos = 0
    for n in range(max(desde, 2), hasta):
        var d = 2
        while d * d <= n and n % d != 0:
            d += 1
        if d * d > n:
            cuantos += 1
    return cuantos

def main():
    for modo in range(3):
        var a = List[Int](length=8, fill=0)
        var b = List[Int](length=8, fill=0)
        var h = List[Int](length=8, fill=0)
        var r = List[Int](length=8, fill=0)
        var t0 = perf_counter_ns()
        def trozo(k: Int) {mut a, mut b, mut h, mut r, imm t0}:
            h[k] = Int(external_call["gettid", Int32]())
            a[k] = perf_counter_ns() - t0
            r[k] = primos(k * 50_000, (k + 1) * 50_000)
            b[k] = perf_counter_ns() - t0
        if modo == 0:
            for k in range(8): trozo(k)
        elif modo == 1: parallelize(trozo, 8)
        else: parallelize(trozo, 8, 8)
        print("modo", modo, (perf_counter_ns() - t0) // 1000)
        for k in range(8): print(k, h[k], a[k] // 1000, b[k] // 1000, r[k])
