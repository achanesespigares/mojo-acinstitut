---
title: Variables y tipos
subtitle: ¿Qué cabe en esta caja?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Te mudas. Hay una caja para los zapatos, una para los libros y una funda larga para la guitarra.

Cada caja tiene su forma, y por eso sirve. Sabes cuánto ocupa antes de abrirla, sabes qué hay dentro sin mirar y puedes apilarlas sin dejar huecos.

A cambio, no puedes meter la guitarra en la caja de los zapatos. Puedes cambiar unos zapatos por otros, eso sí.

## La pregunta

En Python, una variable es una etiqueta: hoy la pegas a un número y mañana a un texto. En Mojo es una caja con su forma.

¿Quién decide la forma? ¿Y qué pasa cuando algo no cabe?

## La idea

| La mudanza | En Mojo |
|---|---|
| La caja | Una **variable** |
| La forma de la caja | Su **tipo** |
| Lo que ocupa | Sus **bytes** |
| Cambiar unos zapatos por otros | Darle otro valor del mismo tipo |
| Meter la guitarra | Un error, antes de empezar |

## Construcción

### 1 · Cada dato, con su tipo

:::{tip} Predice
En el programa no pone ningún tipo. ¿Cuántos tipos distintos crees que hay?
:::

```{literalinclude} ../programas/02-variables-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-1.json","titulo":"Cuatro cajas, cuatro tipos","etiqueta":"1 · Los tipos","idea":"Debajo de cada nombre, su tipo y los bytes que ocupa. Un cuadradito es un byte.",
"notas":{
"2":"17 no lleva decimales: Mojo decide que `edad` es un `Int`, un entero.",
"3":"1.72 sí lleva: `altura` es un `Float64`, un número con decimales.",
"4":"Entre comillas, un texto: `nombre` es un `String`.",
"5":"Una comparación solo puede dar dos cosas, `True` o `False`. Eso es un `Bool`, y le basta con un byte.",
"6":"Otro valor en la misma caja. `edad` pasa a valer {edad} y sigue siendo un `Int`.",
"7":"Escribe los cuatro."}}
```

Aquí está la respuesta a la grieta del capítulo anterior. Mojo mira el **primer valor** que le das a la variable, y de ahí saca el tipo.

Si prefieres decirlo tú, se pone detrás del nombre, con dos puntos:

```text
var altura: Float64 = 2
```

Aquí hace falta. Con `var altura = 2` saldría un `Int`, y luego no cabría un 1.72.

Los tipos de casi todos los días:

| Tipo | Para qué | Bytes |
|---|---|---:|
| `Int` | Contar | 8 |
| `Float64` | Medir | 8 |
| `Bool` | Sí o no | 1 |
| `String` | Textos | 24 |

El `String` ocupa 24 bytes aunque el texto sea larguísimo. ¿Dónde está el resto? Lo veremos en el capítulo 5.

### 2 · El tipo no cambia

```{literalinclude} ../programas/02-variables-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-2.json","titulo":"Una guitarra en la caja de los zapatos","etiqueta":"2 · No cabe","idea":"`edad` nació siendo un `Int`, y lo será hasta el final.",
"traduce":"`edad` es un `Int`, y `\"dieciocho\"` es un texto. No sé convertir uno en otro por mi cuenta."}
```

En Python esto funciona, y el problema aparece más tarde, cuando alguien intenta sumarle uno a la edad.

### 3 · Repartir siete caramelos

Siete caramelos para dos amigos.

:::{tip} Predice
En Python, `7 / 2` da 3.5. ¿Qué valdrá aquí `tocan`?
:::

```{literalinclude} ../programas/02-variables-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-3.json","titulo":"Dividir enteros","etiqueta":"3 · La división","idea":"Mira los tipos antes que los números.",
"notas":{
"2":"Siete caramelos, un `Int`.",
"3":"Dos amigos, otro `Int`.",
"4":"Un entero entre un entero da un entero: {tocan}. El medio caramelo se ha perdido.",
"5":"`%` da lo que sobra: {sobran}.",
"6":"Si quieres los decimales, convierte antes de dividir. Ahora sí: {exacto}.",
"7":"Escribe los tres."}}
```

Es la sorpresa más grande para quien viene de Python: **entero entre entero da entero**. Y Mojo no avisa, porque no es un error.

Para no liarte, dos costumbres:

- Si quieres el reparto entero, escribe `//`, como en Python. Se ve que lo haces queriendo.
- Si quieres decimales, convierte con `Float64(...)` **antes** de dividir. Después ya es tarde.

Y Mojo no convierte por su cuenta. Con `k` entero y `m` decimal, ni siquiera puedes multiplicar:

```text
error: invalid call to '__mul__': value passed to 'rhs' cannot be converted
from 'Float64' to 'Int'
```

Se arregla diciéndolo: `Float64(k) * m`. Al revés, si `m` vale 3.9, `Int(m)` corta los decimales, sin redondear: 3.

### 4 · Cuando la caja se llena

Hay enteros de varios tamaños. `Int8` ocupa un solo byte: ocho casillas de ceros y unos. Con eso caben los números del -128 al 127.

:::{tip} Predice
`x` vale 126. Le sumamos uno, y luego otro. ¿Qué escribe la última línea?
:::

```{literalinclude} ../programas/02-variables-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-4.json","titulo":"Uno más, y da la vuelta","etiqueta":"4 · Se desborda","idea":"Esta vez se ven las ocho casillas del byte. Sigue la primera por la izquierda.","bits":true,
"notas":{
"2":"126 en ocho casillas.",
"3":"Uno más: {x}. Están llenas todas menos la primera.",
"4":"Todo normal.",
"5":"Otro más, y todas se vacían menos la primera. Esa casilla cuenta como **menos 128**, así que ahora `x` vale {x}.",
"6":"Y nadie ha avisado."}}
```

Es como el cuentakilómetros de un coche viejo: después del 999 999 viene el 000 000. Se llama **desbordamiento**.

Con `Int` también pasa, pero la caja es enorme: llega hasta 9 223 372 036 854 775 807. Para contar cosas de este mundo, sobra.

¿Y para qué quiero una caja pequeña? Acuérdate de la tostadora del capítulo 14: en 64 bytes caben ocho números de 8 bytes o sesenta y cuatro de uno.

### 5 · Lo que no va a cambiar

Hay valores que son fijos. Si lo dices, Mojo lo vigila:

```text
comptime IVA = 21
```

Si después alguien escribe `IVA = 10`, el programa no compila:

```text
error: expression must be mutable in assignment
```

*Mutable* quiere decir que se puede cambiar. Guárdate la palabra: saldrá mucho.

::::{div}
:class: afondo
### 6 · 0,1 + 0,2

Prueba estas dos cosas:

```text
print(0.1 + 0.2)

var a = 0.1
var b = 0.2
print(a + b)
```

```text
0.3
0.30000000000000004
```

¿La misma suma, y dos resultados? Lo segundo ya lo conocerás de Python: en binario 0,1 no cabe exacto, igual que un tercio no cabe exacto en decimal.

Lo primero es cosa del compilador. Cuando ve dos números escritos en el programa, los suma él antes de empezar, con todos los decimales que haga falta, y mete en la caja el resultado ya hecho.

Por lo mismo, `print(7 / 2)` escribe 3.5, y con las variables del apartado 3 sale 3. Un número escrito a pelo todavía no tiene tipo. Lo tiene cuando entra en una variable.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| Una variable | `var edad = 17` | `edad = 17` | `let mut edad = 17;` |
| Darle un texto después | No compila | Funciona | No compila |
| 7 entre 2, con variables | 3 | 3.5 | 3 |
| Pasarse del máximo | Da la vuelta | No hay máximo | Se para, o da la vuelta con `--release` |
:::

## Conexiones

- Los enteros que dan la vuelta son **aritmética modular**: con ocho bits, las cuentas van módulo 256.
- Elegir bien el tamaño de cada número es media batalla cuando se busca velocidad (capítulos 14 y 17).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/tipos-de-datos","texto":"Los mismos tipos cuando la variable es una etiqueta y no una caja."},
{"libro":"c","ruta":"/capitulos/variables","texto":"Las cajas, con su dirección en la memoria."},
{"libro":"go","ruta":"/capitulos/numeros","texto":"Los números de cada tamaño, y qué pasa cuando no caben."}
]}
```

## La grieta

`var alta = altura > 1.7` ha guardado un `True`. Está muy bien, pero el programa no ha hecho nada con él: ha seguido por la línea siguiente, como siempre.

¿Cómo se le dice «si es que sí, ve por aquí; si no, por allí»?

## Ejercicios

1. **¿De qué tipo?** Di qué tipo saca Mojo de cada una: `var a = 3`, `var b = 3.0`, `var c = "3"`, `var d = 3 > 2`.

2. **Horas y minutos.** Una película dura 135 minutos. Escribe el programa que dice cuántas horas y cuántos minutos son.

3. **Encuentra el error.** Tres notas suman 20, y alguien calcula la media. ¿Qué escribe? ¿Cómo se arregla?

   ```text
   def main():
       var suma = 20
       var notas = 3
       var media = Float64(suma / notas)
       print(media)
   ```

4. **De Celsius a Fahrenheit.** La fórmula es F = C · 9 / 5 + 32. Con `var c = 26`, ¿qué diferencia hay entre `c * 9 // 5 + 32` y `Float64(c) * 9 / 5 + 32`?

5. **Sin signo.** `UInt8` ocupa un byte y no guarda negativos: va del 0 al 255. Si `u` vale 250 y le sumas 10, ¿cuánto queda?

::::{div}
:class: afondo
6. **Hacia abajo o hacia cero.** Con `var m = -7`, en Mojo `m // 2` da -4 y `m / 2` da -3. ¿Qué hace cada una? ¿Cuál de las dos cumple siempre `m == 2 * cociente + m % 2`, si `m % 2` vale 1?
::::

## Solucionario

1. `Int`, `Float64`, `String` y `Bool`. El 3 entre comillas es un texto: no se le puede sumar uno.
2. Con la división entera y el resto. Escribe `2 h 15 min`:

   ```text
   def main():
       var minutos = 135
       print(minutos // 60, "h", minutos % 60, "min")
   ```

3. Escribe **6.0**. Primero divide los enteros, que da 6, y después convierte el 6. Los decimales ya se habían perdido. Hay que convertir antes: `Float64(suma) / Float64(notas)`, que da 6.666666666666667.
4. La primera es toda de enteros: 26 · 9 = 234, entre 5 da 46, y salen **78**. La segunda lleva decimales y da **78.8**, que es lo correcto.
5. Queda **4**. Llega a 255 con cinco, el siguiente es 0, y faltan cuatro. O bien: 260 − 256 = 4.

::::{div}
:class: afondo
6. −7 entre 2 es −3,5. `//` baja al entero de debajo, −4. `/` quita los decimales y se queda en −3. La que cuadra con el resto es `//`: 2 · (−4) + 1 = −7. Con `/` saldría 2 · (−3) + 1 = −5.
::::
