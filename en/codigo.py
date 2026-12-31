"""codigo.py · traduce los programas del libro (los de los capítulos y los de comprobaciones/) con nombres.txt.

Solo cambia los nombres, los textos entre comillas y los comentarios: ni una instrucción ni una línea. Así cada programa inglés
es el español con otros nombres, y se puede comprobar (en/comprobaciones/bloques.py).

    python3 en/codigo.py ARCHIVO [AMBITO]       escribe la traducción y, aparte, lo que no está en la tabla ni en no-se-traducen.txt
    from codigo import traduce                  traduce(texto, "07-3", avisa=lista)

nombres.txt: «español⟹inglés», una línea por nombre, texto entre comillas o comentario (# …).
  [07]         solo en ese capítulo; [07-3], solo en ese programa; [c05-08], solo en comprobaciones/05-08.mojo; varios, con comas
  $…           una frase tal cual, antes que nada (también dentro de unas comillas o de lo que escribe un programa)
"""
import re
import sys
from pathlib import Path

EN = Path(__file__).resolve().parent
TROZO = re.compile(r"(?P<com>#[^\n]*)|(?P<cad>\"\"\".*?\"\"\"|\"(?:[^\"\\\n]|\\.)*\"|'(?:[^'\\\n]|\\.)*')|(?P<nom>[^\W\d]\w*)|(?P<num>\d[\w.]*)|(?P<otro>.)", re.S)
F = EN / "comprobaciones" / "no-se-traducen.txt"
CONOCIDOS = {x for l in F.read_text(encoding="utf-8").splitlines() for x in ([l] if l[:1] in "\"'#" else l.split())} if F.exists() else set()


def lee():
    reglas, vistos = [], {}                                          # (ámbito o None, español, inglés)
    for n, l in enumerate((EN / "nombres.txt").read_text(encoding="utf-8").splitlines(), 1):
        if not l.strip() or l.startswith("# ──") or l.startswith("#:"):
            continue
        if l.count("⟹") != 1:
            raise SystemExit(f"nombres.txt:{n}: hace falta un «⟹» y solo uno")
        a, b = l.split("⟹")
        m = re.match(r"\[([\w,-]+)\] (.*)", a, re.S)
        for c in m[1].split(",") if m else [None]:
            k = m[2] if m else a
            if (c, k) in vistos:
                raise SystemExit(f"nombres.txt:{n}: «{k}» ya está en la línea {vistos[c, k]}")
            vistos[c, k] = n
            reglas.append((c, k, b))
    return reglas


REGLAS = lee()


def cadena(amb):
    """Los ámbitos que cuentan, del más general al más concreto. c05-08 son los capítulos 5 a 8, y encima lo suyo."""
    if not amb:
        return [None]
    if m := re.match(r"c(\d\d)-(\d\d)$", amb):
        return [None, *(f"{n:02d}" for n in range(int(m[1]), int(m[2]) + 1)), amb]
    if m := re.match(r"c?(\d\d)", amb):
        return list(dict.fromkeys([None, m[1], amb]))
    return [None, amb]


def tabla(amb):
    out = {}
    for c in cadena(amb):
        out |= {k: b for a, k, b in REGLAS if a == c}
    return out


def ambito(ruta):
    """03-decidir-4.mojo → 03-4; comprobaciones/05-08.mojo → c05-08; comprobaciones/errores/06-solo-mirar.mojo → c06-solo-mirar."""
    p = Path(ruta)
    if p.stem in ("cuentas", "cuentas2", "19-desde-python"):
        return "19"
    if "programas" in p.parts and (m := re.match(r"(\d\d)-.*-(\d+)$", p.stem)):
        return f"{m[1]}-{m[2]}"
    return "c" + p.stem if p.stem[:2].isdigit() else None


def traduce(t, amb=None, avisa=None):
    tab, marcas = tabla(amb), []
    for k in sorted((k for k in tab if k[0] == "$"), key=len, reverse=True):
        if k[1:] in t:
            marcas.append(tab[k])
            t = t.replace(k[1:], f"\x00{len(marcas) - 1}\x01")

    def cambia(m):
        s, g = m.group(), m.lastgroup
        if s in tab:
            return tab[s]
        if g == "cad" and "\x00" in s or g in ("otro", "num"):
            return s
        if g == "com" and "\x00" in s:
            return s
        if avisa is not None and s not in CONOCIDOS and (g != "cad" or re.search(r"[^\W\d_]", s)):
            avisa.append((g, s))
        return s
    # las marcas no pueden partirse: \x00 y \x01 son «otro», y el número de en medio, «num»
    t = TROZO.sub(cambia, t)
    return re.sub(r"\x00(\d+)\x01", lambda m: marcas[int(m[1])], t)


if __name__ == "__main__":
    f, avisos = Path(sys.argv[1]), []
    sys.stdout.write(traduce(f.read_text(encoding="utf-8"), sys.argv[2] if len(sys.argv) > 2 else ambito(f), avisos))
    for a in dict.fromkeys(avisos):
        print("·", *a, file=sys.stderr)
