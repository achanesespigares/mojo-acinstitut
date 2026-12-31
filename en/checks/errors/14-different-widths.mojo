def main():
    var a = SIMD[DType.float64, 4](1)
    var b = SIMD[DType.float64, 8](1)
    print(a + b)
