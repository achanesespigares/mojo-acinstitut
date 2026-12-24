from std.benchmark import keep
from std.time import perf_counter_ns

def suma(v: List[Float64]) -> Float64:
    var s = 0.0
    for x in v:
        s += x
    return s


def main():
    var v = List[Float64](length=10_000, fill=0.5)
    var a = perf_counter_ns()
    _ = suma(v)
    var b = perf_counter_ns()
    keep(suma(v))
    var c = perf_counter_ns()
    print("sin usarla:", b - a, "ns")
    print("con keep:  ", c - b, "ns")
