def main():
    var notas: List[Float64] = [7, 3, 9, 8]
    var suma = 0.0
    var aprobadas = 0
    for nota in notas:
        if nota < 5:
            continue
        suma += nota
        aprobadas += 1
    print(suma / Float64(aprobadas))
