@fieldwise_init
struct Libro:
    var titulo: String
    var paginas: Int
    var prestado: Bool

@fieldwise_init
struct Fraccion(Writable):
    var arriba: Int
    var abajo: Int
    def __mul__(self, otra: Fraccion) -> Fraccion:
        return Fraccion(self.arriba * otra.arriba, self.abajo * otra.abajo)
    def __eq__(self, otra: Fraccion) -> Bool:
        return self.arriba * otra.abajo == otra.arriba * self.abajo

@fieldwise_init
struct Alumno(Copyable, Comparable, Writable):
    var nombre: String
    var nota: Float64
    def __lt__(self, otro: Alumno) -> Bool:
        return self.nota < otro.nota
    def __eq__(self, otro: Alumno) -> Bool:
        return self.nota == otro.nota

def ultimo(v: List[Int]) -> Optional[Int]:
    if len(v) == 0:
        return None
    return v[len(v) - 1]

def main():
    var q = Libro("Don Quijote", 1250, False)
    print("cap 9: ej 1", q.titulo, q.paginas)
    print("cap 9: ej 4 y 5", Fraccion(1, 2) * Fraccion(2, 3), Fraccion(1, 2) == Fraccion(2, 4))
    var clase: List[Alumno] = [Alumno("Ana", 7), Alumno("Leo", 9), Alumno("Vic", 5)]
    sort(clase)
    print("cap 9: ej 6", clase[0], clase[2].nombre)
    var v: List[Int] = [5, 3, 8]
    v.append(1)
    var u = v.pop()
    sort(v)
    print("cap 10: ej 2", u, v, len(v))
    var w: List[Int] = []
    var bloque = 0
    var veces = 0
    for i in range(100):
        w.append(i)
        if Int(w.unsafe_ptr()) != bloque:
            bloque = Int(w.unsafe_ptr())
            veces += 1
            print("cap 10: se muda con", len(w), "y caben", w.capacity())
    print("cap 10: ej 3", veces)
    var notas: List[Int] = [7, 5, 7, 9, 5, 7]
    var c: Dict[Int, Int] = {}
    for n in notas:
        c[n] = c.get(n, 0) + 1
    print("cap 10: ej 4", c)
    var vacia: List[Int] = []
    print("cap 10: ej 5", ultimo(notas).value(), ultimo(vacia).or_else(-1))
    var edad: Dict[String, Int] = {"Ana": 17}
    print("cap 10: get", edad.get("Zoe", 0), "Zoe" in edad)
