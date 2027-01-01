def parse(text: String) raises -> Int:
    return Int(text)


def main():
    try:
        var a = parse("17")
        print(a + 1)
        var b = parse("ten")
        print(b + 1)
    except:
        print("That's not a number")
