def vacia(notas: List[Int]):
    notas[0] = 0


def main():
    var c: List[Int] = [1, 2]
    vacia(c)
    print(c)
