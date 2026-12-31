def steps(n):
    s = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 else n // 2
        s += 1
    return s

def main():
    best = 0
    record = 0
    for n in range(1, 300_000):
        s = steps(n)
        if s > record:
            record = s
            best = n
    print(best, record)

main()
