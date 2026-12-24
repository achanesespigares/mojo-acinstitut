# El dibujo de 960 × 720 con 200 vueltas como mucho, en µs: de uno en uno, con carriles, y con carriles y dos hilos (en dos mitades y fila a fila).
# Con «imagen», escribe las vueltas de cada punto; con «tanda», ocho puntos vecinos vuelta a vuelta; con «orbitas», el camino de unos cuantos puntos.
from max.algorithm import parallelize
from std.benchmark import keep
from std.sys import argv, simd_width_of
from std.time import perf_counter_ns

comptime ANCHO = 960
comptime ALTO = 720
comptime TOPE = 200

def uno(cx: Float64, cy: Float64) -> Int:
    var x = 0.0
    var y = 0.0
    for n in range(TOPE):
        if x * x + y * y > 4:
            return n
        var nuevo = x * x - y * y + cx
        y = 2 * x * y + cy
        x = nuevo
    return TOPE

def varios[w: Int](cx: SIMD[DType.float64, w], cy: SIMD[DType.float64, w]) -> SIMD[DType.float64, w]:
    var x = SIMD[DType.float64, w](0)
    var y = SIMD[DType.float64, w](0)
    var n = SIMD[DType.float64, w](0)
    for _ in range(TOPE):
        var dentro = (x * x + y * y).le(4)
        if not any(dentro):
            break
        n += dentro.select(SIMD[DType.float64, w](1), SIMD[DType.float64, w](0))
        var nuevo = x * x - y * y + cx
        y = 2 * x * y + cy
        x = nuevo
    return n

def dibuja[w: Int](mut im: List[Float64], hilos: Int):
    var p = im.unsafe_ptr()
    var pasos = SIMD[DType.float64, w](0)
    for k in range(w): pasos[k] = Float64(k)
    def fila(f: Int) {mut p, imm pasos}:
        var cy = 1.2 - 2.4 * Float64(f) / Float64(ALTO - 1)
        for c in range(0, ANCHO, w):
            var cx = -2.2 + 3.2 * (pasos + Float64(c)) / Float64(ANCHO - 1)
            p.unsafe_store(f * ANCHO + c, varios[w](cx, SIMD[DType.float64, w](cy)))
    if hilos == 0:
        for f in range(ALTO): fila(f)
    elif hilos == 1: parallelize(fila, ALTO)
    else: parallelize(fila, ALTO, ALTO)

def main() raises:
    var a = List[Float64](length=ANCHO * ALTO, fill=0)
    var b = List[Float64](length=ANCHO * ALTO, fill=0)
    var que = String(argv()[1]) if len(argv()) > 1 else String("tiempos")
    if que == "tiempos":
        var t = perf_counter_ns()
        for f in range(ALTO):
            for c in range(ANCHO):
                a[f * ANCHO + c] = Float64(uno(-2.2 + 3.2 * Float64(c) / Float64(ANCHO - 1), 1.2 - 2.4 * Float64(f) / Float64(ALTO - 1)))
        print("uno", (perf_counter_ns() - t) // 1000)
        t = perf_counter_ns()
        dibuja[4](b, 0)
        print("carriles-cuatro", (perf_counter_ns() - t) // 1000)
        t = perf_counter_ns()
        dibuja[8](b, 0)
        print("carriles-ocho", (perf_counter_ns() - t) // 1000)
        t = perf_counter_ns()
        dibuja[16](b, 0)
        print("carriles-dieciseis", (perf_counter_ns() - t) // 1000)
        t = perf_counter_ns()
        dibuja[8](b, 1)
        print("hilos-mitades", (perf_counter_ns() - t) // 1000)
        t = perf_counter_ns()
        dibuja[8](b, 2)
        print("hilos-filas", (perf_counter_ns() - t) // 1000)
        t = perf_counter_ns()
        dibuja[16](b, 2)
        print("dieciseis-hilos", (perf_counter_ns() - t) // 1000)
        var distintos = 0
        for i in range(len(a)):
            if a[i] != b[i]: distintos += 1
        print("distintos", distintos)
    elif que == "imagen":
        dibuja[8](b, 2)
        for x in b: print(Int(x))
    elif que == "orbitas":
        var cs: List[Float64] = [-0.5, 0.0, 0.3, 0.5, -1.0, 0.0, 0.36, 0.1, -0.75, 0.2, 0.6, 0.6]
        for k in range(len(cs) // 2):
            var x = 0.0
            var y = 0.0
            print("c", cs[2 * k], cs[2 * k + 1], uno(cs[2 * k], cs[2 * k + 1]))
            for _ in range(40):
                print("z", x, y)
                if x * x + y * y > 4: break
                var nuevo = x * x - y * y + cs[2 * k]
                y = 2 * x * y + cs[2 * k + 1]
                x = nuevo
    else:
        var f = Int(argv()[2])
        var c0 = Int(argv()[3])
        for c in range(c0, c0 + 8):
            print(c, uno(-2.2 + 3.2 * Float64(c) / Float64(ANCHO - 1), 1.2 - 2.4 * Float64(f) / Float64(ALTO - 1)))
