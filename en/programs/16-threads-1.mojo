from max.algorithm import parallelize

def primes(start: Int, end: Int) -> Int:
    var count = 0
    for n in range(max(start, 2), end):
        var d = 2
        while d * d <= n and n % d != 0:
            d += 1
        if d * d > n:
            count += 1
    return count


def main():
    var parts = List[Int](length=8, fill=0)

    def chunk(k: Int) {mut parts}:
        parts[k] = primes(k * 50_000, (k + 1) * 50_000)

    parallelize(chunk, 8)

    var total = 0
    for x in parts:
        total += x
    print(parts)
    print(total)
