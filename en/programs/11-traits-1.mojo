trait Shape:
    def area(self) -> Float64: ...


@fieldwise_init
struct Square(Shape):
    var side: Float64

    def area(self) -> Float64:
        return self.side * self.side


@fieldwise_init
struct Rectangle(Shape):
    var base: Float64
    var height: Float64

    def area(self) -> Float64:
        return self.base * self.height


def paint[S: Shape](wall: S) -> Float64:
    var meters = wall.area()
    return meters / 10


def main():
    var a = paint(Square(5))
    var b = paint(Rectangle(6, 3))
    print(a, b)
