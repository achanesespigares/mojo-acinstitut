# What the exercises of chapter 18 say.
from std.python import Python, PythonObject

def with_net():
    try:
        var np = Python.import_module("numpy")
        print("NumPy", np.__version__)
    except:
        print("NumPy is missing. To install it: pip install numpy")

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
        print(math.root(4))
    except e:
        print("18.2", e)
    var dates = Python.import_module("datetime")
    print("18.3", String(dates.date.today()).byte_length())
    var bi = Python.import_module("builtins")
    var grades = Python.list(7, 4, 9)
    var total = PythonObject(0)
    for x in grades:
        total = bi.sum(Python.list(total, x))
    print("18.4", total, bi.sum(grades))
    with_net()
    var x: PythonObject = 7
    print(x)
    x = "seven"
    print(x)
