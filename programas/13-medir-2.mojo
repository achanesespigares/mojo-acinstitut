from std.benchmark import keep
from std.time import perf_counter_ns

def suma(v: List[Float64]) -> Float64:
    var s = 0.0
    for x in v:
        s += x
    return s


def main():
    var v = List[Float64](length=10_000, fill=0.5)
    var tiempos = List[Int]()
    for _ in range(61):
        var antes = perf_counter_ns()
        keep(suma(v))
        tiempos.append(perf_counter_ns() - antes)
    print(tiempos)
