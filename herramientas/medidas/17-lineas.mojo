# En qué línea de 64 bytes de la memoria cae cada casilla de una matriz de 6 filas y 16 columnas, por su dirección real.
def main():
    var m = List[Float64](length=96, fill=0.0)
    var p = m.unsafe_ptr()
    var base = Int(p)
    print(base % 64)
    for i in range(96): print(i, (Int(p.unsafe_offset(i)) - base), Int(p.unsafe_offset(i)) // 64 - base // 64)
