# Las soluciones de los ejercicios 3 y 5 del capítulo 19, montadas como módulo.
from std.os import abort
from std.python import PythonObject
from std.python.bindings import PythonModuleBuilder

def es_primo(n: PythonObject) raises -> PythonObject:
    var k = Int(py=n)
    if k < 2:
        return PythonObject(False)
    var d = 2
    while d * d <= k:
        if k % d == 0:
            return PythonObject(False)
        d += 1
    return PythonObject(True)

def primos(n: PythonObject) raises -> PythonObject:
    var hasta = Int(py=n)
    if hasta < 0:
        raise Error("primos: el número no puede ser negativo")
    return PythonObject(hasta)

@export
def PyInit_cuentas2() abi("C") -> PythonObject:
    try:
        var m = PythonModuleBuilder("cuentas2")
        m.def_function[es_primo]("es_primo")
        m.def_function[primos]("primos")
        return m.finalize()
    except e:
        abort(String(e))
