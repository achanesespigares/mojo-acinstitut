from std.python import Python

def main() raises:
    var stats = Python.import_module("statistics")
    var grades = Python.list()
    try:
        print(stats.mean(grades))
    except e:
        print("Python complains:", e)
    print("And we're still here.")
