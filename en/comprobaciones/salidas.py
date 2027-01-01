"""salidas.py · lo que dicen las comprobaciones guardadas, en los dos idiomas: ¿lo mismo, con otras palabras?

    python3 en/comprobaciones/salidas.py

Compara cada comprobaciones/NN.txt con el suyo de en/checks/: las mismas líneas y, en cada una, los mismos números. Y mira que las
salidas que enseñan los capítulos 21 y 22 (la lista de palabras y el dibujo) sean las de los programas: SALIDA.txt de programas.py, si se da.
"""
import re
import sys
from pathlib import Path

EN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EN))
from construye import CHECKS  # noqa: E402

mal = n = 0
for p in sorted((EN.parent / "comprobaciones").glob("*.txt")):
    a, b = (f.read_text(encoding="utf-8").splitlines() for f in (p, EN / "checks" / f"{CHECKS.get(p.stem, p.stem)}.txt"))
    n += len(b)
    num = lambda t: re.findall(r"\d+(?:\.\d+)?", t)  # noqa: E731
    d = [f"{len(a)} líneas y {len(b)}"] if len(a) != len(b) else [f"{x}  →  {y}" for x, y in zip(a, b) if num(x) != num(y)]
    if d:
        mal += 1
        print(p.stem, *d[:8], sep="\n    ")
if sys.argv[1:]:
    dicho = Path(sys.argv[1]).read_text(encoding="utf-8")
    plano = lambda t: "\n".join(l.rstrip() for l in t.strip("\n").splitlines()).strip("\n")  # noqa: E731
    for cap, prog in (("21-quixote", "21-quixote-3"), ("21-quixote", "21-quixote-1"), ("22-mandelbrot", "22-mandelbrot-1")):
        sale = plano(dicho.split(f"programs/{prog}.mojo (sale con 0)\n")[1].split("\n════")[0].split("Failed to")[0])
        if sale not in "\n".join(plano(m) for m in re.findall(r"```text\n(.*?)```", (EN / "chapters" / f"{cap}.md").read_text(encoding="utf-8"), re.S)):
            mal += 1
            print(f"{cap}: no enseña lo que sale de {prog}")
print(f"{n} líneas, {mal} con algo que mirar")
sys.exit(1 if mal else 0)
