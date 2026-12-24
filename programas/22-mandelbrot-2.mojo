from max.algorithm import parallelize
from std.sys import simd_width_of

comptime ANCHO = 960
comptime ALTO = 720
comptime TOPE = 200
comptime CARRILES = simd_width_of[DType.float64]()
comptime Tanda = SIMD[DType.float64, CARRILES]


def vueltas(cx: Tanda, cy: Tanda) -> Tanda:
    var x = Tanda(0)
    var y = Tanda(0)
    var n = Tanda(0)
    for _ in range(TOPE):
        var dentro = (x * x + y * y).le(4)
        if not any(dentro):
            break
        n += dentro.select(Tanda(1), Tanda(0))
        var nuevo = x * x - y * y + cx
        y = 2 * x * y + cy
        x = nuevo
    return n


def main() raises:
    var imagen = List[Float64](length=ANCHO * ALTO, fill=0)
    var p = imagen.unsafe_ptr()
    var pasos = Tanda(0)
    for k in range(CARRILES):
        pasos[k] = Float64(k)

    def fila(f: Int) {mut p, imm pasos}:
        var cy = 1.2 - 2.4 * Float64(f) / Float64(ALTO - 1)
        for c in range(0, ANCHO, CARRILES):
            var cx = -2.2 + 3.2 * (pasos + Float64(c)) / Float64(ANCHO - 1)
            p.unsafe_store(f * ANCHO + c, vueltas(cx, Tanda(cy)))

    parallelize(fila, ALTO, ALTO)

    var bytes = List[Byte]()
    for n in imagen:
        bytes.append(255 if n == TOPE else Byte(Int(n) * 5 % 256))
    with open("mandelbrot.pgm", "w") as f:
        f.write("P5\n", ANCHO, " ", ALTO, "\n255\n")
        f.write_bytes(bytes)
    print("hecho")
