#!/usr/bin/env python3
"""Ejecuta cada programa de programas/ dentro del depurador de Mojo y guarda lo que ve en datos/trazas/.

Se para en cada línea y copia las variables (listas, números y vectores SIMD con sus carriles).
Los visualizadores no calculan nada: solo cuentan lo que hay en esos archivos.

    python3 herramientas/trazar.py [--comprobar]     # MOJO=ruta/a/mojo si no está en el PATH

--comprobar no escribe: falla si algo no coincide con lo guardado.
"""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile
RAIZ = pathlib.Path(__file__).resolve().parent.parent
MOJO = os.environ.get("MOJO") or shutil.which("mojo") or sys.exit("No encuentro mojo")
VERSION = subprocess.run([MOJO, "--version"], capture_output=True, text=True).stdout.split()[1]
PAQ = next(pathlib.Path(MOJO).resolve().parent.parent.glob("lib/python*/site-packages/modular"))

def orden(*a, **k): return subprocess.run([str(x) for x in a], capture_output=True, text=True, timeout=120, **k)
def limpia(t): return "\n".join(l for l in t.splitlines() if "Crashpad" not in l).strip()
def num(t):
    try: return float(t) if re.search(r"[.eE]", t) else int(t)
    except ValueError: return None                                # NaN o basura: aún no se ha calculado

def lee_variables(texto):
    """De la salida de «frame variable -L» a {nombre: valor}. Las direcciones quedan en «_dir» (la variable) y «_monton» (los elementos de una lista)."""
    r, dirs, monton = {}, {}, {}
    lineas, actual = [], None
    for l in texto.splitlines():                                    # -L pone la dirección delante de cada línea
        m = re.match(r"(0x[0-9a-f]+)?: (.*)$", l); d, l = (m[1], m[2]) if m else (None, l)
        if n := re.match(r"\(.+?\) (\w+) = ", l): actual = n[1]; dirs[actual] = d
        elif re.match(r"\s+\[0\] = ", l) and actual: monton.setdefault(actual, d)
        lineas.append(l)
    texto = "\n".join(lineas)
    for m in re.finditer(r"^\((\w+)\) (\w+) = \{\n((?:  \w+ = .*\n)+)\}", texto, re.M):   # un struct, con sus campos
        campos = re.findall(r'  (\w+) = "(.*)"', m[3])
        if campos: r[m[2]] = {"clase": "objeto", "tipo": m[1], "campos": dict(campos), "valores": [v for _, v in campos]}
    texto = re.sub(r"= \{\n(.*?)\n\}", lambda m: "= (" + re.sub(r"\s*(?:\(\w+\) )?(\[\d+\] = [\w.+-]+)\n?", r"\1, ", m[1] + "\n") + ")", texto, flags=re.S)
    for l in texto.splitlines():
        m = re.match(r"\((.+)\) (\w+) = (.*)$", l)
        if not m: continue
        tipo, n, v = m.groups()
        if "simd<" in tipo:
            vals = re.findall(r"\[\d+\] = ([^,)]+)", v); logico = "i1" in tipo or "bool" in tipo
            r[n] = {"clase": "simd", "tipo": "Bool" if logico else "Float64" if "f64" in tipo else "Int", "valores": [(x.strip() in ("true", "True", "1", "-1")) if logico else num(x) for x in vals]}
        elif tipo.startswith("List"):
            if "[" not in v: continue                            # todavía no se ha creado
            r[n] = {"clase": "lista", "tipo": "Int", "valores": [num(x) for x in re.findall(r"-?[\d.]+(?:e[+-]?\d+)?", v[v.index("[") + 1:v.index("]")])]}
        elif "pointer" in tipo: r[n] = {"clase": "puntero"}
        elif tipo == "String":
            if m := re.fullmatch(r'"(.*)"', v): r[n] = {"clase": "texto", "tipo": "String", "valores": [m[1]]}
        elif "<bool>" in tipo or tipo == "Bool": r[n] = {"clase": "logico", "tipo": "Bool", "valores": [v == "True"]}
        elif m := re.search(r"<([su])i8>", tipo): r[n] = {"clase": "numero", "tipo": "Int8" if m[1] == "s" else "UInt8", "valores": [num(v)], "bits": f"{int(v) & 255:08b}"}
        elif re.fullmatch(r"-?[\d.]+(e[+-]?\d+)?", v): r[n] = {"clase": "numero", "tipo": "Float64" if "f64" in tipo else "Int", "valores": [num(v)]}
    for n, x in r.items():
        x["_dir"] = dirs.get(n)
        if x["clase"] == "lista": x["_monton"] = monton.get(n)
    return r

def ambitos(cod):
    """Antes de ejecutar cada línea: {variable a la vista: ¿se va a usar todavía?}. Un texto o una lista mueren tras su último uso."""
    L = cod.split("\n"); sang = lambda i: len(L[i]) - len(L[i].lstrip())
    decl = []
    for i, l in enumerate(L):
        if m := re.match(r"def \w+\((.*)\)", l): decl += [(a, i, 4) for a in re.findall(r"(\w+):", m[1])]
        if m := re.match(r"\s*var (\w+)", l): decl.append((m[1], i, sang(i)))
        if m := re.match(r"\s*for (?:ref )?(\w+) in", l): decl.append((m[1], i, sang(i) + 4))
    apunta = {m[1]: m[2] for l in L if (m := re.match(r"\s*var (\w+) = (\w+)\.unsafe_ptr\(\)", l))}
    bucles = [(i, max(j for j in range(i, len(L)) if j == i or all(sang(k) > sang(i) for k in range(i + 1, j + 1) if L[k].strip()) and L[j].strip()))
              for i, l in enumerate(L) if re.match(r"\s*for ", l)]
    usa = lambda n, i: bool(re.search(rf"\b{n}\b", L[i])) or any(d == n and re.search(rf"\b{p}\b", L[i]) for p, d in apunta.items())
    vista = {}
    for c in range(len(L)):
        if not L[c].strip(): continue
        s = {}
        for n, d, a in decl:
            if not (d < c and all(sang(k) >= a for k in range(d + 1, c + 1) if L[k].strip())): continue
            zona = set(range(c, next((k for k in range(c + 1, len(L)) if L[k].startswith("def ")), len(L))))   # hasta el final de su función
            for i, f in bucles:
                if i <= c <= f: zona |= set(range(i, f + 1))
            s[n] = any(usa(n, k) for k in zona if L[k].strip())
        vista[c + 1] = s
    return vista

def a_la_vista(vs, vista):
    """Los números siguen en su sitio aunque ya no se usen; lo demás, solo mientras se vaya a usar."""
    return {n: vs[n] for n, vivo in vista.items() if n in vs and (vivo or vs[n]["clase"] in ("numero", "logico"))}

def traza(prog):
    cod = prog.read_text().rstrip("\n"); L = cod.split("\n")
    sola = orden(MOJO, "run", prog)
    d = {"mojo": VERSION, "codigo": cod, "salida": sola.stdout, "error": limpia(sola.stderr).replace(str(prog), prog.name)}
    if sola.returncode: d["pasos"] = []; return d
    with tempfile.TemporaryDirectory() as t:
        exe = pathlib.Path(t) / "p"
        r = orden(MOJO, "build", "-O0", "-g2", prog, "-o", exe)
        assert exe.exists(), r.stderr
        con_struct = "struct " in cod                                # entonces solo se para en main y en las funciones sueltas
        dentro = lambda i: next((L[k] for k in range(i, -1, -1) if L[k] and not L[k][0].isspace()), "").startswith("struct ")
        ejec = [i + 1 for i, l in enumerate(L) if l.startswith("    ") and l.strip() and not dentro(i)]
        salida = pathlib.Path(t) / "salida"
        g = [f"plugin load {PAQ}/lib/libMojoLLDB.so"] + [f"breakpoint set --file {prog.name} --line {i}" for i in ejec] + [f"process launch -o {salida}"]
        varias = len(re.findall(r"^def ", cod, re.M)) > 1
        for _ in range(140): g += ["frame variable -L"] + (["bt 4", "frame select 1", "frame variable -L"] if varias else []) + [f"platform shell wc -l {salida}", "continue"]
        (pathlib.Path(t) / "g").write_text("\n".join(g) + "\nquit\n")
        s = orden(PAQ / "bin/mojo-lldb", "--batch", "-s", pathlib.Path(t) / "g", exe).stdout
    vista, pasos = ambitos(cod), []
    letras, ultimos = {}, set()                                     # los bloques de memoria se llaman A, B, C… por orden de aparición
    def ordena(vs, suyas={}, quien=""):
        """Cambia las direcciones por algo que se pueda leer: el bloque, y si es la misma variable de quien ha llamado."""
        for n, x in vs.items():
            d = x.pop("_dir", None); b = x.pop("_monton", None)
            if b: x["bloque"] = b
            if igual := [k for k, y in suyas.items() if d and y.get("_dir") == d]: x["es"] = f"{quien}.{igual[0]}"
        return vs
    tipo_lista = lambda n: (re.search(rf"\b{n}: List\[(\w+)\]", cod) or re.search(r"List\[(\w+)\]", cod))[1]      # el depurador solo dice «List»
    for trozo in re.split(r"Process \d+ stopped\n", s)[1:]:
        m = re.search(r"^-> (\d+)\s", trozo, re.M)
        if not m: continue
        li = int(m[1])
        if pasos and pasos[-1]["linea"] == li: continue            # varias paradas en la misma línea: vale la primera
        partes = trozo.split("(lldb) frame variable -L")
        vs = lee_variables(re.split(r"\(lldb\) (?:bt|platform)", partes[1])[0]) if len(partes) > 1 else {}
        for n, x in vs.items():
            if x["clase"] == "lista": x["tipo"] = tipo_lista(n)
        pasos.append({"linea": li, "variables": a_la_vista(vs, vista[li]), "todo": vs})
        if con_struct: pasos[-1]["lineas"] = int(re.search(r"^\s*(\d+) \S*/salida", trozo, re.M)[1])
        if varias:                                                 # quién ha llamado a quién, con sus variables
            pila = re.findall(rf"frame #\d+: \S+ [^\n]*?::(\w+)\([^\n]*? at {re.escape(prog.name)}:(\d+)", trozo.split("(lldb) bt")[1].split("(lldb) frame select")[0])
            assert len(pila) <= 2, "el trazador solo mira una función y quien la llama"
            pasos[-1]["pila"] = [{"funcion": f, "linea": int(l)} for f, l in pila]
            if len(pila) == 2:
                w = lee_variables(partes[2].split("(lldb) platform")[0])
                for n, x in w.items():
                    if x["clase"] == "lista": x["tipo"] = tipo_lista(n)
                ordena(vs, w, pila[1][0]); pasos[-1]["pila"][1]["variables"] = ordena(a_la_vista(w, vista[int(pila[1][1])]))
        ordena(vs)
        todas = [x for m in [pasos[-1]["variables"]] + [q.get("variables", {}) for q in pasos[-1].get("pila", [])] for x in m.values() if "bloque" in x]
        ahora = {x["bloque"] for x in todas}
        for b in [x["bloque"] for x in todas]:
            if b not in letras or b not in ultimos: letras[b] = chr(65 + len(set(letras.values()))) if b not in letras else letras[b] + "'"
            ultimos.add(b)
        ultimos = ahora
        for x in todas: x["bloque"] = letras[x["bloque"]]
        assert all(None not in v.get("valores", []) for v in pasos[-1]["variables"].values()), (prog.name, li)
    sal = sola.stdout.splitlines(True)
    # El depurador pasa de largo por algunas líneas que solo guardan un valor fijo («var suma = 0.0»). Se añaden:
    # el valor no se calcula, es el que se ve en la parada siguiente.
    fijo = lambda i: re.match(r'\s*var (\w+)(?:: \w+)? = (?:-?[\d.]+|"[^"]*")$', L[i - 1])
    k = 0
    while k < len(pasos):
        li, antes = pasos[k]["linea"], pasos[k - 1]["linea"] if k else 0
        if k and (not fijo(li - 1) or antes >= li - 1) or not k and not fijo(li - 1): k += 1; continue
        n = fijo(li - 1)[1]; vs = pasos[k]["variables"]
        if n not in vs: k += 1; continue
        pasos.insert(k, {**pasos[k], "linea": li - 1, "variables": {a: b for a, b in vs.items() if a != n}})
    # Lo mismo con los «if» que el compilador ya ha resuelto: si el programa ha llegado a la línea siguiente, ha pasado por ellos.
    sang = lambda i: len(L[i - 1]) - len(L[i - 1].lstrip())
    for k in range(len(pasos) - 1, 0, -1):
        p, q = pasos[k - 1]["linea"], pasos[k]["linea"]
        for i in range(q - 1, p, -1):
            m = re.match(r"\s*(if|elif) ", L[i - 1])
            if m and sang(i) < sang(q) and (m[1] == "if" or sang(p) <= sang(i)):
                pasos.insert(k, {**pasos[k], "linea": i, "variables": a_la_vista(pasos[k]["todo"], vista[i])})
    for x in pasos: x.pop("todo")
    k, debe = 0, []                                                      # un print escribe cuando vuelve la función a la que llama
    for p in pasos:
        hondo = len(p.get("pila", "1"))
        while debe and debe[-1] >= hondo: debe.pop(); k += 1
        p["escrito"] = k
        if L[p["linea"] - 1].strip().startswith("print("): debe.append(hondo)
    k += len(debe)
    if con_struct:                                                 # lo que hay escrito de verdad en cada parada
        for p in pasos: p["escrito"] = p.pop("lineas")
        k = len(sal)
    assert k == len(sal), f"{prog.name}: {k} print y {len(sal)} líneas"
    pasos.append({"linea": 0, "variables": {}, "escrito": k})
    d["pasos"] = pasos; return d

if __name__ == "__main__":
    mal = 0
    for p in sorted((RAIZ / "programas").glob("*.mojo")):
        d = traza(p); f = RAIZ / "datos/trazas" / (p.stem + ".json"); nuevo = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
        if "--comprobar" in sys.argv:
            ok = f.exists() and f.read_text() == nuevo; mal += not ok; print("bien" if ok else "DISTINTO", p.name)
        else: f.write_text(nuevo); print(p.name, len(d["pasos"]), "pasos", d["error"][:80])
    sys.exit(bool(mal))
