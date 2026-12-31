def main():
    var a = 48
    var b = 18
    while True:
        var remainder = a % b
        if remainder == 0:
            break
        a = b
        b = remainder
    print(b)
