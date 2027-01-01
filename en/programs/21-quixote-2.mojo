from std.algorithm import vectorize
from std.sys import simd_width_of


def lowercase(mut text: String):
    var p = text.unsafe_as_bytes_mut().unsafe_ptr()

    def batch[width: Int](k: Int) {mut p}:
        var x = p.unsafe_load[width=width](k + 1)
        var previous = p.unsafe_load[width=width](k)
        var simple = x.ge(65) & x.le(90)
        var double = previous.eq(0xC3) & x.ge(0x80) & x.le(0x9E) & x.ne(0x97)
        p.unsafe_store(k + 1, (simple | double).select(x + 32, x))

    vectorize[simd_width_of[DType.uint8]()](text.byte_length() - 1, batch)

    if p[unsafe_offset=0] >= 65 and p[unsafe_offset=0] <= 90:
        p[unsafe_offset=0] += 32


def main():
    var phrase = String("EN UN LUGAR DE LA MANCHA, ¡DIJO EL SEÑOR ÁLVARO!")
    lowercase(phrase)
    print(phrase)
