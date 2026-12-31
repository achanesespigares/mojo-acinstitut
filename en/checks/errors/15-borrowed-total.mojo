from std.algorithm import vectorize

def main():
    var v: List[Float64] = [1, 2, 3, 4, 5]
    var p = v.unsafe_ptr()
    var total = 0.0
    def batch[width: Int](i: Int) {imm p, imm total}:
        total += p.unsafe_load[width=width](i).reduce_add()
    vectorize[4](len(v), batch)
    print(total)
