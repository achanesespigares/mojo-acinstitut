from std.algorithm import vectorize

def main():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    var p = v.unsafe_ptr()
    var total = 0.0

    def batch[width: Int](i: Int) {imm p, mut total}:
        var x = p.unsafe_load[width=width](i)
        total += (x * x).reduce_add()
        print("batch of", width, "from", i)

    vectorize[4](len(v), batch)
    print(total)
