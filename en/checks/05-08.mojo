# What chapters 5 to 8 say and no viewer shows: strings that are copied on write, and the answers to the exercises.
def in_order(var v: List[Int]) -> List[Int]:
    sort(v)
    return v^

def double_all(mut v: List[Int]):
    for ref n in v:
        n *= 2

def largest(v: List[Int]) -> Int:
    var m = v[0]
    for n in v:
        if n > m:
            m = n
    return m

def main():
    var s = "hello everybody, this is a pretty long piece of text"
    var t = s
    print("ch 5: same place", Int(s.unsafe_ptr()) == Int(t.unsafe_ptr()))
    t += "!"
    print("ch 5: after the change", Int(s.unsafe_ptr()) == Int(t.unsafe_ptr()))
    var i = 3
    var j = i
    var k = j
    j = 10
    print("ch 5: ex 1", i, j, k)
    var x: List[Int] = [1, 2]
    var y = x.copy()
    x[0] = 9
    print("ch 5: ex 2", x, y)
    var v: List[Int] = [3, 1, 2]
    print("ch 6: largest", largest(v))
    double_all(v)
    print("ch 6: double_all", v)
    var c: List[Int] = [1, 2]
    var d = c^
    c = [5]
    print("ch 7: ex 1", c, d)
    var a: List[Int] = [3, 1, 2]
    var b = in_order(a.copy())
    print("ch 7: ex 4 with a copy", a, b)
    a = in_order(a^)
    print("ch 7: ex 4 without a copy", a)
