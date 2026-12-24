@fieldwise_init
struct Alumno:
    var nombre: String
    var nota: Float64


def main():
    var a = Alumno("Ana", 6.5)
    var b = Alumno("Leo", 8)
    a.nota += 1
    print(a.nombre, a.nota)
    print(b.nombre, b.nota)
