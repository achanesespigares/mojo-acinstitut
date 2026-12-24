from std.algorithm import vectorize
from std.sys import simd_width_of


def a_fahrenheit(mut t: List[Float64]):
    var p = t.unsafe_ptr()

    def tanda[ancho: Int](i: Int) {mut p}:
        var c = p.unsafe_load[width=ancho](i)
        p.unsafe_store(i, c * 1.8 + 32)

    vectorize[simd_width_of[DType.float64]()](len(t), tanda)


def main():
    var t: List[Float64] = [0, 10, 20, 30, 37, 100, -40, 15, 25, 5]
    a_fahrenheit(t)
    print(t)
