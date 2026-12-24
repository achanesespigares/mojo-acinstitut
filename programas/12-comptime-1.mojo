def factorial(n: Int) -> Int:
    var f = 1
    for k in range(2, n + 1):
        f *= k
    return f


def main():
    comptime CINCO = factorial(5)
    var a = CINCO
    var b = factorial(3)
    print(a, b)
