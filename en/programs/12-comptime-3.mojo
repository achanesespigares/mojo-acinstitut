def repeat[times: Int](text: String):
    for _ in range(times):
        print(text)


def main():
    var n = 3
    repeat[n]("hello")
