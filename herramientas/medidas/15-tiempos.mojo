# De Celsius a Fahrenheit y suma de cuadrados, 8192 números: de uno en uno, a mano y con vectorize. Mediana de 1001, en ns.
from std.algorithm import vectorize
from std.benchmark import keep, clobber_memory
from std.time import perf_counter_ns

comptime N = 8192

def mediana(mut t: List[Int]) -> Int:
    sort(t)
    return t[len(t) // 2]

def uno(mut t: List[Float64]):
    var p = t.unsafe_ptr()
    for i in range(len(t)):
        p.unsafe_store(i, p.unsafe_load(i) * 0.999 + 0.001)

def mano(mut t: List[Float64]):
    var p = t.unsafe_ptr()
    var enteras = len(t) // 8 * 8
    for i in range(0, enteras, 8):
        p.unsafe_store(i, p.unsafe_load[width=8](i) * 0.999 + 0.001)
    for i in range(enteras, len(t)):
        p.unsafe_store(i, p.unsafe_load(i) * 0.999 + 0.001)

def con[ancho: Int, u: Int](mut t: List[Float64]):
    var p = t.unsafe_ptr()
    def tanda[w: Int](i: Int) {mut p}:
        p.unsafe_store(i, p.unsafe_load[width=w](i) * 0.999 + 0.001)
    vectorize[ancho, unroll_factor=u](len(t), tanda)

def suma_uno(t: List[Float64]) -> Float64:
    var s = 0.0
    for x in t: s += x * x
    return s

def suma_con[ancho: Int, u: Int](t: List[Float64]) -> Float64:
    var p = t.unsafe_ptr()
    var s = 0.0
    def tanda[w: Int](i: Int) {imm p, mut s}:
        var x = p.unsafe_load[width=w](i)
        s += (x * x).reduce_add()
    vectorize[ancho, unroll_factor=u](len(t), tanda)
    return s

def cambia[f: def(mut t: List[Float64]) thin -> None](nombre: String):
    var t = List[Float64](length=N, fill=1.5)
    var m = List[Int]()
    for _ in range(1001):
        var a = perf_counter_ns()
        f(t)
        clobber_memory()
        m.append(perf_counter_ns() - a)
    print(nombre, mediana(m))

def suma[f: def(t: List[Float64]) thin -> Float64](nombre: String):
    var t = List[Float64](length=N, fill=1.5)
    var m = List[Int]()
    for _ in range(1001):
        var a = perf_counter_ns()
        keep(f(t))
        m.append(perf_counter_ns() - a)
    print(nombre, mediana(m))

def main():
    cambia[uno]("cambia-uno")
    cambia[mano]("cambia-mano")
    cambia[con[1, 1]]("cambia-1")
    cambia[con[4, 1]]("cambia-4")
    cambia[con[8, 1]]("cambia-8")
    cambia[con[8, 4]]("cambia-8x4")
    suma[suma_uno]("suma-uno")
    suma[suma_con[8, 1]]("suma-8")
    suma[suma_con[8, 4]]("suma-8x4")
