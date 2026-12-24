from std.algorithm import vectorize

def main():
    var v: List[Float64] = [1, 2, 3, 4, 5]
    var p = v.unsafe_ptr()
    var suma = 0.0
    def tanda[ancho: Int](i: Int) {imm p, imm suma}:
        suma += p.unsafe_load[width=ancho](i).reduce_add()
    vectorize[4](len(v), tanda)
    print(suma)
