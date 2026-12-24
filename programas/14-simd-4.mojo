def main():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    var p = v.unsafe_ptr()
    var sumas = SIMD[DType.float64, 4](0)
    var enteras = len(v) // 4 * 4
    for i in range(0, enteras, 4):
        var x = p.unsafe_load[width=4](i)
        sumas += x * x
    var suma = sumas.reduce_add()
    for i in range(enteras, len(v)):
        suma += v[i] * v[i]
    print(suma)
