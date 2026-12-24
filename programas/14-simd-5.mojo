def main():
    var notas = SIMD[DType.float64, 4](7, 3, 9, 4)
    var aprueba = notas.ge(5)
    var puntos = aprueba.select(notas, 0)
    print(aprueba)
    print(puntos)
    print(puntos.reduce_add())
