def pasa(mut destino: List[Int], origen: List[Int]):
    for n in origen:
        destino.append(n)


def main():
    var clase: List[Int] = [7, 8]
    pasa(clase, clase)
    print(clase)
