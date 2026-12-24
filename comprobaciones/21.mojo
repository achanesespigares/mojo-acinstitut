# Los ejercicios 1, 2 y 3 del capítulo 21. Se ejecuta desde textos/, donde está quijote.txt.
@fieldwise_init
struct Ficha(Copyable):
    var palabra: String
    var veces: Int


def largo_letra(b: Span[Byte, _], i: Int) -> Int:
    if b[i] >= 97 and b[i] <= 122:
        return 1
    if b[i] == 0xC3 and b[i + 1] != 0x97 and b[i + 1] != 0xB7:
        return 2
    return 0


def cuenta_palabras(texto: String) raises -> Dict[String, Int]:
    var b = texto.as_bytes()
    var veces: Dict[String, Int] = {}
    var i = 0
    while i < len(b):
        var j = i
        while j < len(b) and largo_letra(b, j) > 0:
            j += largo_letra(b, j)
        if j > i:
            var p = String(texto[byte=i:j])
            veces[p] = veces.get(p, 0) + 1
            i = j
        else:
            i += 1
    return veces^


def va_antes(x: Ficha, y: Ficha) -> Bool:
    if x.veces != y.veces:
        return x.veces > y.veces
    return x.palabra < y.palabra


def main() raises:
    var texto: String
    with open("quijote.txt", "r") as f:
        texto = f.read().lower()

    var veces = cuenta_palabras(texto)

    var fichas: List[Ficha] = []
    var total = 0
    for e in veces.items():
        fichas.append(Ficha(e.key.copy(), e.value))
        total += e.value
    sort(fichas, va_antes)

    print(total, "palabras,", len(fichas), "distintas")
    for k in range(10, 20):
        print(fichas[k].veces, fichas[k].palabra)
    var unicas = 0
    for f in fichas:
        if f.veces == 1:
            unicas += 1
    print("una sola vez:", unicas)
    var larga = 0
    for k in range(len(fichas)):
        if fichas[k].palabra.byte_length() > fichas[larga].palabra.byte_length(): larga = k
    print("la más larga:", fichas[larga].palabra, fichas[larga].palabra.byte_length())
