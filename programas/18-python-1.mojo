from std.python import Python

def main() raises:
    var estad = Python.import_module("statistics")
    var notas = Python.list(7, 4, 9, 5)
    var m = estad.mean(notas)
    var media = Float64(py=m)
    print(media * 10)
