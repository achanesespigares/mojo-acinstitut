# Lo que el capítulo 14 afirma y no sale en un visualizador: apartados 5 y 6, y las soluciones de los ejercicios.
from std.sys import simd_width_of

def main():
    print("carriles", simd_width_of[DType.float64](), simd_width_of[DType.float32](), simd_width_of[DType.int8]())
    var v = List[Float64](length=1000, fill=0.1)
    var una = 0.0
    for x in v:
        una += x
    var p = v.unsafe_ptr()
    var sumas = SIMD[DType.float64, 4](0)
    for i in range(0, len(v), 4):
        sumas += p.unsafe_load[width=4](i)
    print("0.1 mil veces", una, sumas.reduce_add())
    # ejercicio 1
    var a = SIMD[DType.float64, 4](2, 4, 6, 8)
    var b = SIMD[DType.float64, 4](1, 1, 2, 2)
    var c = a * b + a
    print("ej 1", c, c.reduce_add())
    # ejercicio 2
    print("ej 2", 100 // 8, 100 % 8)
    # ejercicio 3
    var t: List[Float64] = [12, 31, 8, 25, 19, 28, 33, 7]
    var q = t.unsafe_ptr()
    var mayores = q.unsafe_load[width=4](0)
    for i in range(4, len(t), 4):
        mayores = max(mayores, q.unsafe_load[width=4](i))
    print("ej 3", mayores, mayores.reduce_max())
    # ejercicio 5
    var notas = SIMD[DType.float64, 8](7, 3, 9, 4, 5, 10, 2, 6)
    var unos = SIMD[DType.float64, 8](1)
    print("ej 5", notas.ge(5).select(unos, 0).reduce_add())
