# Exercises 1, 2, and 3 of chapter 21. It runs from textos/, where quijote.txt is.
@fieldwise_init
struct Card(Copyable):
    var word: String
    var count: Int


def letter_length(b: Span[Byte, _], i: Int) -> Int:
    if b[i] >= 97 and b[i] <= 122:
        return 1
    if b[i] == 0xC3 and b[i + 1] != 0x97 and b[i + 1] != 0xB7:
        return 2
    return 0


def count_words(text: String) raises -> Dict[String, Int]:
    var b = text.as_bytes()
    var counts: Dict[String, Int] = {}
    var i = 0
    while i < len(b):
        var j = i
        while j < len(b) and letter_length(b, j) > 0:
            j += letter_length(b, j)
        if j > i:
            var w = String(text[byte=i:j])
            counts[w] = counts.get(w, 0) + 1
            i = j
        else:
            i += 1
    return counts^


def goes_first(x: Card, y: Card) -> Bool:
    if x.count != y.count:
        return x.count > y.count
    return x.word < y.word


def main() raises:
    var text: String
    with open("quijote.txt", "r") as f:
        text = f.read().lower()

    var counts = count_words(text)

    var cards: List[Card] = []
    var total = 0
    for e in counts.items():
        cards.append(Card(e.key.copy(), e.value))
        total += e.value
    sort(cards, goes_first)

    print(total, "words,", len(cards), "different")
    for k in range(10, 20):
        print(cards[k].count, cards[k].word)
    var only_once = 0
    for f in cards:
        if f.count == 1:
            only_once += 1
    print("only once:", only_once)
    var longest = 0
    for k in range(len(cards)):
        if cards[k].word.byte_length() > cards[longest].word.byte_length(): longest = k
    print("the longest:", cards[longest].word, cards[longest].word.byte_length())
