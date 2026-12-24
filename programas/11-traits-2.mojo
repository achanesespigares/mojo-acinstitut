trait Figura:
    def area(self) -> Float64: ...


@fieldwise_init
struct Punto:
    var x: Float64
    var y: Float64


def pintura[F: Figura](pared: F) -> Float64:
    return pared.area() / 10


def main():
    print(pintura(Punto(3, 4)))
