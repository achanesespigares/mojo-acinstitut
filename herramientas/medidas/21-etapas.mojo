# Las cuatro versiones del capítulo 21, por etapas y en µs: leer, minúsculas, contar, ordenar. Las funciones son las de los programas 21-quijote-1 y 21-quijote-4.
# Con «lista», escribe todas las palabras y sus veces, para comprobar que las cuatro dan lo mismo y para el buscador.
from std.sys import argv
from std.time import perf_counter_ns
from max.algorithm import parallelize
from std.algorithm import vectorize
from std.sys import simd_width_of


@fieldwise_init
struct Ficha(Copyable):
    var palabra: String
    var veces: Int


def minusculas(mut texto: String):
    var p = texto.unsafe_as_bytes_mut().unsafe_ptr()

    def tanda[ancho: Int](k: Int) {mut p}:
        var x = p.unsafe_load[width=ancho](k + 1)
        var previo = p.unsafe_load[width=ancho](k)
        var simple = x.ge(65) & x.le(90)
        var doble = previo.eq(0xC3) & x.ge(0x80) & x.le(0x9E) & x.ne(0x97)
        p.unsafe_store(k + 1, (simple | doble).select(x + 32, x))

    vectorize[simd_width_of[DType.uint8]()](texto.byte_length() - 1, tanda)

    if p[unsafe_offset=0] >= 65 and p[unsafe_offset=0] <= 90:
        p[unsafe_offset=0] += 32


def largo_letra(b: Span[Byte, _], i: Int) -> Int:
    if b[i] >= 97 and b[i] <= 122:
        return 1
    if b[i] == 0xC3 and b[i + 1] != 0x97 and b[i + 1] != 0xB7:
        return 2
    return 0


def cuenta_palabras(texto: StringSpan) raises -> Dict[StringSpan[texto.origin], Int]:
    var b = texto.as_bytes()
    var veces: Dict[StringSpan[texto.origin], Int] = {}
    var i = 0
    while i < len(b):
        var j = i
        while j < len(b) and largo_letra(b, j) > 0:
            j += largo_letra(b, j)
        if j > i:
            var p = texto[byte=i:j]
            veces[p] = veces.get(p, 0) + 1
            i = j
        else:
            i += 1
    return veces^


def va_antes(x: Ficha, y: Ficha) -> Bool:
    if x.veces != y.veces:
        return x.veces > y.veces
    return x.palabra < y.palabra


def cuenta_copiando(texto: String) raises -> Dict[String, Int]:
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


def ordena(var fichas: List[Ficha]) -> List[Ficha]:
    sort(fichas, va_antes)
    return fichas^


def main() raises:
    for version in range(1, 5):
        var t0 = perf_counter_ns()
        var texto: String
        with open("quijote.txt", "r") as f:
            texto = f.read()
        var t1 = perf_counter_ns()
        if version == 1:
            texto = texto.lower()
        else:
            minusculas(texto)
        var t2 = perf_counter_ns()
        var fichas: List[Ficha] = []
        var t3: Int
        if version < 3:
            var veces = cuenta_copiando(texto)
            t3 = perf_counter_ns()
            for e in veces.items():
                fichas.append(Ficha(e.key.copy(), e.value))
        elif version == 3:
            var veces = cuenta_palabras(StringSpan(texto))
            t3 = perf_counter_ns()
            for e in veces.items():
                fichas.append(Ficha(String(e.key), e.value))
        else:
            var medio = texto.byte_length() // 2
            while texto.as_bytes()[medio] != 32:
                medio += 1
            var todo = StringSpan(texto)
            var partes = [cuenta_palabras(todo[byte=0:0]), cuenta_palabras(todo[byte=0:0])]

            def mitad(k: Int) {imm todo, imm medio, mut partes}:
                try:
                    if k == 0:
                        partes[0] = cuenta_palabras(todo[byte=0:medio])
                    else:
                        partes[1] = cuenta_palabras(todo[byte=medio:todo.byte_length()])
                except:
                    pass

            parallelize(mitad, 2)
            for e in partes[1].items():
                partes[0][e.key] = partes[0].get(e.key, 0) + e.value
            t3 = perf_counter_ns()
            for e in partes[0].items():
                fichas.append(Ficha(String(e.key), e.value))
        fichas = ordena(fichas^)
        var t4 = perf_counter_ns()
        print("version", version, (t1 - t0) // 1000, (t2 - t1) // 1000, (t3 - t2) // 1000, (t4 - t3) // 1000)
        if len(argv()) > 1:
            for x in fichas: print(x.palabra, x.veces)
