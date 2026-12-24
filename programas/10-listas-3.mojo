def busca(notas: List[Int], cual: Int) -> Optional[Int]:
    for i in range(len(notas)):
        if notas[i] == cual:
            return i
    return None


def main():
    var notas: List[Int] = [5, 8]
    var ocho = busca(notas, 8)
    var diez = busca(notas, 10)
    if ocho:
        print("El 8 está en el sitio", ocho.value())
    if not diez:
        print("No hay ningún 10")
