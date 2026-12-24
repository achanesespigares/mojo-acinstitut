struct Lampara:
    var sitio: String

    def __init__(out self, sitio: String):
        self.sitio = sitio
        print("Enciendo la de la", self.sitio)

    def __deinit__(deinit self):
        print("Apago la de la", self.sitio)


def recoge(var l: Lampara):
    print("Recojo la de la", l.sitio)
    print("Cierro la puerta")


def main():
    var a = Lampara("mesa")
    recoge(a^)
    print("Fin")
