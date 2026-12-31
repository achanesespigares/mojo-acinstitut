def main():
    var words: List[String] = ["sun", "moon", "sun"]
    var counts: Dict[String, Int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    print(counts)
