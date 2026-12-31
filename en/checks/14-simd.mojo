# What chapter 14 says and no viewer shows: sections 5 and 6, and the answers to the exercises.
from std.sys import simd_width_of

def main():
    print("lanes", simd_width_of[DType.float64](), simd_width_of[DType.float32](), simd_width_of[DType.int8]())
    var v = List[Float64](length=1000, fill=0.1)
    var one_by_one = 0.0
    for x in v:
        one_by_one += x
    var p = v.unsafe_ptr()
    var sums = SIMD[DType.float64, 4](0)
    for i in range(0, len(v), 4):
        sums += p.unsafe_load[width=4](i)
    print("0.1 a thousand times", one_by_one, sums.reduce_add())
    # exercise 1
    var a = SIMD[DType.float64, 4](2, 4, 6, 8)
    var b = SIMD[DType.float64, 4](1, 1, 2, 2)
    var c = a * b + a
    print("ex 1", c, c.reduce_add())
    # exercise 2
    print("ex 2", 100 // 8, 100 % 8)
    # exercise 3
    var t: List[Float64] = [12, 31, 8, 25, 19, 28, 33, 7]
    var q = t.unsafe_ptr()
    var largest = q.unsafe_load[width=4](0)
    for i in range(4, len(t), 4):
        largest = max(largest, q.unsafe_load[width=4](i))
    print("ex 3", largest, largest.reduce_max())
    # exercise 5
    var grades = SIMD[DType.float64, 8](7, 3, 9, 4, 5, 10, 2, 6)
    var ones = SIMD[DType.float64, 8](1)
    print("ex 5", grades.ge(5).select(ones, 0).reduce_add())
