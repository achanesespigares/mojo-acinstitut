struct PiggyBank:
    var euros: Int

    def __init__(out self):
        self.euros = 0

    def deposit(self, amount: Int):
        self.euros += amount


def main():
    var h = PiggyBank()
    h.deposit(10)
    print(h.euros)
