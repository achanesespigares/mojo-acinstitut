def primes(end: Int) -> Int:
    var count = 0
    for n in range(2, end):
        var d = 2
        var is_it = True
        while d * d <= n:
            if n % d == 0:
                is_it = False
                break
            d += 1
        if is_it:
            count += 1
    return count

def main():
    comptime P = primes(200_000)
    print(P)
