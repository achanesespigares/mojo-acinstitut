def main() raises:
    var ages: Dict[String, Int] = {"Ana": 17, "Leo": 16}
    ages["Vic"] = 18
    ages["Ana"] += 1
    var a = ages["Ana"]
    print(a, len(ages))
