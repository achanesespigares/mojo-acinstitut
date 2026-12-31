trait Shape:
    def area(self) -> Float64: ...


@fieldwise_init
struct Circle(Shape):
    var radius: Float64


def main():
    var c = Circle(2)
    print(c.radius)
