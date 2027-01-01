"""trazas.py · lo que grabó el depurador de Mojo, en los dos idiomas: ¿es el mismo programa con otros nombres?

    python3 en/comprobaciones/trazas.py [05 06…]

Recorre datos/trazas y en/datos/trazas a la vez. Tienen que tener los mismos pasos, las mismas líneas, los mismos tipos y bytes y los
mismos valores; los nombres y los textos, los de nombres.txt. No se comparan las columnas de los mensajes del compilador, que cambian
con el largo de los nombres. Lo que sale es lo que hay que mirar.
"""
import json
import re
import sys
from pathlib import Path

EN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EN))
import codigo  # noqa: E402
from construye import en_ingles  # noqa: E402


def limpio(t):
    """Un mensaje del compilador sin el archivo, las columnas ni los dibujos que señalan."""
    t = re.sub(r"[\w-]+(\.mojo):\d+:\d+", r"\1", re.sub(r"(?m)^[ ~]*\^[ ~^]*$|^ *~+.*$", "", t))
    return re.sub(r"\s+", " ", t).strip()


def igual(a, b, amb):
    """El mismo texto, con los nombres de nombres.txt: suelto, entre comillas, o dentro de lo que escribe el programa."""
    if b in (a, codigo.traduce(a, amb)) or codigo.traduce(f'"{a}"', amb) == f'"{b}"':
        return True
    tab = codigo.tabla(amb)
    textos = sorted([(k[1:-1], v[1:-1]) for k, v in tab.items() if k[0] == '"' and len(k) > 3] + [(k[1:], v) for k, v in tab.items() if k[0] == "$"], key=lambda x: -len(x[0]))
    for k, v in textos:
        k = k.strip()
        v = v.strip()
        a = re.sub(rf"(?<!\w){re.escape(k)}(?!\w)", lambda m: "".join(f"\x02{c}" for c in v), a)     # lo ya puesto no se vuelve a traducir
    a = re.sub(r"(?<!\x02)[^\W\d_]\w*", lambda m: tab.get(m[0], m[0]), a).replace("\x02", "")
    return limpio(a) == limpio(b) or en_ingles(a) == b


def mira(a, b, ruta, amb, out):
    if type(a) is not type(b):
        out.append((ruta, a, b))
    elif isinstance(a, dict):
        ka = {k: next((t for t in (k, codigo.traduce(k, amb), codigo.traduce(f'"{k}"', amb).strip('"')) if t in b), None) for k in a}
        if None in ka.values() or len(a) != len(b):
            out.append((ruta + "{}", sorted(a), sorted(b)))
        for k, q in ka.items():
            if k in ("hash", "casillas") and a.get("pares") != b.get("pares"):       # otra clave, otro número y otra casilla
                continue
            if q is not None:
                mira(a[k], b[q], f"{ruta}.{k}", amb, out)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append((f"{ruta}#", len(a), len(b)))
        for i, (x, y) in enumerate(zip(a, b)):
            mira(x, y, f"{ruta}[{i}]", amb, out)
    elif isinstance(a, str):
        if not igual(a, b, amb):
            out.append((ruta, a, b))
    elif a != b and not ruta.endswith((".columna", ".col")):
        out.append((ruta, a, b))


def main():
    total = distintas = pasos = 0
    for p in sorted((EN.parent / "datos" / "trazas").glob("*.json")):
        if sys.argv[1:] and p.name[:2] not in sys.argv[1:]:
            continue
        total += 1
        a, b = (json.loads(f.read_text(encoding="utf-8")) for f in (p, EN / "datos" / "trazas" / en_ingles(p.name)))
        pasos += len(b.get("pasos", []))
        out = []
        mira(a, b, "", codigo.ambito("programas/" + p.stem + ".mojo"), out)
        if out:
            distintas += 1
            tipos = {}
            for r, x, y in out:
                tipos.setdefault(re.sub(r"\[\d+\]", "", r), []).append((str(x)[:160], str(y)[:160]))
            print(p.stem)
            for k, v in tipos.items():
                print(f"    {k} ({len(v)}): " + " · ".join(f"{x!r} → {y!r}" for x, y in list(dict.fromkeys(v))[:4]))
    print(f"{total} grabaciones, {pasos} pasos, {distintas} con algo que mirar")
    return distintas


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
