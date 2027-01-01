# The answers to exercises 3 and 5 of chapter 19, put together as a module.
from std.os import abort
from std.python import PythonObject
from std.python.bindings import PythonModuleBuilder

def is_prime(n: PythonObject) raises -> PythonObject:
    var k = Int(py=n)
    if k < 2:
        return PythonObject(False)
    var d = 2
    while d * d <= k:
        if k % d == 0:
            return PythonObject(False)
        d += 1
    return PythonObject(True)

def primes(n: PythonObject) raises -> PythonObject:
    var limit = Int(py=n)
    if limit < 0:
        raise Error("primes: the number can't be negative")
    return PythonObject(limit)

@export
def PyInit_calc2() abi("C") -> PythonObject:
    try:
        var m = PythonModuleBuilder("calc2")
        m.def_function[is_prime]("is_prime")
        m.def_function[primes]("primes")
        return m.finalize()
    except e:
        abort(String(e))
