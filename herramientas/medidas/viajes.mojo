# Módulo para medir el viaje de Python a Mojo: una función que casi no hace nada, y la suma de cuadrados de un vector de NumPy sin copiarlo.
from std.algorithm import vectorize
from std.os import abort
from std.python import PythonObject
from std.python.bindings import PythonModuleBuilder
from std.python.numpy import from_numpy_array

def doble(n: PythonObject) raises -> PythonObject:
    return PythonObject(Int(py=n) * 2)

def cuadrados(v: PythonObject) raises -> PythonObject:
    var vista = from_numpy_array[.float64](v)
    var p = vista.unsafe_ptr()
    var suma = 0.0

    def tanda[ancho: Int](i: Int) {imm p, mut suma}:
        var x = p.unsafe_load[width=ancho](i)
        suma += (x * x).reduce_add()

    vectorize[8](len(vista), tanda)
    return PythonObject(suma)

@export
def PyInit_viajes() abi("C") -> PythonObject:
    try:
        var m = PythonModuleBuilder("viajes")
        m.def_function[doble]("doble")
        m.def_function[cuadrados]("cuadrados")
        return m.finalize()
    except e:
        abort(String(e))
