struct PiggyBank:
    var euros: Int
    var times: Int

    def __init__(out self):
        self.euros = 0
        self.times = 0

    def deposit(mut self, amount: Int):
        self.euros += amount
        self.times += 1

    def average(self) -> Float64:
        return Float64(self.euros) / Float64(self.times)


def main():
    var h = PiggyBank()
    h.deposit(10)
    h.deposit(5)
    var m = h.average()
    print(h.euros, m)
