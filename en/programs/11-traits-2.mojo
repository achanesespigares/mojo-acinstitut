trait Shape:
    def area(self) -> Float64: ...


@fieldwise_init
struct Point:
    var x: Float64
    var y: Float64


def paint[S: Shape](wall: S) -> Float64:
    return wall.area() / 10


def main():
    print(paint(Point(3, 4)))
