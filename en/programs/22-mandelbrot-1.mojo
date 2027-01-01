def turns(cx: Float64, cy: Float64, limit: Int) -> Int:
    var x = 0.0
    var y = 0.0
    for n in range(limit):
        if x * x + y * y > 4:
            return n
        var new_x = x * x - y * y + cx
        y = 2 * x * y + cy
        x = new_x
    return limit


def main():
    for row in range(25):
        var line = String()
        for col in range(70):
            var cx = -2.2 + 3.2 * Float64(col) / 69
            var cy = 1.2 - 2.4 * Float64(row) / 24
            var n = turns(cx, cy, 100)
            line += "#" if n == 100 else "+" if n > 9 else "." if n > 4 else " "
        print(line)
