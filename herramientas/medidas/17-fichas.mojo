from std.benchmark import keep
from std.time import perf_counter_ns
from std.sys import size_of

@fieldwise_init
struct Alumno(Copyable):
    var nota: Float64
    var edad: Float64
    var altura: Float64
    var grupo: Float64
    var faltas: Float64
    var a: Float64
    var b: Float64
    var c: Float64

def main():
    var n = 2_000_000
    var fichas = List[Alumno](capacity=n)
    var notas = List[Float64](capacity=n)
    for i in range(n):
        fichas.append(Alumno(Float64(i % 11), 0, 0, 0, 0, 0, 0, 0))
        notas.append(Float64(i % 11))
    print(size_of[Alumno]())
    var x = List[Int](); var y = List[Int](); var z = List[Int]()
    for _ in range(21):
        var t = perf_counter_ns()
        var s = 0.0
        for i in range(n): s += fichas[i].nota
        keep(s)
        x.append(perf_counter_ns() - t)
        t = perf_counter_ns()
        s = 0.0
        for i in range(n): s += notas[i]
        keep(s)
        y.append(perf_counter_ns() - t)
    sort(x); sort(y)
    print("fichas", x[10], "notas", y[10])
    var g = List[Float64](length=4096 * 4096, fill=0.5)
    for _ in range(9):
        var t = perf_counter_ns()
        var h = g.copy()
        keep(h[5])
        z.append(perf_counter_ns() - t)
    sort(z); print("copia", z[4])
