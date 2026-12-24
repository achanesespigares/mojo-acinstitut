# Cuánto tarda una lectura según lo que ocupa la lista: cada casilla dice cuál es la siguiente, en desorden.
# Una casilla por línea de 64 bytes. La menor de cinco medidas de 2 millones de lecturas, en ns por lectura.
from std.benchmark import keep
from std.time import perf_counter_ns

def main():
    var kb = 8
    while kb <= 131072:
        var n = kb * 1024 // 64
        var sig = List[Int](length=n * 8, fill=0)
        var orden = List[Int](length=n, fill=0)
        for i in range(n): orden[i] = i
        var x: UInt64 = 88172645463325252
        for i in range(n - 1, 0, -1):
            x ^= x << 13
            x ^= x >> 7
            x ^= x << 17
            var j = Int(x % UInt64(i))
            var t = orden[i]
            orden[i] = orden[j]
            orden[j] = t
        for i in range(n): sig[orden[i] * 8] = orden[(i + 1) % n] * 8
        var p = sig.unsafe_ptr()
        var pos = 0
        for _ in range(n): pos = p.unsafe_load(pos)
        var mejor = 1e18
        for _ in range(5):
            var t = perf_counter_ns()
            for _ in range(2_000_000): pos = p.unsafe_load(pos)
            keep(pos)
            mejor = min(mejor, Float64(perf_counter_ns() - t) / 2e6)
        print(kb, mejor)
        kb *= 2
