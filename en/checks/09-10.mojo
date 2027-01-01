@fieldwise_init
struct Book:
    var title: String
    var pages: Int
    var on_loan: Bool

@fieldwise_init
struct Fraction(Writable):
    var top: Int
    var bottom: Int
    def __mul__(self, other: Fraction) -> Fraction:
        return Fraction(self.top * other.top, self.bottom * other.bottom)
    def __eq__(self, other: Fraction) -> Bool:
        return self.top * other.bottom == other.top * self.bottom

@fieldwise_init
struct Student(Copyable, Comparable, Writable):
    var name: String
    var grade: Float64
    def __lt__(self, other: Student) -> Bool:
        return self.grade < other.grade
    def __eq__(self, other: Student) -> Bool:
        return self.grade == other.grade

def last(v: List[Int]) -> Optional[Int]:
    if len(v) == 0:
        return None
    return v[len(v) - 1]

def main():
    var q = Book("Don Quixote", 1250, False)
    print("ch 9: ex 1", q.title, q.pages)
    print("ch 9: ex 4 and 5", Fraction(1, 2) * Fraction(2, 3), Fraction(1, 2) == Fraction(2, 4))
    var group: List[Student] = [Student("Ana", 7), Student("Leo", 9), Student("Vic", 5)]
    sort(group)
    print("ch 9: ex 6", group[0], group[2].name)
    var v: List[Int] = [5, 3, 8]
    v.append(1)
    var u = v.pop()
    sort(v)
    print("ch 10: ex 2", u, v, len(v))
    var w: List[Int] = []
    var block = 0
    var times = 0
    for i in range(100):
        w.append(i)
        if Int(w.unsafe_ptr()) != block:
            block = Int(w.unsafe_ptr())
            times += 1
            print("ch 10: it moves with", len(w), "and there's room for", w.capacity())
    print("ch 10: ex 3", times)
    var grades: List[Int] = [7, 5, 7, 9, 5, 7]
    var c: Dict[Int, Int] = {}
    for n in grades:
        c[n] = c.get(n, 0) + 1
    print("ch 10: ex 4", c)
    var clear: List[Int] = []
    print("ch 10: ex 5", last(grades).value(), last(clear).or_else(-1))
    var ages: Dict[String, Int] = {"Ana": 17}
    print("ch 10: get", ages.get("Zoe", 0), "Zoe" in ages)
