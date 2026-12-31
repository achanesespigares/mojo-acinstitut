@fieldwise_init
struct Fraction(Writable):
    var top: Int
    var bottom: Int

    def __add__(self, other: Fraction) -> Fraction:
        var n = self.top * other.bottom + other.top * self.bottom
        var d = self.bottom * other.bottom
        return Fraction(n, d)


def main():
    var a = Fraction(1, 2)
    var b = Fraction(1, 3)
    var c = a + b
    print(c.top, c.bottom)
