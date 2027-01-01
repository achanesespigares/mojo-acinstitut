def steps(start: Int) -> Int:
    var n = start
    var s = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 == 1 else n // 2
        s += 1
    return s


def main():
    var best = 0
    var record = 0
    for n in range(1, 300_000):
        var s = steps(n)
        if s > record:
            record = s
            best = n
    print(best, record)
