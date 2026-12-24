def vueltas(cx: Float64, cy: Float64, tope: Int) -> Int:
    var x = 0.0
    var y = 0.0
    for n in range(tope):
        if x * x + y * y > 4:
            return n
        var nuevo = x * x - y * y + cx
        y = 2 * x * y + cy
        x = nuevo
    return tope


def main():
    for fila in range(25):
        var linea = String()
        for col in range(70):
            var cx = -2.2 + 3.2 * Float64(col) / 69
            var cy = 1.2 - 2.4 * Float64(fila) / 24
            var n = vueltas(cx, cy, 100)
            linea += "#" if n == 100 else "+" if n > 9 else "." if n > 4 else " "
        print(linea)
