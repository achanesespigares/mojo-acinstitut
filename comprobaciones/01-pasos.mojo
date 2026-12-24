def pasos(inicio: Int) -> Int:
    var n = inicio
    var p = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 == 1 else n // 2
        p += 1
    return p


def main():
    var mejor = 0
    var record = 0
    for n in range(1, 300_000):
        var p = pasos(n)
        if p > record:
            record = p
            mejor = n
    print(mejor, record)
