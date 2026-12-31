def add_point(grade: Float64) -> Float64:
    var new_grade = grade + 1
    return new_grade


def main():
    var exam = 6.0
    var final = add_point(exam)
    print(exam, final)
