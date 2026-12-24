def main():
    var palabras: List[String] = ["sol", "luna", "sol"]
    var veces: Dict[String, Int] = {}
    for p in palabras:
        veces[p] = veces.get(p, 0) + 1
    print(veces)
