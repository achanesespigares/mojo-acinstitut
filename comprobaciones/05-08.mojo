# Lo que afirman los capítulos 5 a 8 y no sale en un visualizador: textos que se copian al escribir y soluciones de los ejercicios.
def ordena(var v: List[Int]) -> List[Int]:
    sort(v)
    return v^

def duplica(mut v: List[Int]):
    for ref n in v:
        n *= 2

def mayor(v: List[Int]) -> Int:
    var m = v[0]
    for n in v:
        if n > m:
            m = n
    return m

def main():
    var s = "hola a todos, esto es un texto bastante largo de verdad"
    var t = s
    print("cap 5: mismo sitio", Int(s.unsafe_ptr()) == Int(t.unsafe_ptr()))
    t += "!"
    print("cap 5: tras cambiar", Int(s.unsafe_ptr()) == Int(t.unsafe_ptr()))
    var i = 3
    var j = i
    var k = j
    j = 10
    print("cap 5: ej 1", i, j, k)
    var x: List[Int] = [1, 2]
    var y = x.copy()
    x[0] = 9
    print("cap 5: ej 2", x, y)
    var v: List[Int] = [3, 1, 2]
    print("cap 6: mayor", mayor(v))
    duplica(v)
    print("cap 6: duplica", v)
    var c: List[Int] = [1, 2]
    var d = c^
    c = [5]
    print("cap 7: ej 1", c, d)
    var a: List[Int] = [3, 1, 2]
    var b = ordena(a.copy())
    print("cap 7: ej 4 con copia", a, b)
    a = ordena(a^)
    print("cap 7: ej 4 sin copia", a)
