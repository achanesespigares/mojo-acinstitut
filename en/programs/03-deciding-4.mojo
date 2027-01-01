def main():
    var grades: List[Float64] = [7, 3, 9, 8]
    var total = 0.0
    var num_passed = 0
    for grade in grades:
        if grade < 5:
            continue
        total += grade
        num_passed += 1
    print(total / Float64(num_passed))
