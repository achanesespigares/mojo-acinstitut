def primos(hasta: Int) -> Int:
    var cuantos = 0
    for n in range(2, hasta):
        var d = 2
        var es = True
        while d * d <= n:
            if n % d == 0:
                es = False
                break
            d += 1
        if es:
            cuantos += 1
    return cuantos

def main():
    comptime P = primos(200_000)
    print(P)
