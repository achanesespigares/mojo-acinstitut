def main() raises:
    var edad: Dict[String, Int] = {"Ana": 17, "Leo": 16}
    edad["Vic"] = 18
    edad["Ana"] += 1
    var a = edad["Ana"]
    print(a, len(edad))
