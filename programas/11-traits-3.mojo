trait Figura:
    def area(self) -> Float64: ...


@fieldwise_init
struct Circulo(Figura):
    var radio: Float64


def main():
    var c = Circulo(2)
    print(c.radio)
