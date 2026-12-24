#!/usr/bin/env python3
"""Ejecuta cada programa de programas/ dentro del depurador de Mojo y guarda lo que ve en datos/trazas/.

Se para en cada línea y copia las variables: números, textos, listas, diccionarios, tipos propios y vectores SIMD con sus carriles.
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

def funciones(cod):
    """[(nombre, primera línea, última, margen)]: las funciones sueltas y los métodos («Hucha.mete»). Las líneas, desde 1."""
    L = cod.split("\n"); F, tipo = [], ""
    for i, l in enumerate(L):
        if m := re.match(r"(?:struct|trait) (\w+)", l): tipo = m[1]
        elif l and not l[0].isspace(): tipo = ""
        if m := re.match(r"(\s*)def (\w+)(?:\[.*?\])?\(", l):
            a = len(m[1]); fin = next((k for k in range(i + 1, len(L)) if L[k].strip() and len(L[k]) - len(L[k].lstrip()) <= a), len(L))
            F.append((f"{tipo}.{m[2]}" if a else m[2], i + 1, fin, a))
    return F

def estructuras(cod):
    """{tipo propio: [(campo, tipo del campo)]}"""
    return {m[1]: re.findall(r"^    var (\w+): (\w+)", m[2], re.M) for m in re.finditer(r"^struct (\w+).*?:\n((?:    .*\n|\n)+)", cod + "\n", re.M)}

def dato(v, tipo):
    """Un campo, una clave o un valor suelto, como lo escribe el depurador."""
    return v[1:-1] if tipo == "String" else v == "True" if tipo == "Bool" else num(v)

def lee_variables(texto, cod="", marco=""):
    """De la salida de «frame variable -L» a {nombre: valor}. Las direcciones quedan en «_dir» (la variable) y «_monton» (los elementos de una lista)."""
    r, dirs, monton, fichas = {}, {}, {}, {}
    lineas, actual = [], None
    for l in texto.splitlines():                                    # -L pone la dirección delante de cada línea
        m = re.match(r"(0x[0-9a-f]+)?: (.*)$", l); d, l = (m[1], m[2]) if m else (None, l)
        if n := re.match(r"\(.+?\) (\w+) = ", l): actual = n[1]; dirs[actual] = d
        elif re.match(r"\s+\[0\] = ", l) and actual: monton.setdefault(actual, d)
        elif re.match(r"\s+(_hash|value) = ", l): fichas.setdefault(actual, []).append(d)       # dónde está cada pareja de un diccionario
        lineas.append(l)
    texto = "\n".join(lineas)
    suyos = estructuras(cod)
    for m in re.finditer(r"^\((.+)\) (\w+) = \{\n((?:  (?:\w+|\[\d+\]) = .*\n)+)\}", texto, re.M):   # un tipo propio, con sus campos
        t = m[1] if m[1] in suyos else (re.search(rf"<[\w-]+::(\w+)>\([^\n]*\b{m[2]}=", marco) or [0, ""])[1] if "struct<" in m[1] else ""
        if t not in suyos: continue
        v = [x.split(" = ", 1)[1] for x in m[3].splitlines()]
        r[m[2]] = {"clase": "objeto", "tipo": t, "campos": {n: {"tipo": q, "valor": dato(x, q)} for (n, q), x in zip(suyos[t], v)}}
    for m in re.finditer(r"^\(Optional\) (\w+) = \{\n.*?\[1\] = (\d+)", texto, re.M | re.S): r[m[1]] = {"clase": "opcional", "tipo": "Optional", "hay": m[2] == "1"}
    for m in re.finditer(r"^\(Dict\) (\w+) = \(size \d+\) \{(\}$|\n.*?^\})", texto, re.M | re.S):
        k, v = re.search(r"Dict\[(\w+), (\w+)\]", cod).groups()
        r[m[1]] = {"clase": "dicc", "tipo": f"Dict[{k}, {v}]", "pares": [[dato(a, k), dato(b, v)] for a, b in re.findall(r"key = (.*)\n\s+value = (.*)", m[2])],
                   "hash": re.findall(r"_hash = (\d+)", m[2]), "_fichas": fichas.get(m[1], [])}
    texto = re.sub(r"^\((?:Optional|Dict)\) [^\n]*(?:\{\}|\{\n.*?^\})$", "", texto, flags=re.M | re.S)
    texto = re.sub(r"= \{\n(.*?)\n\}", lambda m: "= (" + re.sub(r"\s*(?:\(\w+\) )?(\[\d+\] = [\w.+-]+)\n?", r"\1, ", m[1] + "\n") + ")", texto, flags=re.S)
    for l in texto.splitlines():
        m = re.match(r"\((.+)\) (\w+) = (.*)$", l)
        if not m or m[2] in r: continue
        tipo, n, v = m.groups()
        if "simd<" in tipo:
            vals = re.findall(r"\[\d+\] = ([^,)]+)", v); logico = "i1" in tipo or "bool" in tipo
            r[n] = {"clase": "simd", "tipo": "Bool" if logico else "Float64" if "f64" in tipo else "Int", "valores": [(x.strip() in ("true", "True", "1", "-1")) if logico else num(x) for x in vals]}
        elif tipo.startswith("List"):
            if "[" not in v: continue                            # todavía no se ha creado
            r[n] = {"clase": "lista", "tipo": "Int", "valores": [x[1:-1] if x[0] == '"' else num(x) for x in re.findall(r'"[^"]*"|-?[\d.]+(?:e[+-]?\d+)?', v[v.index("[") + 1:v.index("]")])]}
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
    decl, F = [], funciones(cod)
    for i, l in enumerate(L):
        if m := re.match(r"(\s*)def \w+(?:\[.*?\])?\((.*)\)", l): decl += [(a, i, len(m[1]) + 4) for a in re.findall(r"(\w+):", m[2]) + re.findall(r"\bself\b", m[2])]
        if not any(d <= i < h for _, d, h, _ in F): continue        # un campo de un struct no es una variable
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
            zona = set(range(c, next((h for _, e, h, _ in F if e <= c + 1 <= h), len(L))))   # hasta el final de su función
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
        con_struct = "struct " in cod                                # nacer y morir (__init__, __deinit__) se cuentan por lo que escriben
        F = [f for f in funciones(cod) if not re.search(r"__(de)?init__$", f[0])]
        ejec = [i for _, d_, h, _ in F for i in range(d_ + 1, h + 1) if L[i - 1].strip()]
        salida = pathlib.Path(t) / "salida"
        g = [f"plugin load {PAQ}/lib/libMojoLLDB.so"] + [f"breakpoint set --file {prog.name} --line {i}" for i in ejec] + [f"process launch -o {salida}"]
        varias = len(F) > 1
        dicc = re.findall(r"var (\w+): Dict\[", cod)
        for _ in range(140): g += ["frame variable -L"] + (["bt 5", "frame select 1", "frame variable -L", "frame select 2", "frame variable -L"] if varias else []) + [f"frame variable --raw --depth 3 {n}" for n in dicc] + [f"platform shell wc -l {salida}", "continue"]
        (pathlib.Path(t) / "g").write_text("\n".join(g) + "\nquit\n")
        s = orden(PAQ / "bin/mojo-lldb", "--batch", "-s", pathlib.Path(t) / "g", exe).stdout
    vista, pasos = ambitos(cod), []
    letras, ultimos = {}, set()                                     # los bloques de memoria se llaman A, B, C… por orden de aparición
    def ordena(vs, suyas={}, quien=""):
        """Cambia las direcciones por algo que se pueda leer: el bloque, la casilla, y si es la misma variable de quien ha llamado."""
        for n, x in vs.items():
            if (q := x.pop("_fichas", None)) and (b := re.search(r"_slots = (0x\w+)", trozo)):     # cada pareja va en una casilla de la tabla
                q = [int(z, 16) for z in q]; paso = q[1] - q[0] + 8
                x["casillas"] = [(z - int(b[1], 16)) // paso for z in q[::2]]; x["caben"] = int(re.search(r"_capacity = .*?\[0\] = (\d+)", trozo, re.S)[1])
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
        partes = trozo.split("(lldb) frame variable -L"); corta = lambda x: re.split(r"\(lldb\) ", x)[0]
        vs = lee_variables(corta(partes[1]), cod, trozo) if len(partes) > 1 else {}
        for n, x in vs.items():
            if x["clase"] == "lista": x["tipo"] = tipo_lista(n)
        pasos.append({"linea": li, "variables": a_la_vista(vs, vista[li]), "todo": vs})
        if con_struct: pasos[-1]["lineas"] = int(re.search(r"^\s*(\d+) \S*/salida", trozo, re.M)[1])
        if varias:                                                 # quién ha llamado a quién, con sus variables
            pila = [(f.replace("::", "."), int(l), re.sub(r"[\w-]+::", "", x)) for f, x, l in re.findall(rf"frame #\d+: \S+ [^\n]*?::((?:\w+::)?\w+)(?:<([^\n]*?)>)?\([^\n]*? at {re.escape(prog.name)}:(\d+)", trozo.split("(lldb) bt")[1].split("(lldb) frame select")[0])]
            assert len(pila) <= 3, "el trazador solo mira tres funciones encadenadas"
            pasos[-1]["pila"] = [{"funcion": f, "linea": l, **({"para": x} if x else {})} for f, l, x in pila]
            dentro = vs
            for q in range(1, len(pila)):
                w = lee_variables(corta(partes[q + 1]), cod, re.findall(rf"^\s*(?:\* )?frame #{q}: .*$", trozo, re.M)[0])
                for n, x in w.items():
                    if x["clase"] == "lista": x["tipo"] = tipo_lista(n)
                ordena(dentro, w, pila[q][0]); dentro = w
                pasos[-1]["pila"][q]["variables"] = a_la_vista(w, vista[pila[q][1]])
            ordena(dentro)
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
        if k and (not fijo(li - 1) or antes >= li - 1 and len(pasos[k].get("pila", "1")) <= len(pasos[k - 1].get("pila", "1"))) or not k and not fijo(li - 1): k += 1; continue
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
        if p.name[:2] in ("13", "15", "16", "17", "18", "20", "21", "22", "cu"): continue          # estos se miden, no se trazan: herramientas/medir.py
        d = traza(p); f = RAIZ / "datos/trazas" / (p.stem + ".json"); nuevo = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
        if "--comprobar" in sys.argv:
            ok = f.exists() and f.read_text() == nuevo; mal += not ok; print("bien" if ok else "DISTINTO", p.name)
        else: f.write_text(nuevo); print(p.name, len(d["pasos"]), "pasos", d["error"][:80])
    sys.exit(bool(mal))
