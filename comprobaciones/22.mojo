# Lo que afirman los ejercicios de los capítulo 22.
from std.sys import simd_width_of

def turnos(c: Float64) -> String:
    var z = 0.0
    var s = String("0")
    for n in range(1, 8):
        z = z * z + c
        s += String(" ", z)
        if abs(z) > 2: return String(s, "  pasa en el turno ", n)
    return String(s, "  no pasa")

def julia(x0: Float64, y0: Float64, tope: Int) -> Int:
    var x = x0
    var y = y0
    for n in range(tope):
        if x * x + y * y > 4:
            return n
        var nuevo = x * x - y * y - 0.8
        y = 2 * x * y + 0.156
        x = nuevo
    return tope

def negros(tope: Int) -> Int:
    var c = 0
    for f in range(180):
        for k in range(240):
            var cx = -2.2 + 3.2 * Float64(k) / 239
            var cy = 1.2 - 2.4 * Float64(f) / 179
            var x = 0.0
            var y = 0.0
            var n = 0
            while n < tope and x * x + y * y <= 4:
                var nuevo = x * x - y * y + cx
                y = 2 * x * y + cy
                x = nuevo
                n += 1
            if n == tope: c += 1
    return c

def main() raises:
    print("22.1", turnos(-2)); print("22.1", turnos(0.5)); print(turnos(1)); print(turnos(-1))
    print("22.2 negros con 200 y con 1000:", negros(200), negros(1000))
    print("22.5", 2 * simd_width_of[DType.float64](), 960 % 16)
    for f in range(25):
        var linea = String()
        for k in range(70):
            var n = julia(-1.6 + 3.2 * Float64(k) / 69, 1.0 - 2.0 * Float64(f) / 24, 100)
            linea += "#" if n == 100 else "+" if n > 24 else "." if n > 7 else " "
        print(linea)
