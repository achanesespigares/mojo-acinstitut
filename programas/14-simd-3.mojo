def main():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8]
    var p = v.unsafe_ptr()
    var sumas = SIMD[DType.float64, 4](0)
    for i in range(0, len(v), 4):
        var x = p.unsafe_load[width=4](i)
        sumas += x * x
    print(sumas.reduce_add())
