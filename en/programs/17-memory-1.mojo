from std.benchmark import keep
from std.time import perf_counter_ns

comptime N = 4096


def by_rows(m: List[Float64]) -> Float64:
    var s = 0.0
    for r in range(N):
        for c in range(N):
            s += m[r * N + c]
    return s


def by_columns(m: List[Float64]) -> Float64:
    var s = 0.0
    for c in range(N):
        for r in range(N):
            s += m[r * N + c]
    return s


def main():
    var m = List[Float64](length=N * N, fill=0.5)
    keep(by_rows(m))
    var a = perf_counter_ns()
    keep(by_rows(m))
    var b = perf_counter_ns()
    keep(by_columns(m))
    var c = perf_counter_ns()
    print("by rows:   ", (b - a) // 1000, "µs")
    print("by columns:", (c - b) // 1000, "µs")
