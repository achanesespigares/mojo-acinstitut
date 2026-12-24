def pasos(n):
    p = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 else n // 2
        p += 1
    return p

def main():
    mejor = 0
    record = 0
    for n in range(1, 300_000):
        p = pasos(n)
        if p > record:
            record = p
            mejor = n
    print(mejor, record)

main()
