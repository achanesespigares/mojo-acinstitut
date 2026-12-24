# Lo que afirman los ejercicios del capítulo 18.
from std.python import Python, PythonObject

def con_red():
    try:
        var np = Python.import_module("numpy")
        print("NumPy", np.__version__)
    except:
        print("Falta NumPy. Se instala con: pip install numpy")

def main() raises:
    var math = Python.import_module("math")
    var a = math.pi
    var b = Float64(py=a)
    var c = a * 2
    var d = b * 2
    var c2: PythonObject = c
    var d2: Float64 = d
    print("18.1", c2, d2)
    try:
        print(math.raiz(4))
    except e:
        print("18.2", e)
    var fechas = Python.import_module("datetime")
    print("18.3", String(fechas.date.today()).byte_length())
    var bi = Python.import_module("builtins")
    var notas = Python.list(7, 4, 9)
    var total = PythonObject(0)
    for x in notas:
        total = bi.sum(Python.list(total, x))
    print("18.4", total, bi.sum(notas))
    con_red()
    var x: PythonObject = 7
    print(x)
    x = "siete"
    print(x)
