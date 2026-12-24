# Un millón de veces lo mismo, en ns: la raíz pedida a Python y la de Mojo; sumar en un PythonObject y en un Int; Python solo;
# y sumar un millón de decimales de NumPy pidiéndolos uno a uno, mirando su memoria, y con v.sum().
from std.benchmark import keep
from std.math import sqrt
from std.python import Python, PythonObject
from std.python.numpy import from_numpy_array
from std.time import perf_counter_ns

comptime V = 1_000_000

def main() raises:
    var math = Python.import_module("math")
    var bi = Python.import_module("builtins")
    var t = perf_counter_ns()
    var s = 0.0
    for i in range(V): s += Float64(py=math.sqrt(i))
    keep(s)
    print("raiz-python", perf_counter_ns() - t)
    t = perf_counter_ns()
    s = 0.0
    for i in range(V): s += sqrt(Float64(i))
    keep(s)
    print("raiz-mojo", perf_counter_ns() - t)
    t = perf_counter_ns()
    var p = PythonObject(0)
    for i in range(V): p += i
    print("suma-objeto", perf_counter_ns() - t)
    var np = Python.import_module("numpy")
    var v = np.arange(V, dtype="float64")
    _ = v.sum()
    t = perf_counter_ns()
    s = 0.0
    for x in v: s += Float64(py=x)
    keep(s)
    print("numpy-uno-a-uno", perf_counter_ns() - t)
    t = perf_counter_ns()
    var vista = from_numpy_array[.float64](v)
    s = 0.0
    for x in vista: s += x
    keep(s)
    print("numpy-vista", perf_counter_ns() - t)
    t = perf_counter_ns()
    var q = v.sum()
    print("numpy-sum", perf_counter_ns() - t)
    _ = q; _ = bi
