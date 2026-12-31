def find(grades: List[Int], target: Int) -> Optional[Int]:
    for i in range(len(grades)):
        if grades[i] == target:
            return i
    return None


def main():
    var grades: List[Int] = [5, 8]
    var eight = find(grades, 8)
    var ten = find(grades, 10)
    if eight:
        print("The 8 is at position", eight.value())
    if not ten:
        print("There's no 10")
