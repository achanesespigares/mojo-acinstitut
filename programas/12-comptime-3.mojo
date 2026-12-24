def repite[veces: Int](texto: String):
    for _ in range(veces):
        print(texto)


def main():
    var n = 3
    repite[n]("hola")
