def sube(nota: Float64) -> Float64:
    var nueva = nota + 1
    return nueva


def main():
    var examen = 6.0
    var final = sube(examen)
    print(examen, final)
