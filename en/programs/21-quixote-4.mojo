from max.algorithm import parallelize
from std.algorithm import vectorize
from std.sys import simd_width_of


@fieldwise_init
struct Card(Copyable):
    var word: String
    var count: Int


def lowercase(mut text: String):
    var p = text.unsafe_as_bytes_mut().unsafe_ptr()

    def batch[width: Int](k: Int) {mut p}:
        var x = p.unsafe_load[width=width](k + 1)
        var previous = p.unsafe_load[width=width](k)
        var simple = x.ge(65) & x.le(90)
        var double = previous.eq(0xC3) & x.ge(0x80) & x.le(0x9E) & x.ne(0x97)
        p.unsafe_store(k + 1, (simple | double).select(x + 32, x))

    vectorize[simd_width_of[DType.uint8]()](text.byte_length() - 1, batch)

    if p[unsafe_offset=0] >= 65 and p[unsafe_offset=0] <= 90:
        p[unsafe_offset=0] += 32


def letter_length(b: Span[Byte, _], i: Int) -> Int:
    if b[i] >= 97 and b[i] <= 122:
        return 1
    if b[i] == 0xC3 and b[i + 1] != 0x97 and b[i + 1] != 0xB7:
        return 2
    return 0


def count_words(text: StringSpan) raises -> Dict[StringSpan[text.origin], Int]:
    var b = text.as_bytes()
    var counts: Dict[StringSpan[text.origin], Int] = {}
    var i = 0
    while i < len(b):
        var j = i
        while j < len(b) and letter_length(b, j) > 0:
            j += letter_length(b, j)
        if j > i:
            var w = text[byte=i:j]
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
        text = f.read()
    lowercase(text)

    # It cuts at a space, so as not to split any word
    var middle = text.byte_length() // 2
    while text.as_bytes()[middle] != 32:
        middle += 1

    var whole = StringSpan(text)
    var parts = [count_words(whole[byte=0:0]), count_words(whole[byte=0:0])]

    def half(k: Int) {imm whole, imm middle, mut parts}:
        try:
            if k == 0:
                parts[0] = count_words(whole[byte=0:middle])
            else:
                parts[1] = count_words(whole[byte=middle:whole.byte_length()])
        except:
            pass

    parallelize(half, 2)

    for e in parts[1].items():
        parts[0][e.key] = parts[0].get(e.key, 0) + e.value

    var cards: List[Card] = []
    var total = 0
    for e in parts[0].items():
        cards.append(Card(String(e.key), e.value))
        total += e.value
    sort(cards, goes_first)

    print(total, "words,", len(cards), "different")
    for k in range(10):
        print(cards[k].count, cards[k].word)
