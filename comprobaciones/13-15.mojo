# Lo que afirman los ejercicios y apartados de los capítulos 13 y 15.
from std.algorithm import vectorize
from std.sys import simd_width_of

def la_menor(t: List[Int]) -> Int:
    var menor = t[0]
    for x in t:
        if x < menor:
            menor = x
    return menor

def doble(mut v: List[Float64]):
    var p = v.unsafe_ptr()

    def tanda[ancho: Int](i: Int) {mut p}:
        p.unsafe_store(i, p.unsafe_load[width=ancho](i) * 2)

    vectorize[simd_width_of[DType.float64]()](len(v), tanda)

def distancia(a: List[Float64], b: List[Float64]) -> Float64:
    var p = a.unsafe_ptr()
    var q = b.unsafe_ptr()
    var suma = 0.0

    def tanda[ancho: Int](i: Int) {imm p, imm q, mut suma}:
        var d = p.unsafe_load[width=ancho](i) - q.unsafe_load[width=ancho](i)
        suma += (d * d).reduce_add()

    vectorize[4](len(a), tanda)
    return suma

def llamadas[n: Int](cuantos: Int) -> Int:
    var c = 0
    def tanda[ancho: Int](i: Int) {mut c, imm cuantos}:
        c += 1
        if cuantos == 27: print("  ", ancho, i)
    vectorize[n](cuantos, tanda)
    return c

def main():
    print("13.4", la_menor([5196, 5150, 5153]))
    print("15.1"); print(llamadas[8](27))
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    doble(v)
    print("15.3", v)
    print("15.5", distancia([1, 2, 3, 4, 5], [1, 1, 1, 1, 1]))
    print("15.6", llamadas[64](63), llamadas[8](63), "y 16 carriles con 10:", llamadas[16](10))
