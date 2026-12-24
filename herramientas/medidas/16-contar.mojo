from max.algorithm import parallelize
from std.atomic import Atomic
from std.benchmark import keep
from std.time import perf_counter_ns

def mediana(mut t: List[Int]) -> Int:
    sort(t)
    return t[len(t) // 2]

def main():
    var notas = List[Int](length=1_000_000, fill=0)
    for i in range(len(notas)): notas[i] = i * 7919 % 11
    var a = List[Int](); var b = List[Int](); var c = List[Int](); var d = List[Int](); var e = List[Int]()
    var ok = 0
    for _ in range(51):
        var t = perf_counter_ns()
        var s = 0
        for i in range(len(notas)):
            if notas[i] >= 5: s += 1
        keep(s)
        a.append(perf_counter_ns() - t)
        var parte = List[Int](length=2, fill=0)
        def mitad(k: Int) {imm notas, mut parte}:
            var mios = 0
            for i in range(k * 500_000, (k + 1) * 500_000):
                if notas[i] >= 5: mios += 1
            parte[k] = mios
        t = perf_counter_ns()
        parallelize(mitad, 2)
        keep(parte[0] + parte[1])
        b.append(perf_counter_ns() - t)
        var at = Atomic[Int64](0)
        def mitad2(k: Int) {imm notas, mut at}:
            for i in range(k * 500_000, (k + 1) * 500_000):
                if notas[i] >= 5: _ = at.fetch_add(1)
        t = perf_counter_ns()
        parallelize(mitad2, 2)
        c.append(perf_counter_ns() - t)
        ok += Int(at.load() == 545454)
        def nada(k: Int) {mut parte}: parte[k] = k
        t = perf_counter_ns()
        parallelize(nada, 2)
        d.append(perf_counter_ns() - t)
        t = perf_counter_ns()
        nada(0); nada(1)
        keep(parte[0])
        e.append(perf_counter_ns() - t)
    print("uno", mediana(a), "parte", mediana(b), "atomico", mediana(c), ok, "vacio", mediana(d), "vacio-seguido", mediana(e))
    print("min uno", a[0], "parte", b[0], "atomico", c[0], "vacio", d[0])
