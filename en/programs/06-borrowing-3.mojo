def add_all(mut target: List[Int], source: List[Int]):
    for n in source:
        target.append(n)


def main():
    var group: List[Int] = [7, 8]
    add_all(group, group)
    print(group)
