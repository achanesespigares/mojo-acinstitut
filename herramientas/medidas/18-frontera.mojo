# El programa 18-python-1, apuntando en cada línea qué variable nace, de qué tipo es en Mojo y qué hay detrás en Python.
from std.python import Python, PythonObject
from std.sys import size_of

def apunta(linea: Int, nombre: String, x: PythonObject) raises:
    var bi = Python.import_module("builtins")
    var tipo = String(bi.type(x).__name__)
    print(linea, nombre, "PythonObject", size_of[PythonObject](), tipo, x.__name__ if tipo == "module" else bi.repr(x), sep="|")

def main() raises:
    var estad = Python.import_module("statistics")
    apunta(4, "estad", estad)
    var notas = Python.list(7, 4, 9, 5)
    apunta(5, "notas", notas)
    var m = estad.mean(notas)
    apunta(6, "m", m)
    var media = Float64(py=m)
    print(7, "media", "Float64", size_of[Float64](), "", media, sep="|")
    print(8, "", "", "", "", media * 10, sep="|")
