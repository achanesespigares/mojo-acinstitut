from std.python import Python

def main() raises:
    var stats = Python.import_module("statistics")
    var grades = Python.list(7, 4, 9, 5)
    var m = stats.mean(grades)
    var average = Float64(py=m)
    print(average * 10)
