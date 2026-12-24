@fieldwise_init
struct Fraccion(Writable):
    var arriba: Int
    var abajo: Int

    def __add__(self, otra: Fraccion) -> Fraccion:
        var n = self.arriba * otra.abajo + otra.arriba * self.abajo
        var d = self.abajo * otra.abajo
        return Fraccion(n, d)


def main():
    var a = Fraccion(1, 2)
    var b = Fraccion(1, 3)
    var c = a + b
    print(c.arriba, c.abajo)
