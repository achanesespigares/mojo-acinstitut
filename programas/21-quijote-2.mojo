from std.algorithm import vectorize
from std.sys import simd_width_of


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


def main():
    var frase = String("EN UN LUGAR DE LA MANCHA, ¡DIJO EL SEÑOR ÁLVARO!")
    minusculas(frase)
    print(frase)
