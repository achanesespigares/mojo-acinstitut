from std.benchmark import keep
from std.time import perf_counter_ns

comptime N = 4096


def por_filas(m: List[Float64]) -> Float64:
    var s = 0.0
    for f in range(N):
        for c in range(N):
            s += m[f * N + c]
    return s


def por_columnas(m: List[Float64]) -> Float64:
    var s = 0.0
    for c in range(N):
        for f in range(N):
            s += m[f * N + c]
    return s


def main():
    var m = List[Float64](length=N * N, fill=0.5)
    keep(por_filas(m))
    var a = perf_counter_ns()
    keep(por_filas(m))
    var b = perf_counter_ns()
    keep(por_columnas(m))
    var c = perf_counter_ns()
    print("por filas:   ", (b - a) // 1000, "µs")
    print("por columnas:", (c - b) // 1000, "µs")
