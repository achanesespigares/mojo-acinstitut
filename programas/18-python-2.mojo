from std.python import Python

def main() raises:
    var estad = Python.import_module("statistics")
    var notas = Python.list()
    try:
        print(estad.mean(notas))
    except e:
        print("Python se queja:", e)
    print("Y aquí seguimos.")
