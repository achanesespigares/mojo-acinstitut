struct Lampara:
    var sitio: String

    def __init__(out self, sitio: String):
        self.sitio = sitio
        print("Enciendo la de la", self.sitio)

    def __deinit__(deinit self):
        print("Apago la de la", self.sitio)


def main():
    var a = Lampara("mesa")
    var b = Lampara("cocina")
    print("Leo con la de la", a.sitio)
    print("Voy a cenar")
    print("Ceno con la de la", b.sitio)
    print("Fin")
