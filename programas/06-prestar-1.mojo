def total(notas: List[Int]) -> Int:
    var suma = 0
    for n in notas:
        suma += n
    return suma


def main():
    var clase: List[Int] = [7, 8, 9]
    var t = total(clase)
    print(clase, t)
