def main():
    var a = SIMD[DType.int64, 4](1, 2, 3, 4)
    var b = SIMD[DType.float64, 4](0.5)
    print(a + b)
