from std.os import abort
from std.python import PythonObject
from std.python.bindings import PythonModuleBuilder


def primos(n: PythonObject) raises -> PythonObject:
    var hasta = Int(py=n)
    var cuantos = 0
    for k in range(2, hasta):
        var d = 2
        while d * d <= k and k % d != 0:
            d += 1
        if d * d > k:
            cuantos += 1
    return PythonObject(cuantos)


@export
def PyInit_cuentas() abi("C") -> PythonObject:
    try:
        var m = PythonModuleBuilder("cuentas")
        m.def_function[primos]("primos")
        return m.finalize()
    except e:
        abort(String(e))
