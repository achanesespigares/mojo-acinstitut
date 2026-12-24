trait Figura:
    def area(self) -> Float64: ...

    def nombre(self) -> String:
        return "figura"

@fieldwise_init
struct Cuadrado(Figura):
    var lado: Float64
    def area(self) -> Float64:
        return self.lado * self.lado

@fieldwise_init
struct Circulo(Figura):
    var radio: Float64
    def area(self) -> Float64:
        return 3.14159 * self.radio * self.radio
    def nombre(self) -> String:
        return "circulo"

def mas_grande[F: Figura, G: Figura](a: F, b: G) -> Float64:
    if a.area() > b.area():
        return a.area()
    return b.area()

def mayor[T: Comparable & ImplicitlyCopyable](a: T, b: T) -> T:
    if a > b:
        return a
    return b

def repite[veces: Int](texto: String):
    comptime for i in range(veces):
        print("cap 12:", i, texto)

def dado[caras: Int](tirada: Int) -> Int:
    comptime assert caras > 1, "un dado necesita al menos dos caras"
    return tirada % caras + 1

def media[cuantas: Int](notas: List[Float64]) -> Float64:
    comptime assert cuantas > 0, "hace falta al menos una nota"
    return notas[0]

def main():
    print("cap 11: ej 1 y 4", mas_grande(Cuadrado(3), Circulo(2)), Cuadrado(1).nombre(), Circulo(1).nombre())
    print("cap 11: mayor", mayor(3, 8), mayor(2.5, 1.5), mayor(String("ana"), String("leo")))
    comptime n = 3
    repite[n]("hola")
    comptime lados = 20
    print("cap 12: ej 2", dado[lados](7), media[1]([7]))
