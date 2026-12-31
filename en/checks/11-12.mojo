trait Shape:
    def area(self) -> Float64: ...

    def name(self) -> String:
        return "shape"

@fieldwise_init
struct Square(Shape):
    var side: Float64
    def area(self) -> Float64:
        return self.side * self.side

@fieldwise_init
struct Circle(Shape):
    var radius: Float64
    def area(self) -> Float64:
        return 3.14159 * self.radius * self.radius
    def name(self) -> String:
        return "circle"

def larger_area[S: Shape, T: Shape](a: S, b: T) -> Float64:
    if a.area() > b.area():
        return a.area()
    return b.area()

def larger[T: Comparable & ImplicitlyCopyable](a: T, b: T) -> T:
    if a > b:
        return a
    return b

def repeat[times: Int](text: String):
    comptime for i in range(times):
        print("ch 12:", i, text)

def roll[sides: Int](number: Int) -> Int:
    comptime assert sides > 1, "a die needs at least two sides"
    return number % sides + 1

def average[how_many: Int](grades: List[Float64]) -> Float64:
    comptime assert how_many > 0, "at least one grade is needed"
    return grades[0]

def main():
    print("ch 11: ex 1 and 4", larger_area(Square(3), Circle(2)), Square(1).name(), Circle(1).name())
    print("ch 11: larger", larger(3, 8), larger(2.5, 1.5), larger(String("ana"), String("leo")))
    comptime n = 3
    repeat[n]("hello")
    comptime sides = 20
    print("ch 12: ex 2", roll[sides](7), average[1]([7]))
