from max.algorithm import parallelize

def primos(desde: Int, hasta: Int) -> Int:
    var cuantos = 0
    for n in range(max(desde, 2), hasta):
        var d = 2
        while d * d <= n and n % d != 0:
            d += 1
        if d * d > n:
            cuantos += 1
    return cuantos


def main():
    var parte = List[Int](length=8, fill=0)

    def trozo(k: Int) {mut parte}:
        parte[k] = primos(k * 50_000, (k + 1) * 50_000)

    parallelize(trozo, 8)

    var total = 0
    for x in parte:
        total += x
    print(parte)
    print(total)
