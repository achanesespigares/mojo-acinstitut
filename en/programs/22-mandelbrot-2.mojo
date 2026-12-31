from max.algorithm import parallelize
from std.sys import simd_width_of

comptime WIDTH = 960
comptime HEIGHT = 720
comptime LIMIT = 200
comptime LANES = simd_width_of[DType.float64]()
comptime Batch = SIMD[DType.float64, LANES]


def turns(cx: Batch, cy: Batch) -> Batch:
    var x = Batch(0)
    var y = Batch(0)
    var n = Batch(0)
    for _ in range(LIMIT):
        var inside = (x * x + y * y).le(4)
        if not any(inside):
            break
        n += inside.select(Batch(1), Batch(0))
        var new_x = x * x - y * y + cx
        y = 2 * x * y + cy
        x = new_x
    return n


def main() raises:
    var image = List[Float64](length=WIDTH * HEIGHT, fill=0)
    var p = image.unsafe_ptr()
    var steps = Batch(0)
    for k in range(LANES):
        steps[k] = Float64(k)

    def row(r: Int) {mut p, imm steps}:
        var cy = 1.2 - 2.4 * Float64(r) / Float64(HEIGHT - 1)
        for c in range(0, WIDTH, LANES):
            var cx = -2.2 + 3.2 * (steps + Float64(c)) / Float64(WIDTH - 1)
            p.unsafe_store(r * WIDTH + c, turns(cx, Batch(cy)))

    parallelize(row, HEIGHT, HEIGHT)

    var bytes = List[Byte]()
    for n in image:
        bytes.append(255 if n == LIMIT else Byte(Int(n) * 5 % 256))
    with open("mandelbrot.pgm", "w") as f:
        f.write("P5\n", WIDTH, " ", HEIGHT, "\n255\n")
        f.write_bytes(bytes)
    print("done")
