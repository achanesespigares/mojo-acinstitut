from std.benchmark import Unit, keep, run

def add_up(v: List[Float64]) -> Float64:
    var s = 0.0
    for x in v:
        s += x
    return s


def main() raises:
    var v = List[Float64](length=10_000, fill=0.5)

    def trial() {imm v}:
        keep(add_up(v))

    var r = run(trial)
    print(r.mean(Unit.us), "µs on average, in", r.iters(), "runs")
