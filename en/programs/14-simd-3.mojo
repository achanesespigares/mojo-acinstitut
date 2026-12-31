def main():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8]
    var p = v.unsafe_ptr()
    var sums = SIMD[DType.float64, 4](0)
    for i in range(0, len(v), 4):
        var x = p.unsafe_load[width=4](i)
        sums += x * x
    print(sums.reduce_add())
