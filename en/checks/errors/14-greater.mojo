def main():
    var grades = SIMD[DType.float64, 4](7, 3, 9, 4)
    if grades > 5:
        print("pass")
