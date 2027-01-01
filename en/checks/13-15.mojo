# What the exercises and sections of chapters 13 and 15 say.
from std.algorithm import vectorize
from std.sys import simd_width_of

def fastest(t: List[Int]) -> Int:
    var smallest = t[0]
    for x in t:
        if x < smallest:
            smallest = x
    return smallest

def double(mut v: List[Float64]):
    var p = v.unsafe_ptr()

    def batch[width: Int](i: Int) {mut p}:
        p.unsafe_store(i, p.unsafe_load[width=width](i) * 2)

    vectorize[simd_width_of[DType.float64]()](len(v), batch)

def distance(a: List[Float64], b: List[Float64]) -> Float64:
    var p = a.unsafe_ptr()
    var q = b.unsafe_ptr()
    var total = 0.0

    def batch[width: Int](i: Int) {imm p, imm q, mut total}:
        var d = p.unsafe_load[width=width](i) - q.unsafe_load[width=width](i)
        total += (d * d).reduce_add()

    vectorize[4](len(a), batch)
    return total

def calls[n: Int](count: Int) -> Int:
    var c = 0
    def batch[width: Int](i: Int) {mut c, imm count}:
        c += 1
        if count == 27: print("  ", width, i)
    vectorize[n](count, batch)
    return c

def main():
    print("13.4", fastest([5196, 5150, 5153]))
    print("15.1"); print(calls[8](27))
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    double(v)
    print("15.3", v)
    print("15.5", distance([1, 2, 3, 4, 5], [1, 1, 1, 1, 1]))
    print("15.6", calls[64](63), calls[8](63), "and 16 lanes with 10:", calls[16](10))
