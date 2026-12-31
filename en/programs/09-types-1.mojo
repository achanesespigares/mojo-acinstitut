@fieldwise_init
struct Student:
    var name: String
    var grade: Float64


def main():
    var a = Student("Ana", 6.5)
    var b = Student("Leo", 8)
    a.grade += 1
    print(a.name, a.grade)
    print(b.name, b.grade)
