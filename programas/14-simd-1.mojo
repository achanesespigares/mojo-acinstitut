def main():
    var a = SIMD[DType.float64, 4](1, 2, 3, 4)
    var b = a * a
    var c = b + 10
    var total = c.reduce_add()
    print(total)
