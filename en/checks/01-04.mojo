# What chapters 1 to 4 say and no viewer shows: sizes, limits, loose functions, and exercises.
from std.sys import size_of

def passing_average(grades: List[Float64]) -> Float64:
    var total = 0.0
    var num_passed = 0
    for grade in grades:
        if grade < 5:
            continue
        total += grade
        num_passed += 1
    return total / Float64(num_passed)

def price(base: Float64, vat: Float64 = 21) -> Float64:
    return base * (1 + vat / 100)

def double(x: Int) -> Int:
    return 2 * x

def double(x: String) -> String:
    return x + x

def split(total: Int, among: Int) -> Tuple[Int, Int]:
    return total // among, total % among

def factorial(n: Int) -> Int:
    if n == 0:
        return 1
    return n * factorial(n - 1)

def steps(start: Int) -> Int:
    var n = start
    var s = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 == 1 else n // 2
        s += 1
    return s

def main():
    print("ch 1: steps", steps(6), steps(7), steps(230_631))
    print("ch 2: bytes", size_of[Int](), size_of[Float64](), size_of[Bool](), size_of[Int8](), size_of[String](), size_of[List[Float64]]())
    print("ch 2: limits", Int.max, Int8.min, Int8.max, UInt8.max)
    var a = 0.1
    var b = 0.2
    print("ch 2: 0.1 + 0.2", 0.1 + 0.2, a + b, 7 / 2)
    var m = 3.9
    print("ch 2: Int(3.9)", Int(m))
    var c = 26
    var minutes = 135
    print("ch 2: ex", minutes // 60, minutes % 60, c * 9 // 5 + 32, Float64(c) * 9 / 5 + 32)
    var total = 20
    var exams = 3
    print("ch 2: ex 3", Float64(total / exams), Float64(total) / Float64(exams))
    var u: UInt8 = 250
    u += 10
    var n = -7
    print("ch 2: ex 5 and 6", u, n // 2, n / 2, n % 2)
    print("ch 3: factorial", factorial(20), factorial(21))
    print("ch 4:", price(100), price(100, vat=4), double(4), double("ha"), factorial(5))
    var each, left_over = split(17, 5)
    print("ch 4:", each, left_over, passing_average([7, 3, 9, 8]), passing_average([5, 4, 6]), passing_average([1, 2]))
