def correct(mut grades: List[Int]):
    grades[0] = 10


def main():
    var group: List[Int] = [7, 8, 9]
    correct(group)
    print(group)
