struct Hucha:
    var euros: Int

    def __init__(out self):
        self.euros = 0

    def mete(self, cuanto: Int):
        self.euros += cuanto


def main():
    var h = Hucha()
    h.mete(10)
    print(h.euros)
