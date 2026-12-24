# Lo que afirman los ejercicios y apartados de los capítulos 16 y 17 (necesita el paquete max).
from max.algorithm import parallelize
from std.atomic import Atomic

def main():
    var notas = List[Int](length=1_000_000, fill=0)
    for i in range(len(notas)):
        notas[i] = i * 7919 % 11
    notas[700_001] = 99
    var parte = List[Int](length=2, fill=0)

    def mitad(k: Int) {imm notas, mut parte}:
        var mayor = notas[k * 500_000]
        for i in range(k * 500_000, (k + 1) * 500_000):
            mayor = max(mayor, notas[i])
        parte[k] = mayor

    parallelize(mitad, 2)
    print("16.4", parte, max(parte[0], parte[1]))
    var aprobados = Atomic[Int64](0)
    _ = aprobados.fetch_add(1)
    print("atómico", aprobados.load())
    var t: List[Float64] = [5, 6, 7, 8, 9, 10]
    var medias: List[Float64] = [0, 0]
    for a in range(3):
        for j in range(2):
            medias[j] += t[a * 2 + j] / 3
    print("17.5", medias)
