trait Figura:
    def area(self) -> Float64: ...


@fieldwise_init
struct Cuadrado(Figura):
    var lado: Float64

    def area(self) -> Float64:
        return self.lado * self.lado


@fieldwise_init
struct Rectangulo(Figura):
    var base: Float64
    var altura: Float64

    def area(self) -> Float64:
        return self.base * self.altura


def pintura[F: Figura](pared: F) -> Float64:
    var metros = pared.area()
    return metros / 10


def main():
    var a = pintura(Cuadrado(5))
    var b = pintura(Rectangulo(6, 3))
    print(a, b)
