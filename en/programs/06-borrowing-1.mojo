def add_up(grades: List[Int]) -> Int:
    var total = 0
    for n in grades:
        total += n
    return total


def main():
    var group: List[Int] = [7, 8, 9]
    var t = add_up(group)
    print(group, t)
