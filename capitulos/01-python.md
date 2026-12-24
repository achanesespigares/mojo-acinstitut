---
title: De Python a Mojo
subtitle: ¿Y si te lo dieran ya traducido?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Te regalan una receta escrita en japonés, y tienes un amigo que sabe japonés.

Puedes llamarle y que te la vaya leyendo mientras cocinas: una frase, la haces; otra frase, la haces. Funciona. Pero si la receta dice «remueve cien veces», tu amigo te traduce «remueve» cien veces.

O puedes pedirle que la traduzca entera antes de empezar. Tardas un poco más en encender el fuego. Después cocinas sin parar.

Y hay otra ventaja: si a la receta le falta una página, te enteras antes de haber roto los huevos.

## La pregunta

Python trabaja de la primera manera: lee tu programa y lo va traduciendo mientras lo ejecuta.

¿Se puede escribir casi igual, y tenerlo traducido antes de empezar?

## La idea

| La receta | En el ordenador |
|---|---|
| Te la leen mientras cocinas | Python **interpreta** |
| Te la dan ya traducida | Mojo **compila** |
| Quien la traduce | El **compilador** |
| Falta una página | Un error, antes de empezar |

Mojo se escribe casi como Python. Lo que cambia es el momento en que se traduce.

## Construcción

### 1 · El primer programa

:::{tip} Predice
Si sabes Python, casi todo te suena. ¿Qué dos cosas no pondrías en Python?
:::

```{literalinclude} ../programas/01-python-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/01-python-1.json","titulo":"Hola, Vic","etiqueta":"1 · El primero","idea":"Mojo empieza siempre por `main`. Avanza y mira cómo aparecen los datos.",
"notas":{
"2":"Crea la variable `nombre` y guarda en ella {nombre}.",
"3":"Crea `nota` y guarda {nota}.",
"4":"`print` escribe como en Python: separa las cosas con un espacio.",
"5":"Escribe la segunda línea, y el programa termina."}}
```

Las dos novedades:

- **`def main():`**. En Python escribes las órdenes sueltas en el archivo. En Mojo van dentro de una función que se llama `main`, y por ahí empieza el programa.
- **`var`**. Al crear una variable hay que decirlo.

### 2 · Sin `var` no hay variable

¿Y si se te olvida?

```{literalinclude} ../programas/01-python-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/01-python-2.json","titulo":"Falta el var","etiqueta":"2 · Un error","idea":"Cuando un programa no compila, el visualizador señala el sitio y traduce el mensaje.",
"traduce":"Has usado `nota` sin crearla. Si quieres una variable nueva, pon `var` delante."}
```

Parece una manía, pero te cuida. En Python, si escribes `ntoa = 9` queriendo cambiar `nota`, se crea otra variable en silencio y el programa sigue con la nota vieja. Mojo te pregunta: «¿esta de dónde sale?».

Solo se pone `var` **la primera vez**. Para cambiar el valor después, `nota = 9` y ya está.

### 3 · Los errores, antes de empezar

Este programa tiene una errata en la última línea: pone `totl` en lugar de `total`.

:::{tip} Predice
¿Llegará a escribir «Sumando...»? Piénsalo para Python y para Mojo.
:::

```{literalinclude} ../programas/01-python-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/01-python-3.json","titulo":"Una errata en la última línea","etiqueta":"3 · Antes de empezar","idea":"El error está al final, pero el compilador lee el programa entero antes de ejecutar nada.",
"traduce":"No conozco `totl`. ¿Querías decir `total`?"}
```

Mojo no escribe nada. Python, con el mismo programa, sí:

```text
Sumando...
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

Aquí da igual. Pero imagina que antes de esa línea hay tres horas de cálculo. En Python pierdes las tres horas. En Mojo te enteras en un segundo.

### 4 · `run` y `build`

Hay dos maneras de usar el compilador:

| Orden | Qué hace |
|---|---|
| `mojo hola.mojo` | Traduce y ejecuta, todo seguido |
| `mojo build hola.mojo` | Traduce y te deja un archivo, `hola`, para ejecutarlo cuando quieras |

La primera va bien mientras escribes. La segunda, cuando el programa ya está: el archivo se ejecuta sin volver a traducir, con `./hola`.

### 5 · ¿Se nota?

Vamos a darle trabajo. Coge un número. Si es par, divídelo entre dos; si es impar, multiplícalo por tres y suma uno. Repite hasta llegar a 1. Con el 6 son ocho pasos: 6, 3, 10, 5, 16, 8, 4, 2, 1.

De los números menores que 300 000, ¿cuál da más pasos? El programa los prueba todos. La función que cuenta los pasos es casi igual en los dos lenguajes:

```python
def pasos(n):
    p = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 else n // 2
        p += 1
    return p
```

```text
def pasos(inicio: Int) -> Int:
    var n = inicio
    var p = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 == 1 else n // 2
        p += 1
    return p
```

Primero, en Python; después, en Mojo. Gana el 230 631, con 442 pasos, y los dos lo encuentran. Pero no a la vez:

| | Tarda |
|---|---:|
| Python | 1,60 s |
| Mojo, ya traducido | 0,09 s |
| Mojo, traduciendo antes | 0,71 s |

Medido con Python 3.13 y Mojo 1.3 en un Intel Xeon a 2,3 GHz. Es la mediana de varias veces.

Unas **18 veces** más rápido, con casi el mismo código. Y fíjate en la tercera fila: traducir también cuesta. Para un programa que tarda un instante y usas una vez, no compensa.

::::{div}
:class: afondo
### 6 · Por qué tanta diferencia

Cuando Python ve `3 * n + 1`, no sabe qué es `n`. Podría ser un entero, un decimal o una lista. Así que cada vez, en cada vuelta, mira qué es `n`, busca cómo se multiplica eso y guarda el resultado en un objeto nuevo.

El compilador de Mojo sabe desde el principio que `n` es un entero, porque lo pone: `inicio: Int`. Escribe una sola vez la multiplicación que toca, y el procesador la hace sin preguntar.

O sea que la velocidad no viene solo de traducir antes. Viene de **saber los tipos**. Y de eso va el capítulo siguiente.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | C |
|---|---|---|---|
| Cuándo se traduce | Antes | Mientras se ejecuta | Antes |
| Por dónde empieza | `def main():` | La primera línea | `int main(void)` |
| Crear una variable | `var nota = 8.5` | `nota = 8.5` | `double nota = 8.5;` |
| Una errata en un nombre | No compila | Falla al llegar ahí | No compila |
:::

## Conexiones

- La cuenta del apartado 5 es la **conjetura de Collatz**. Se cree que siempre se llega a 1, pero nadie lo ha demostrado.
- El bucle de Python se puede acelerar sin salir de Python: se escribe en Mojo solo la parte lenta. Lo haremos en el capítulo 19.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/como-funciona-python","texto":"El otro lado: qué hace Python por dentro mientras lee tu programa."},
{"libro":"c","ruta":"/capitulos/compilar","texto":"Compilar, paso a paso, en el lenguaje que lo hizo famoso."},
{"libro":"rust","ruta":"/capitulos/compilar","texto":"Otro compilador que lo lee todo antes de empezar, y con más preguntas."}
]}
```

## La grieta

He escrito `var nombre = "Vic"` y `var nota = 8.5`, y en ningún sitio he dicho qué era cada cosa. Pero acabo de contarte que la velocidad viene de saber los tipos.

Entonces, ¿cómo lo ha sabido?

## Ejercicios

1. **Pásalo a Mojo.** Este programa es de Python. ¿Qué hay que añadir?

   ```text
   precio = 20
   precio = precio + 5
   print("Son", precio, "euros")
   ```

2. **¿Quién escribe qué?** El programa del apartado 3 tiene la errata en la última línea. ¿Qué verías en la pantalla con Python y qué con Mojo?

3. **Encuentra los dos errores.**

   ```text
   def main():
       var puntos = 10
       puntso = 20
       Print(puntos)
   ```

4. **¿Compensa?** Traducir el programa del apartado 5 cuesta unos 0,6 s, y Mojo tarda 0,09 s cada vez que se usa. Python tarda 1,6 s. Si lo usas una sola vez, ¿quién acaba antes? ¿Y si lo usas diez veces?

5. **A mano.** Con la regla del apartado 5, ¿cuántos pasos hay desde el 7 hasta el 1?

## Solucionario

1. Hay que meterlo en `main` y poner `var` la primera vez. Solo la primera:

   ```text
   def main():
       var precio = 20
       precio = precio + 5
       print("Son", precio, "euros")
   ```

2. Con Python, «Sumando...» y después el error. Con Mojo, solo el error: no se ha ejecutado nada.
3. `puntso` no existe: es una errata de `puntos`, y Mojo cree que quieres crear otra variable. Y `Print` tampoco: las mayúsculas cuentan, es `print`.
4. Una vez: Mojo, con 0,71 s frente a 1,60. Diez veces: con Mojo son 0,6 s para traducir y diez veces 0,09, **1,5 s** en total. Con Python, **16 s**. Traducir se paga una sola vez.
5. **16 pasos**: 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1.
