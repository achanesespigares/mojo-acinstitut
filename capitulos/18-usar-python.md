---
title: Python desde Mojo
subtitle: ¿Y si le preguntas a quien ya lo sabe?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Trabajas en una oficina en Barcelona. Al otro lado de la frontera hay otra oficina enorme, con especialistas en todo: gráficos, estadística, mapas.

Puedes llamar y pedirles algo. Ellos lo hacen allí, en su idioma, y te dan un **resguardo**. Con el resguardo puedes pedir más cosas sobre ese trabajo.

Pero si quieres el número en tu mesa, hay que traerlo y **traducirlo**.

## La pregunta

Python tiene bibliotecas para casi todo, y años de trabajo detrás. No las vamos a reescribir.

¿Cómo se usan desde Mojo? ¿Y qué se pierde por el camino?

## La idea

| Las dos oficinas | En Mojo |
|---|---|
| Llamar a la otra oficina | `Python.import_module("…")` |
| El resguardo | Un `PythonObject` |
| Traer el número y traducirlo | `Float64(py=m)` |
| «Eso no lo podemos hacer» | Un error, y por eso `raises` |

No es una imitación de Python. Es **el Python que tienes instalado**, funcionando al lado.

## Construcción

### 1 · Un resguardo y un número

`statistics` es una biblioteca que viene con Python. Vamos a pedirle una media.

:::{tip} Predice
`m` y `media` valen 6,25 las dos. ¿Son lo mismo?
:::

```{literalinclude} ../programas/18-python-1.mojo
:language: text
```

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/18-frontera.json","tipo":"frontera","titulo":"A cada lado de la frontera","etiqueta":"1 · PythonObject","idea":"A la izquierda, lo que tiene Mojo. A la derecha, lo que vive en Python.",
"notas":[
"Se pone en marcha Python y carga `statistics`. Mojo se queda con un resguardo.",
"La lista se crea **allí**. Dentro están los cuatro números, y aquí solo hay una flecha.",
"La media la calcula Python. El 6,25 está en su lado, y `m` es otro resguardo.",
"Ahora sí: se trae el valor y se convierte. `media` es un `Float64` de Mojo, sin flecha. Python ya no tiene nada que ver.",
"La cuenta la hace Mojo, con un número suyo."]}
```

`m` es un resguardo y `media` es un número. Parecen lo mismo al escribirlos, pero para Mojo son dos tipos distintos.

Fíjate en que los tres primeros tienen **el mismo tipo**, aunque uno sea un módulo, otro una lista y otro un decimal. Mojo no sabe qué hay al otro lado. Solo que es algo de Python.

### 2 · Lo que Mojo deja de comprobar

En el capítulo 2, una variable no podía cambiar de tipo. Con un resguardo, sí:

```text
var x: PythonObject = 7
x = "siete"
```

Compila. Son las reglas de Python: el tipo va con el valor, no con la variable.

Eso tiene un precio. Si te equivocas en un nombre, el compilador no se entera:

```text
print(estad.media(notas))
```

```text
Unhandled exception caught during execution: module 'statistics' has no attribute 'media'
```

La función se llama `mean`. En Mojo puro, el fallo habría salido antes de empezar. Aquí sale **al llegar a esa línea**.

Por eso `main` lleva `raises`: todo lo que cruza la frontera puede fallar. Y se puede recoger:

```{literalinclude} ../programas/18-python-2.mojo
:language: text
```

```text
Python se queja: mean requires at least one data point
Y aquí seguimos.
```

El mensaje es de Python, tal cual.

### 3 · Lo que cuesta cruzar

:::{tip} Predice
Hacemos un millón de raíces cuadradas. Primero, pidiéndoselas a Python una a una. Después, con la raíz de Mojo. ¿Cuántas veces más tardará la primera?
:::

| Un millón de raíces | Tarda |
|---|---:|
| Pidiéndolas a Python, una a una | 172 ms |
| Con `sqrt` de Mojo | 1,6 ms |

**Más de cien veces.** Y Python no es lento haciendo una raíz. Lo que cuesta es el viaje: preparar el resguardo, llamar, esperar, traer y traducir. Un millón de veces.

Así que la regla es la de cualquier viaje: **pocos, y con la maleta llena**. En lugar de pedir un millón de raíces, pide una cosa grande.

::::{div}
:class: afondo
### 4 · Mirar por la ventana

NumPy guarda sus números como Mojo: seguidos, en la memoria. ¿Hace falta traerlos? No. Se puede mirar directamente donde están:

```text
from std.python.numpy import from_numpy_array

var np = Python.import_module("numpy")
var v = np.arange(1_000_000, dtype="float64")
var vista = from_numpy_array[.float64](v)
```

`vista` no es una copia. Es una ventana a los datos de NumPy, y se recorre como una lista de Mojo.

| Sumar un millón de números de NumPy | Tarda |
|---|---:|
| Trayéndolos uno a uno | 34 ms |
| Por la ventana | 1,2 ms |
| Que los sume NumPy, con `v.sum()` | 0,6 ms |

La última es la mejor. Si la biblioteca ya hace lo que quieres, **déjala trabajar**. La ventana es para lo que no sabe hacer.

Dos condiciones: el tipo tiene que coincidir (`.float64` con `"float64"`), y `v` tiene que seguir vivo mientras miras.
::::

Medido con Mojo 1.3, Python 3.13 y NumPy 2.5 en un Intel Xeon a 2,3 GHz.

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Julia | R |
|---|---|---|---|
| Cargar un módulo de Python | `Python.import_module("math")` | `pyimport("math")` | `import("math")` |
| De dónde sale | Viene con Mojo | El paquete PythonCall | El paquete reticulate |
| Traer un número | `Float64(py=x)` | `pyconvert(Float64, x)` | `py_to_r(x)` |
:::

## Conexiones

- Un `PythonObject` ocupa 8 bytes: es una flecha, como las del [capítulo 5](05-copias.md).
- `raises`, `try` y `except` se escriben igual que en Python.
- Por la ventana se ven números seguidos en la memoria. Vale todo lo del [capítulo 17](17-cerca.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/como-funciona-python","texto":"Qué hace Python por dentro cuando le pides una suma."},
{"libro":"sql","ruta":"/capitulos/python-r","texto":"Otra frontera: hablar con una base de datos desde Python."},
{"libro":"rust","ruta":"/capitulos/frontera","texto":"Rust y C, cada uno a un lado."}
]}
```

## La grieta

Hemos llamado a Python desde Mojo. Pero piensa en cómo es la vida real: ya tienes un programa en Python, funciona, y solo hay **una función** que tarda demasiado.

No quieres cambiar de lenguaje. Quieres cambiar esa función.

## Ejercicios

1. **¿Resguardo o número?** Di el tipo de cada variable.

   ```text
   var math = Python.import_module("math")
   var a = math.pi
   var b = Float64(py=a)
   var c = a * 2
   var d = b * 2
   ```

2. **¿Cuándo falla?** Para cada línea, di si el error sale al compilar o al ejecutar.
   - `var n: Int = math.pi`
   - `print(math.raiz(4))`

3. **La fecha.** Escribe un programa que le pida a Python el día de hoy. Pista: en Python sería `import datetime` y `datetime.date.today()`.

4. **Demasiados viajes.** Este bucle hace mil viajes. ¿Cómo lo harías con uno?

   ```text
   var estad = Python.import_module("statistics")
   var bi = Python.import_module("builtins")
   var total = PythonObject(0)
   for x in notas:
       total = bi.sum(Python.list(total, x))
   ```

5. **Con red.** Escribe un programa que intente cargar `numpy` y, si no está instalado, lo diga con una frase amable en lugar de romperse.

::::{div}
:class: afondo
6. **El precio del viaje.** Con los tiempos del apartado 3, ¿cuánto cuesta una raíz pedida a Python? ¿Y una de Mojo? Si cada llamada a Python hiciera 1 ms de trabajo de verdad, ¿importaría el viaje?
::::

## Solucionario

1. `math`, `a` y `c` son `PythonObject`. Operar con un resguardo da otro resguardo. `b` y `d` son `Float64`.
2. La primera, al **compilar**: Mojo sabe que un `PythonObject` no es un `Int`. La segunda, al **ejecutar**: hasta que no pregunta, no sabe que `raiz` no existe.
3. Por ejemplo:

   ```text
   from std.python import Python

   def main() raises:
       var fechas = Python.import_module("datetime")
       print(fechas.date.today())
   ```

4. Con `bi.sum(notas)`: un solo viaje, y Python recorre la lista en su casa.
5. Por ejemplo:

   ```text
   from std.python import Python

   def main():
       try:
           var np = Python.import_module("numpy")
           print("NumPy", np.__version__)
       except:
           print("Falta NumPy. Se instala con: pip install numpy")
   ```

   Aquí `main` no necesita `raises`, porque todo lo que puede fallar está dentro del `try`.

::::{div}
:class: afondo
6. 172 ms entre un millón son **172 ns** por raíz. En Mojo, **1,6 ns**. Con 1 ms de trabajo por llamada, el viaje sería menos del 0,02 %. No importaría nada.
::::
