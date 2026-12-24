def dado[caras: Int](tirada: Int) -> Int:
    comptime assert caras > 1, "un dado necesita al menos dos caras"
    return tirada % caras + 1


def main():
    print(dado[6](16))
    print(dado[1](16))
