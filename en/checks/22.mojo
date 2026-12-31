# What the exercises of chapter 22 say.
from std.sys import simd_width_of

def turns(c: Float64) -> String:
    var z = 0.0
    var s = String("0")
    for n in range(1, 8):
        z = z * z + c
        s += String(" ", z)
        if abs(z) > 2: return String(s, "  goes past it on turn ", n)
    return String(s, "  doesn't go past it")

def julia(x0: Float64, y0: Float64, limit: Int) -> Int:
    var x = x0
    var y = y0
    for n in range(limit):
        if x * x + y * y > 4:
            return n
        var new_x = x * x - y * y - 0.8
        y = 2 * x * y + 0.156
        x = new_x
    return limit

def black(limit: Int) -> Int:
    var c = 0
    for f in range(180):
        for k in range(240):
            var cx = -2.2 + 3.2 * Float64(k) / 239
            var cy = 1.2 - 2.4 * Float64(r) / 179
            var x = 0.0
            var y = 0.0
            var n = 0
            while n < limit and x * x + y * y <= 4:
                var new_x = x * x - y * y + cx
                y = 2 * x * y + cy
                x = new_x
                n += 1
            if n == limit: c += 1
    return c

def main() raises:
    print("22.1", turns(-2)); print("22.1", turns(0.5)); print(turns(1)); print(turns(-1))
    print("22.2 black with 200 and with 1000:", black(200), black(1000))
    print("22.5", 2 * simd_width_of[DType.float64](), 960 % 16)
    for f in range(25):
        var line = String()
        for k in range(70):
            var n = julia(-1.6 + 3.2 * Float64(k) / 69, 1.0 - 2.0 * Float64(r) / 24, 100)
            line += "#" if n == 100 else "+" if n > 24 else "." if n > 7 else " "
        print(line)
