struct Hucha:
    var euros: Int
    var veces: Int

    def __init__(out self):
        self.euros = 0
        self.veces = 0

    def mete(mut self, cuanto: Int):
        self.euros += cuanto
        self.veces += 1

    def media(self) -> Float64:
        return Float64(self.euros) / Float64(self.veces)


def main():
    var h = Hucha()
    h.mete(10)
    h.mete(5)
    var m = h.media()
    print(h.euros, m)
