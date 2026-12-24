def main():
    var notas = SIMD[DType.float64, 4](7, 3, 9, 4)
    if notas > 5:
        print("aprobado")
