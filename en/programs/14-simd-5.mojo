def main():
    var grades = SIMD[DType.float64, 4](7, 3, 9, 4)
    var passing = grades.ge(5)
    var points = passing.select(grades, 0)
    print(passing)
    print(points)
    print(points.reduce_add())
