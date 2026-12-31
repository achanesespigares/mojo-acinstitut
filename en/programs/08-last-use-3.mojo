struct Lamp:
    var name: String

    def __init__(out self, name: String):
        self.name = name
        print("Turning on the", self.name)

    def __deinit__(deinit self):
        print("Turning off the", self.name)


def put_away(var l: Lamp):
    print("Putting away the", l.name)
    print("Closing the door")


def main():
    var a = Lamp("desk lamp")
    put_away(a^)
    print("Done")
