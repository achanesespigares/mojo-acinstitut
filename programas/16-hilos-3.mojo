from max.algorithm import parallelize

def main():
    var notas = List[Int](length=1_000_000, fill=0)
    for i in range(len(notas)):
        notas[i] = i * 7919 % 11
    var parte = List[Int](length=2, fill=0)

    def media_lista(k: Int) {imm notas, mut parte}:
        var mios = 0
        for i in range(k * 500_000, (k + 1) * 500_000):
            if notas[i] >= 5:
                mios += 1
        parte[k] = mios

    parallelize(media_lista, 2)
    print(parte, parte[0] + parte[1])
