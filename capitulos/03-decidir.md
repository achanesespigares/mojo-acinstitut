---
title: Decidir y repetir
subtitle: ¿Cuándo dejas de remover?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Haces una bechamel. La receta dice «remueve hasta que espese».

No pone cuántas vueltas, porque no lo sabe. Lo que te da es una **pregunta** para hacerte todo el rato: ¿ha espesado? Si es que no, otra vuelta. Si es que sí, apaga el fuego.

Otras veces sí te da el número: «añade tres cucharadas de harina, de una en una». Ahí no preguntas nada. Cuentas.

Y de vez en cuando hay un desvío: «si queda muy espesa, un chorrito de leche».

## La pregunta

Los programas que llevamos van en línea recta, de la primera línea a la última. ¿Cómo se escriben un desvío, un «hasta que» y un «tres veces»?

## La idea

| La receta | En Mojo |
|---|---|
| Si queda espesa, leche | `if`, `elif`, `else` |
| Remueve hasta que espese | `while` |
| Tres cucharadas, de una en una | `for` |
| La pregunta que te haces | Una **condición**: vale `True` o `False` |

Se escriben igual que en Python: dos puntos al final de la línea, y lo de dentro, cuatro espacios más a la derecha.

## Construcción

### 1 · Un desvío

Un 4,5 en el examen y un punto extra por el trabajo.

:::{tip} Predice
¿Qué líneas se saltará el programa?
:::

```{literalinclude} ../programas/03-decidir-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-decidir-1.json","titulo":"Solo se entra por una puerta","etiqueta":"1 · if","idea":"Fíjate en los números de línea: algunos no saldrán nunca.",
"notas":{
"2":"La nota del examen: {nota}.",
"3":"`+=` suma y guarda en la misma variable. Ahora hay un {nota}.",
"4":"¿Es {nota} mayor o igual que 9? No. Se salta el bloque de dentro.",
"6":"¿Y mayor o igual que 5? Sí. Entra.",
"7":"Escribe la palabra.",
"10":"Ya ha entrado por una puerta, así que las demás ni las mira. Sigue después de todo el bloque."}}
```

El orden importa. Se prueba de arriba abajo y se entra por **la primera** que da `True`. Con un 9,5 también es verdad que `nota >= 5`, pero nunca se llega a preguntar.

Para juntar condiciones están `and`, `or` y `not`. Y como en Python, puedes escribir `5 <= nota < 9`.

### 2 · Hasta que

Tienes 10 euros en una hucha y, cada semana, lo que hay se dobla. ¿Cuántas semanas hacen falta para llegar a 100?

No sabemos cuántas vueltas dará. Para eso está `while`: repite **mientras** la condición sea verdad.

:::{tip} Predice
¿Se parará justo en 100?
:::

```{literalinclude} ../programas/03-decidir-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-decidir-2.json","titulo":"La hucha que se dobla","etiqueta":"2 · while","idea":"La condición se mira antes de cada vuelta. Ni en medio ni después: antes.",
"notas":{
"2":"Empiezas con {hucha} euros.",
"3":"Todavía no ha pasado ninguna semana.",
"4":"¿Es {hucha} menor que 100? Sí: una vuelta más.",
"4fin":"¿Es {hucha} menor que 100? No. Se acabó el bucle.",
"5":"La hucha se dobla: {hucha}.",
"6":"Y ha pasado una semana más. Van {semanas}.",
"7":"Escribe el resultado."}}
```

Se pasa: termina con 160. Con `while` hay que contar siempre con eso.

Y con otra cosa. Algo de dentro tiene que **cambiar la condición**. Si se te olvida la línea que dobla la hucha, siempre será verdad que 10 es menor que 100, y el programa no acabará nunca. Se corta con Control + C.

### 3 · Un número de veces

¿Cuánto suman los números del 1 al 5?

```{literalinclude} ../programas/03-decidir-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-decidir-3.json","titulo":"Sumar del 1 al 5","etiqueta":"3 · for","idea":"`n` cambia sola en cada vuelta. `total` se acuerda de todo lo anterior.",
"notas":{
"2":"La suma empieza en cero.",
"3":["Primera vuelta: `n` vale {n}.","Siguiente vuelta: `n` vale {n}."],
"3fin":"Después del 5 no hay más números. El 6 no entra.",
"4":"Se añade a lo que había: {total}.",
"5":"Escribe el total."}}
```

`range(1, 6)` da el 1, el 2, el 3, el 4 y el 5. El último **no entra**, igual que en Python. Con un solo número, `range(5)`, empieza en cero: 0, 1, 2, 3 y 4.

Hay una diferencia pequeña con Python. Allí, al acabar el bucle, `n` sigue viva y vale 5. En Mojo, `n` es del bucle y desaparece con él.

### 4 · Una lista, y saltarse algunos

La media de las notas, pero solo de las aprobadas.

:::{tip} Predice
Las notas son 7, 3, 9 y 8. ¿Cuántas veces se ejecutará la línea `suma += nota`?
:::

```{literalinclude} ../programas/03-decidir-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-decidir-4.json","titulo":"La media de las aprobadas","etiqueta":"4 · Recorrer","idea":"El `for` recorre la lista sin que tengas que contar posiciones.",
"notas":{
"2":"Una lista de cuatro decimales.",
"3":"La suma empieza en {suma}. Con decimales, porque las notas los llevan.",
"4":"Y el contador, en cero.",
"5":["Coge la primera nota: {nota}.","Coge la siguiente: {nota}."],
"5fin":"No quedan notas.",
"6":["¿Es {nota} menor que 5? No. Sigue por debajo.","¿Es {nota} menor que 5? Sí. Entra.","¿Es {nota} menor que 5? No. Sigue por debajo."],
"7":"`continue`: deja esta vuelta aquí y pasa a la siguiente nota. El 3 no suma ni cuenta.",
"8":"Se añade a la suma: {suma}.",
"9":"Y se cuenta: {aprobadas}.",
"10":"24.0 entre 3. Hay que pasar el 3 a decimal, como vimos en el capítulo 2."}}
```

Dos órdenes para salirse del camino:

- **`continue`** abandona esta vuelta y va a por la siguiente.
- **`break`** abandona el bucle entero.

::::{div}
:class: afondo
### 5 · Salir por en medio

A veces la pregunta no va ni al principio ni al final, sino en medio de la vuelta. Entonces se escribe un bucle sin fin, `while True`, y se sale con `break`.

El ejemplo tiene unos 2300 años: el **algoritmo de Euclides**, que busca el número más grande que divide a otros dos. Divide el mayor entre el menor. Si sobra algo, repite con el menor y con lo que sobra. Si no sobra nada, ya lo tienes.

```{literalinclude} ../programas/03-decidir-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-decidir-5.json","titulo":"El algoritmo de Euclides","etiqueta":"5 · break","idea":"48 baldosas por un lado y 18 por otro. ¿Cuál es el cuadrado más grande que cabe justo en los dos?",
"notas":{
"2":"El mayor, {a}.",
"3":"El menor, {b}.",
"4":"`while True` no pregunta nada: entra siempre.",
"5":"Lo que sobra al dividir {a} entre {b}: {resto}.",
"6":["¿Sobra cero? No, sobran {resto}. Hay que seguir.","¿Sobra cero? No, sobran {resto}. Otra vuelta.","¿Sobra cero? Sí. `break` saca al programa del bucle."],
"8":"El menor pasa a ser el mayor: {a}.",
"9":"Y lo que sobraba, el menor: {b}.",
"10":"El último divisor es la respuesta."}}
```

Aquí se ve otra cosa: `resto` se ha creado con `var` **dentro** del bucle. Fuera de él no existe. Una variable vive en su bloque, y en cada vuelta nace otra vez.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | C |
|---|---|---|---|
| Otra condición | `elif` | `elif` | `else if` |
| Del 1 al 5 | `for n in range(1, 6):` | `for n in range(1, 6):` | `for (int n = 1; n <= 5; n++)` |
| Qué forma el bloque | El margen | El margen | Las llaves |
| `n` después del bucle | No existe | Vale 5 | No existe |
:::

## Conexiones

- La suma del apartado 3 es 5 · 6 / 2. Gauss lo hacía sin bucle.
- El bucle que recorre una lista y va sumando es el mismo que en el capítulo 14 se hace de cuatro en cuatro.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/bucles","texto":"Los mismos bucles, desde cero y más despacio."},
{"libro":"haskell","ruta":"/capitulos/recursion","texto":"Un lenguaje sin bucles. ¿Cómo repite?"},
{"libro":"rust","ruta":"/capitulos/decidir","texto":"Decidir cuando un `if` también puede dar un valor."}
]}
```

## La grieta

He calculado la media de las aprobadas de una clase. Mañana me piden la de otra. Y pasado, la de otras seis.

Puedo copiar esas nueve líneas ocho veces. Y el día que encuentre un error, tendré que arreglarlo ocho veces, si me acuerdo de todas. ¿No se le puede poner nombre a un trozo de programa?

## Ejercicios

1. **¿Qué escribe?** Sin ejecutarlo.

   ```text
   def main():
       for n in range(3):
           print(n * n)
   ```

2. **El orden importa.** Este programa siempre dice «Aprobado», hasta con un 10. ¿Por qué? Arréglalo.

   ```text
   if nota >= 5:
       print("Aprobado")
   elif nota >= 9:
       print("Sobresaliente")
   ```

3. **La suma de las cifras.** Completa los dos huecos para que sume las cifras de 2026. Pista: `n % 10` es la última cifra.

   ```text
   def main():
       var n = 2026
       var suma = 0
       while ______:
           suma += n % 10
           n = ______
       print(suma)
   ```

4. **Fizz Buzz.** Escribe los números del 1 al 15, pero pon «Fizz» en los múltiplos de 3, «Buzz» en los de 5 y «FizzBuzz» en los que lo son de los dos. ¿Qué hay que preguntar primero?

5. **No acaba nunca.** ¿Qué le falta a este bucle?

   ```text
   var intentos = 0
   while intentos < 3:
       print("Otra vez")
   ```

::::{div}
:class: afondo
6. **21 factorial.** Multiplica del 1 al 20 con un bucle: sale 2 432 902 008 176 640 000. Multiplica también por 21 y sale -4 249 290 049 419 214 848. ¿Qué ha pasado?
::::

## Solucionario

1. 0, 1 y 4, uno por línea. `range(3)` empieza en 0 y no llega al 3.
2. Un 10 también cumple `nota >= 5`, y se entra por la primera puerta que se abre. Hay que preguntar antes por el 9 y dejar el 5 para el `elif`.
3. `n > 0` y `n // 10`, que quita la última cifra. El resultado es **10**.
4. Primero, los que son múltiplos de los dos. Si preguntas antes por el 3, el 15 se queda en «Fizz»:

   ```text
   def main():
       for n in range(1, 16):
           if n % 15 == 0:
               print("FizzBuzz")
           elif n % 3 == 0:
               print("Fizz")
           elif n % 5 == 0:
               print("Buzz")
           else:
               print(n)
   ```

5. Nada de dentro cambia `intentos`, así que siempre vale 0. Falta `intentos += 1`.

::::{div}
:class: afondo
6. Se ha desbordado, como el `Int8` del capítulo 2. El resultado de verdad, 51 090 942 171 709 440 000, es más grande que el mayor `Int`. Mojo no avisa. En Python sí saldría bien, porque allí los enteros crecen lo que haga falta.
::::
