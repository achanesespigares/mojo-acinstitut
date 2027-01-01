def roll[sides: Int](number: Int) -> Int:
    comptime assert sides > 1, "a die needs at least two sides"
    return number % sides + 1


def main():
    print(roll[6](16))
    print(roll[1](16))
