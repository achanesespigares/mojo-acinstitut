# Las llamadas de verdad que hace vectorize con diez números, para cada ancho.
from std.algorithm import vectorize

def prueba[n: Int]():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    var p = v.unsafe_ptr()
    var suma = 0.0
    def tanda[ancho: Int](i: Int) {imm p, mut suma}:
        var x = p.unsafe_load[width=ancho](i)
        suma += (x * x).reduce_add()
        print(n, ancho, i, suma)
    vectorize[n](len(v), tanda)

def main():
    prueba[1](); prueba[2](); prueba[4](); prueba[8](); prueba[16]()
