def main():
    var v: List[Float64] = [1, 2, 3, 4, 5, 6, 7, 8]
    var total = 0.0
    for i in range(len(v)):
        var x = v[i]
        total += x * x
    print(total)
