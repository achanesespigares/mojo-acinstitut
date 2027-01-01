struct Lamp:
    var name: String

    def __init__(out self, name: String):
        self.name = name
        print("Turning on the", self.name)

    def __deinit__(deinit self):
        print("Turning off the", self.name)


def main():
    var a = Lamp("desk lamp")
    var b = Lamp("kitchen lamp")
    print("Reading by the", a.name)
    print("Off to have dinner")
    print("Having dinner by the", b.name)
    print("Done")
