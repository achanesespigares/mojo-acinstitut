from std.os import abort
from std.python import PythonObject
from std.python.bindings import PythonModuleBuilder


def primes(n: PythonObject) raises -> PythonObject:
    var limit = Int(py=n)
    var count = 0
    for k in range(2, limit):
        var d = 2
        while d * d <= k and k % d != 0:
            d += 1
        if d * d > k:
            count += 1
    return PythonObject(count)


@export
def PyInit_calc() abi("C") -> PythonObject:
    try:
        var m = PythonModuleBuilder("calc")
        m.def_function[primes]("primes")
        return m.finalize()
    except e:
        abort(String(e))
