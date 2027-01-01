from std.benchmark import keep
from std.time import perf_counter_ns

def add_up(v: List[Float64]) -> Float64:
    var s = 0.0
    for x in v:
        s += x
    return s


def main():
    var v = List[Float64](length=10_000, fill=0.5)
    var a = perf_counter_ns()
    _ = add_up(v)
    var b = perf_counter_ns()
    keep(add_up(v))
    var c = perf_counter_ns()
    print("not used: ", b - a, "ns")
    print("with keep:", c - b, "ns")
