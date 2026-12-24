"""El programa del capítulo 21, en Python: escribe exactamente lo mismo."""
import re
from collections import Counter

texto = open("quijote.txt", encoding="utf-8").read().lower()
veces = Counter(re.findall(r"[^\W\d_]+", texto))
print(sum(veces.values()), "palabras,", len(veces), "distintas")
for palabra, n in veces.most_common(10):
    print(n, palabra)
