def lee(texto: String) raises -> Int:
    return Int(texto)


def main():
    try:
        var a = lee("17")
        print(a + 1)
        var b = lee("diez")
        print(b + 1)
    except:
        print("Eso no es un número")
