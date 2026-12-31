# What the exercises and sections of chapters 16 and 17 say (it needs the max package).
from max.algorithm import parallelize
from std.atomic import Atomic

def main():
    var grades = List[Int](length=1_000_000, fill=0)
    for i in range(len(grades)):
        grades[i] = i * 7919 % 11
    grades[700_001] = 99
    var parts = List[Int](length=2, fill=0)

    def half(k: Int) {imm grades, mut parts}:
        var largest = grades[k * 500_000]
        for i in range(k * 500_000, (k + 1) * 500_000):
            largest = max(largest, grades[i])
        parts[k] = largest

    parallelize(half, 2)
    print("16.4", parts, max(parts[0], parts[1]))
    var num_passed = Atomic[Int64](0)
    _ = num_passed.fetch_add(1)
    print("atomic", num_passed.load())
    var t: List[Float64] = [5, 6, 7, 8, 9, 10]
    var averages: List[Float64] = [0, 0]
    for a in range(3):
        for j in range(2):
            averages[j] += t[a * 2 + j] / 3
    print("17.5", averages)
