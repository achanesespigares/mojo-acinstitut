from max.algorithm import parallelize

def main():
    var grades = List[Int](length=1_000_000, fill=0)
    for i in range(len(grades)):
        grades[i] = i * 7919 % 11
    var parts = List[Int](length=2, fill=0)

    def half_list(k: Int) {imm grades, mut parts}:
        var mine = 0
        for i in range(k * 500_000, (k + 1) * 500_000):
            if grades[i] >= 5:
                mine += 1
        parts[k] = mine

    parallelize(half_list, 2)
    print(parts, parts[0] + parts[1])
