def main():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    var p = v.unsafe_ptr()
    var sums = SIMD[DType.float64, 4](0)
    var full = len(v) // 4 * 4
    for i in range(0, full, 4):
        var x = p.unsafe_load[width=4](i)
        sums += x * x
    var total = sums.reduce_add()
    for i in range(full, len(v)):
        total += v[i] * v[i]
    print(total)
