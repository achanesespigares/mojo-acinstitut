# Cómo recorre los bytes el programa 21-quijote-1 con «¡Él, SEÑOR!» ya en minúsculas: los bytes, y en cada vuelta i, j y lo que mide la letra.
def largo_letra(b: Span[Byte, _], i: Int) -> Int:
    if b[i] >= 97 and b[i] <= 122:
        return 1
    if b[i] == 0xC3 and b[i + 1] != 0x97 and b[i + 1] != 0xB7:
        return 2
    return 0

def main() raises:
    var texto = String("¡Él, SEÑOR!").lower()
    print("texto", texto)
    var b = texto.as_bytes()
    for x in b: print("byte", Int(x))
    var i = 0
    while i < len(b):
        var j = i
        while j < len(b) and largo_letra(b, j) > 0:
            print("letra", i, j, largo_letra(b, j))
            j += largo_letra(b, j)
        if j > i:
            print("palabra", i, j, 0, String(texto[byte=i:j]))
            i = j
        else:
            print("nada", i, j, 0)
            i += 1
