def main():
    var a = 48
    var b = 18
    while True:
        var resto = a % b
        if resto == 0:
            break
        a = b
        b = resto
    print(b)
