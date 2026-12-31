from std.python import Python

def main() raises:
    var math = Python.import_module("math")
    var n: Int = math.pi
    print(n)
