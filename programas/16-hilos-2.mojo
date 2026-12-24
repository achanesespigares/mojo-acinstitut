from max.algorithm import parallelize

def main():
    var notas = List[Int](length=1_000_000, fill=0)
    for i in range(len(notas)):
        notas[i] = i * 7919 % 11
    var aprobados = 0

    def media_lista(k: Int) {imm notas, mut aprobados}:
        for i in range(k * 500_000, (k + 1) * 500_000):
            if notas[i] >= 5:
                aprobados += 1

    media_lista(0)
    media_lista(1)
    print("una detrás de otra:", aprobados)

    aprobados = 0
    parallelize(media_lista, 2)
    print("las dos a la vez:  ", aprobados)
