from std.benchmark import Unit, keep, run

def suma(v: List[Float64]) -> Float64:
    var s = 0.0
    for x in v:
        s += x
    return s


def main() raises:
    var v = List[Float64](length=10_000, fill=0.5)

    def prueba() {imm v}:
        keep(suma(v))

    var r = run(prueba)
    print(r.mean(Unit.us), "µs de media, en", r.iters(), "veces")
