from std.time import perf_counter_ns
def total(v: List[Float64]) -> Float64:
    return v[0] + v[len(v) - 1]
def main():
    var v = List[Float64](length=10_000_000, fill=1.5)
    var t1: List[Float64] = []
    var t2: List[Float64] = []
    var s = 0.0
    for _ in range(15):
        var a = perf_counter_ns()
        var c = v.copy()
        s += total(c)
        var b = perf_counter_ns()
        s += total(v)
        var d = perf_counter_ns()
        t1.append(Float64(b - a) / 1e6)
        t2.append(Float64(d - b))
    sort(t1)
    sort(t2)
    print("copiar ms", t1[7], "prestar ns", t2[7], s)
