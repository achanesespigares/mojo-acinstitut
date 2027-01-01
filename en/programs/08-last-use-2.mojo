struct Lamp:
    var name: String

    def __init__(out self, name: String):
        self.name = name
        print("Turning on the", self.name)

    def __deinit__(deinit self):
        print("Turning off the", self.name)


def main():
    var a = Lamp("desk lamp")
    var b = a^
    print("Reading by the", b.name)
    print("Done")
