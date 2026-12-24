---
title: Tus propios tipos
subtitle: ¿Qué pone en tu ficha?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

En la biblioteca hay un cajón de fichas. En cada una pone lo mismo: nombre, teléfono, libros que tienes.

La ficha **en blanco** es una sola, y alguien decidió un día qué casillas llevaba. Las rellenas son miles.

¿Y si no hubiera fichas? Habría una lista de nombres, otra de teléfonos y otra de libros. El teléfono de Ana sería el séptimo de la segunda lista, y bastaría con borrar un nombre para que todos los teléfonos fueran de otro.

## La pregunta

Los números, los textos y las listas venían hechos. ¿Cómo se hace una ficha propia, con las casillas que tú quieras?

## La idea

| La biblioteca | En Mojo |
|---|---|
| La ficha en blanco | Un **`struct`** |
| Las casillas | Sus **campos**, cada uno con su tipo |
| Una ficha rellena | Un **valor** de ese tipo |
| Lo que sabe hacer | Sus **métodos** |

## Construcción

### 1 · La ficha en blanco

:::{tip} Predice
Le subimos la nota a Ana. ¿Se moverá algo en la ficha de Leo?
:::

```{literalinclude} ../programas/09-tipos-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-tipos-1.json","titulo":"Dos fichas","etiqueta":"1 · Campos","idea":"`Alumno` es ya un tipo, como `Int` o `String`. Ocupa lo que ocupan sus campos: 24 del texto y 8 de la nota.",
"notas":{
"8":"La ficha de Ana, con sus dos casillas rellenas.",
"9":"La de Leo. Es otra, aunque tenga las mismas casillas.",
"10":"Con un punto se llega a una casilla: `a.nota`. Solo cambia esa.",
"11":"Escribe la de Ana.",
"12":"Y la de Leo, que está como estaba."}}
```

Dos cosas de la parte de arriba:

- Cada campo lleva `var` y su tipo. Aquí el tipo no se puede callar: todavía no hay ningún valor del que sacarlo.
- **`@fieldwise_init`** quiere decir «para rellenarla, dame los campos en orden». Sin esa línea habría que explicar cómo se rellena una ficha. Es lo que viene ahora.

Las casillas son las que son. Si escribes `a.color = "rojo"`, no compila, porque nadie ha puesto esa casilla. En Python se crearía en ese momento, solo en la ficha de Ana.

### 2 · Fichas que saben hacer cosas

Una hucha guarda cuánto hay y cuántas veces se ha metido dinero. Y sabe hacer dos cosas: aceptar monedas y decirte la media.

```{literalinclude} ../programas/09-tipos-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-tipos-2.json","titulo":"Una hucha","etiqueta":"2 · Métodos","idea":"`self` es la propia hucha, vista desde dentro. Fíjate en si es prestada para mirar o para cambiar.",
"notas":{
"18":"Nace una hucha vacía. De eso se encarga `__init__`.",
"19":"`h.mete(10)`: se llama a `mete`, y `self` es `h`. La misma, no una copia.",
"10":["Entran 10 euros.","Entran 5 más."],
"11":["Y se apunta que ha sido una vez. Como `self` es `h`, el cambio se ve fuera.","Van dos veces."],
"20":"Otra moneda.",
"21":"Ahora se pide la media. Esta vez, `self` es solo para mirar.",
"14":"15 entre 2, con decimales: {m}.",
"22":"Escribe lo que hay y la media."}}
```

Una función que vive dentro de un `struct` se llama **método**. Lo primero que recibe es siempre `self`, y las puertas son las del capítulo 6 y el 7:

| En la puerta | Quiere decir |
|---|---|
| `self` | Solo mira la ficha |
| `mut self` | La puede cambiar |
| `out self` | La está haciendo ahora: solo en `__init__` |

`__init__` tiene que rellenar **todas** las casillas. Si se deja una, el compilador lo dice:

```text
error: 'self.veces' is uninitialized at the implicit return from this function
```

### 3 · Se te olvida el `mut`

```{literalinclude} ../programas/09-tipos-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-tipos-3.json","titulo":"Una hucha de cristal","etiqueta":"3 · Un error","idea":"`mete` quiere cambiar la hucha, pero en la puerta no lo dice.",
"traduce":"`self.euros` no se puede cambiar aquí. Si quieres cambiarlo, pon `mut self`."}
```

La ventaja la notas al leer. Con ver las primeras líneas de los métodos ya sabes cuáles cambian la ficha y cuáles no.

### 4 · Enseñarle a sumar

¿Se pueden sumar dos fracciones con un `+`? Mojo no sabe qué es una fracción. Pero se lo puedes contar: cuando ve `a + b`, busca en `a` un método que se llame **`__add__`**.

```{literalinclude} ../programas/09-tipos-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-tipos-4.json","titulo":"Un medio más un tercio","etiqueta":"4 · Operadores","idea":"`a + b` es una llamada con otra ropa. `self` es la de la izquierda.",
"notas":{
"13":"Un medio.",
"14":"Un tercio.",
"15":"Al ver el `+`, llama a `__add__`: `self` es `a` y `otra` es `b`.",
"7":"Se multiplica en cruz y se suma: {n}.",
"8":"El denominador nuevo: {d}.",
"9":"Con los dos números hace una fracción nueva y la devuelve: cinco sextos.",
"16":"Escribe 5 y 6."}}
```

Hay un nombre así para cada operación: `__eq__` para `==`, `__lt__` para `<`, `__mul__` para `*`. Son los mismos que en Python.

### 5 · Qué se puede hacer con tu ficha

De fábrica, un tipo tuyo es muy cauto: ni se copia ni se escribe en la pantalla. Lo que quieras permitir se pone **entre paréntesis**, al lado del nombre:

| Entre paréntesis | Permite |
|---|---|
| `Writable` | Escribirla con `print` |
| `Copyable` | Copiarla con `.copy()` |
| `ImplicitlyCopyable` | Copiarla sin pedirlo, como los números |

Con `struct Alumno(Writable, Copyable):`, `print(a)` escribe `Alumno(nombre=Ana, nota=7.5)`, y `a.copy()` te da otra ficha igual.

Esas palabras se llaman *traits*, y son el capítulo 11.

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| La ficha | `struct Alumno:` | `class Alumno:` | `struct Alumno { … }` |
| Los campos | Fijos, con tipo | Se pueden añadir sobre la marcha | Fijos, con tipo |
| La propia ficha | `self` | `self` | `self` |
| Un método que cambia | `mut self` | No se dice | `&mut self` |
| `a + b` | `__add__` | `__add__` | `impl Add` |
:::

## Conexiones

- La `Lampara` del capítulo 8 era esto: un `struct` con un campo, un `__init__` y un `__deinit__`.
- Una fracción, un número complejo, un vector o una matriz son fichas con operaciones. Los complejos los haremos en el proyecto del capítulo 22.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/clases","texto":"Las clases, donde la ficha puede crecer sobre la marcha."},
{"libro":"rust","ruta":"/capitulos/struct","texto":"El mismo `struct`, con las mismas puertas."},
{"libro":"cpp","ruta":"/capitulos/operadores","texto":"Enseñar a sumar, y hasta dónde conviene."}
]}
```

## La grieta

Ya puedo hacer la ficha de un alumno. Pero en clase hay treinta, y cada día falta alguno.

¿Dónde los guardo? ¿Y cómo encuentro a Leo sin mirar los treinta?

## Ejercicios

1. **Haz la ficha.** Escribe un `struct Libro` con título, páginas y si está prestado o no. Crea uno.

2. **¿Con `mut` o sin él?** Di qué puerta llevaría `self` en cada método de `Libro`.
   - `es_largo`, que dice si tiene más de 500 páginas.
   - `presta`, que lo marca como prestado.

3. **Encuentra el error.**

   ```text
   struct Punto:
       var x: Int
       var y: Int

       def __init__(out self, x: Int):
           self.x = x
   ```

4. **Multiplicar fracciones.** Escribe el método `__mul__` de `Fraccion`. Es más corto que el de sumar.

5. **¿Son iguales?** ¿Por qué 1/2 y 2/4 no son iguales si se comparan casilla a casilla? Escribe `__eq__` para que lo sean.

::::{div}
:class: afondo
6. **Ordenar fichas.** Con `struct Alumno(Copyable, Comparable):`, `sort` sabe ordenar una lista de alumnos si le cuentas qué quiere decir «menor». Escribe `__lt__` y `__eq__` para ordenarlos por nota.
::::

## Solucionario

1. Con `@fieldwise_init` no hace falta escribir el `__init__`:

   ```text
   @fieldwise_init
   struct Libro:
       var titulo: String
       var paginas: Int
       var prestado: Bool


   def main():
       var q = Libro("Don Quijote", 1250, False)
       print(q.titulo, q.paginas)
   ```

2. `es_largo`, solo `self`: mira. `presta`, `mut self`: cambia una casilla.
3. Falta rellenar `y`. O se pide también, o se le da un valor: `self.y = 0`.
4. Se multiplica arriba con arriba y abajo con abajo:

   ```text
   def __mul__(self, otra: Fraccion) -> Fraccion:
       return Fraccion(self.arriba * otra.arriba, self.abajo * otra.abajo)
   ```

5. Porque 1 no es 2 y 2 no es 4. Pero 1 · 4 = 2 · 2. Se multiplica en cruz:

   ```text
   def __eq__(self, otra: Fraccion) -> Bool:
       return self.arriba * otra.abajo == otra.arriba * self.abajo
   ```

::::{div}
:class: afondo
6. Los dos métodos van dentro del `struct`:

   ```text
   def __lt__(self, otro: Alumno) -> Bool:
       return self.nota < otro.nota

   def __eq__(self, otro: Alumno) -> Bool:
       return self.nota == otro.nota
   ```

   Con eso, `sort(clase)` pone primero la nota más baja.
::::
