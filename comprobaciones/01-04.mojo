# Lo que afirman los capítulos 1 a 4 y no sale en un visualizador: tamaños, límites, funciones sueltas y ejercicios.
from std.sys import size_of

def media_aprobadas(notas: List[Float64]) -> Float64:
    var suma = 0.0
    var aprobadas = 0
    for nota in notas:
        if nota < 5:
            continue
        suma += nota
        aprobadas += 1
    return suma / Float64(aprobadas)

def precio(base: Float64, iva: Float64 = 21) -> Float64:
    return base * (1 + iva / 100)

def doble(x: Int) -> Int:
    return 2 * x

def doble(x: String) -> String:
    return x + x

def reparte(total: Int, entre: Int) -> Tuple[Int, Int]:
    return total // entre, total % entre

def factorial(n: Int) -> Int:
    if n == 0:
        return 1
    return n * factorial(n - 1)

def pasos(inicio: Int) -> Int:
    var n = inicio
    var p = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 == 1 else n // 2
        p += 1
    return p

def main():
    print("cap 1: pasos", pasos(6), pasos(7), pasos(230_631))
    print("cap 2: bytes", size_of[Int](), size_of[Float64](), size_of[Bool](), size_of[Int8](), size_of[String](), size_of[List[Float64]]())
    print("cap 2: limites", Int.max, Int8.min, Int8.max, UInt8.max)
    var a = 0.1
    var b = 0.2
    print("cap 2: 0.1 + 0.2", 0.1 + 0.2, a + b, 7 / 2)
    var m = 3.9
    print("cap 2: Int(3.9)", Int(m))
    var c = 26
    var minutos = 135
    print("cap 2: ej", minutos // 60, minutos % 60, c * 9 // 5 + 32, Float64(c) * 9 / 5 + 32)
    var suma = 20
    var notas = 3
    print("cap 2: ej 3", Float64(suma / notas), Float64(suma) / Float64(notas))
    var u: UInt8 = 250
    u += 10
    var n = -7
    print("cap 2: ej 5 y 6", u, n // 2, n / 2, n % 2)
    print("cap 3: factorial", factorial(20), factorial(21))
    print("cap 4:", precio(100), precio(100, iva=4), doble(4), doble("ja"), factorial(5))
    var toca, sobra = reparte(17, 5)
    print("cap 4:", toca, sobra, media_aprobadas([7, 3, 9, 8]), media_aprobadas([5, 4, 6]), media_aprobadas([1, 2]))
