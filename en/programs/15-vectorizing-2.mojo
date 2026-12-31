from std.algorithm import vectorize
from std.sys import simd_width_of


def to_fahrenheit(mut t: List[Float64]):
    var p = t.unsafe_ptr()

    def batch[width: Int](i: Int) {mut p}:
        var c = p.unsafe_load[width=width](i)
        p.unsafe_store(i, c * 1.8 + 32)

    vectorize[simd_width_of[DType.float64]()](len(t), batch)


def main():
    var t: List[Float64] = [0, 10, 20, 30, 37, 100, -40, 15, 25, 5]
    to_fahrenheit(t)
    print(t)
