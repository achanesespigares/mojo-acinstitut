from max.algorithm import parallelize

def main():
    var grades = List[Int](length=1_000_000, fill=0)
    for i in range(len(grades)):
        grades[i] = i * 7919 % 11
    var num_passed = 0

    def half_list(k: Int) {imm grades, mut num_passed}:
        for i in range(k * 500_000, (k + 1) * 500_000):
            if grades[i] >= 5:
                num_passed += 1

    half_list(0)
    half_list(1)
    print("one after the other:", num_passed)

    num_passed = 0
    parallelize(half_list, 2)
    print("both at once:       ", num_passed)
