from std.time import perf_counter_ns

def add_up(v: List[Float64]) -> Float64:
    var s = 0.0
    for x in v:
        s += x
    return s


def main():
    var v = List[Float64](length=10_000, fill=0.5)
    var start = perf_counter_ns()
    var s = add_up(v)
    var end = perf_counter_ns()
    print(s, "in", end - start, "ns")
