from std.algorithm import vectorize

def main():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    var p = v.unsafe_ptr()
    var suma = 0.0

    def tanda[ancho: Int](i: Int) {imm p, mut suma}:
        var x = p.unsafe_load[width=ancho](i)
        suma += (x * x).reduce_add()
        print("tanda de", ancho, "desde el", i)

    vectorize[4](len(v), tanda)
    print(suma)
