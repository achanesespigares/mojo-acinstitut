# La misma cuenta que el programa 20-gpu-1, hecha en el procesador de hilo en hilo: bloque, hilo, i y lo que escribe cada uno.
comptime N = 14

def main():
    var a = List[Float32](length=N, fill=0)
    var b = List[Float32](length=N, fill=0)
    for i in range(N):
        a[i] = Float32(i)
        b[i] = Float32(10 * i)
    for bloque in range(4):
        for hilo in range(4):
            var i = bloque * 4 + hilo
            if i < N: print(bloque, hilo, i, a[i], b[i], a[i] + b[i])
            else: print(bloque, hilo, i, "-", "-", "-")
