---
title: "Varios números a la vez: SIMD"
subtitle: ¿Cuántas tostadas haces de una vez?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Tienes una tostadora de cuatro ranuras. Metes cuatro rebanadas, bajas la palanca y, a los dos minutos, tienes cuatro tostadas.

Con una sola rebanada también habrías esperado dos minutos. Así que, para hacer ocho tostadas, no bajas la palanca ocho veces: la bajas **dos**.

Eso sí, la palanca es una. Las cuatro rebanadas hacen lo mismo y al mismo tiempo. Y si tienes diez, en la última tanda quedan ranuras vacías.

## La pregunta

Hasta ahora, nuestros bucles han hecho las tostadas de una en una: cogen un número, lo multiplican, lo suman y van a por el siguiente.

Pero el procesador de tu ordenador tiene ranuras para varios números. ¿Cómo se le pide que baje la palanca con todas llenas?

## La idea

| La tostadora | En Mojo |
|---|---|
| Cuatro ranuras | `SIMD[DType.float64, 4]`: un solo valor con cuatro **carriles** |
| Una palanca para todas | Una operación, `a * b`, para los cuatro carriles |
| Las rebanadas que no llenan una tanda | Un segundo bucle, de una en una |
| Quedarte solo con las que están hechas | Una **máscara** y `select` |

SIMD son las siglas de *single instruction, multiple data*: una instrucción, varios datos. Está en casi todos los procesadores desde hace años. Lo especial de Mojo es que lo tienes a mano, como un tipo más.

## Construcción

### 1 · Un valor con cuatro carriles

Al crear el valor se dicen dos cosas: de qué tipo son los números y cuántos hay.

:::{tip} Predice
`a` vale 1, 2, 3 y 4. ¿Qué habrá en cada carril de `a * a`? ¿Cuántas multiplicaciones ves escritas en el programa?
:::

```{literalinclude} ../programas/14-simd-1.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-1.json","titulo":"Una operación, cuatro resultados","etiqueta":"1 · Carriles","idea":"Cada columna es un carril. Las cuentas van hacia abajo, por columnas, sin mezclarse. Solo `reduce_add` los junta.",
"notas":{
"2":"Un solo valor, `a`, con cuatro números dentro: {a}. Cada uno tiene su carril.",
"3":"Una sola multiplicación escrita, y cuatro hechas: cada carril, por sí mismo. Salen {b}.",
"4":"El 10 es un número suelto. Mojo lo copia en los cuatro carriles y suma: {c}.",
"5":"`reduce_add` es la excepción: suma los carriles entre sí y deja un solo número, {total}.",
"6":"Escribe `total`."}}
```

Dos reglas, y ya sabes casi todo:

- Las operaciones de siempre (`+`, `-`, `*`, `/`) van **carril a carril**. Lo que pasa en el carril 0 no se entera de lo que pasa en el carril 1.
- Para juntar los carriles hay que pedirlo, con `reduce_add`, `reduce_max` y su familia.

El ancho forma parte del tipo. Cuatro carriles y ocho carriles son dos tipos distintos, y no se pueden sumar. Mojo lo dice antes de ejecutar nada:

```text
error: invalid call to '__add__': value passed to 'rhs' cannot be converted
from 'SIMD[.float64, 8]' to 'SIMD[.float64, 4]'
```

Además, el ancho tiene que ser una potencia de dos: 1, 2, 4, 8, 16… Con tres carriles, no compila.

Y una sorpresa: llevas todo el libro usando SIMD. `Float64` es el nombre corto de `SIMD[DType.float64, 1]`, una tostadora de una ranura.

### 2 · Una lista, de cuatro en cuatro

Vamos con un encargo de verdad: sumar los cuadrados de una lista de ocho números. Primero, como siempre:

```{literalinclude} ../programas/14-simd-2.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-2.json","titulo":"De uno en uno","etiqueta":"2 · Un carril","idea":"Fíjate en el contador de vueltas, arriba a la derecha. Después lo compararemos.","enCarril":["x","suma"],
"notas":{
"2":"Ocho números en una lista.",
"3":"La suma empieza en {suma}.",
"4":["Empieza el bucle. `i` vale {i}.","Otra vuelta. `i` vale {i}."],"4fin":"Se acabaron los números. Han hecho falta ocho vueltas.",
"5":"Lee un número: {x}.",
"6":"Lo multiplica por sí mismo y lo añade. La suma va por {suma}.",
"7":"Escribe el resultado."}}
```

Ahora, con la tostadora llena. Hacen falta tres cambios: leer cuatro números de golpe, llevar **cuatro sumas**, una por carril, y juntarlas al final.

:::{tip} Predice
Con ocho números y cuatro carriles, ¿cuántas vueltas dará el bucle? Al terminar, ¿qué habrá en el carril 0 de `sumas`?
:::

```{literalinclude} ../programas/14-simd-3.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-3.json","titulo":"De cuatro en cuatro","etiqueta":"3 · Cuatro carriles","idea":"En vino, los números de la lista que se acaban de leer. Cada uno cae siempre en su carril.",
"notas":{
"2":"La misma lista.",
"3":"`p` guarda dónde empieza la lista en la memoria. Hace falta para leer varios números de golpe.",
"4":"Cuatro sumas, una por carril, todas a cero.",
"5":["Empieza el bucle. `i` vale {i}.","`i` salta de cuatro en cuatro. Ahora vale {i}."],"5fin":"Ya no quedan números. Han bastado dos vueltas.",
"6":"Una sola lectura trae cuatro números: {x}.",
"7":["Cada carril multiplica su número por sí mismo y lo añade a su suma: {sumas}.","Otra vez, encima de lo que ya había: {sumas}. En el carril 0 están el 1 y el 5: 1 + 25 = 26."],
"8":"Y ahora sí se juntan las cuatro: 26 + 40 + 58 + 80 = 204. Lo mismo que antes."}}
```

Ocho vueltas contra dos, y el mismo 204.

Léelo despacio, porque es el esqueleto de casi todo lo que harás con SIMD: **leer varios, operar carril a carril y juntar al final**.

### 3 · Cuando no caben justos

Con diez números y cuatro ranuras salen dos tandas completas y sobran dos. ¿Qué pasa si no hacemos nada?

Pasa algo feo. `unsafe_load` lleva la palabra *unsafe* (no seguro) en el nombre porque **no comprueba nada**: si le pides cuatro números y quedan dos, lee los dos que hay y otros dos de lo que haya detrás de la lista en la memoria. El resultado puede salir mal, y nadie te avisa.

La solución es la que usarías en la cocina: las tandas completas, con la palanca; las que sobran, aparte.

:::{tip} Predice
`len(v) // 4 * 4`, con diez números, ¿cuánto vale? ¿Qué posiciones recorrerá el segundo bucle?
:::

```{literalinclude} ../programas/14-simd-4.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-4.json","titulo":"Dos tandas completas y dos sueltos","etiqueta":"4 · El resto","idea":"Diez números y cuatro carriles. El segundo bucle recoge los dos que no llenan una tanda.",
"notas":{
"2":"Diez números. No es múltiplo de cuatro.",
"3":"Dónde empieza la lista en la memoria.",
"4":"Cuatro sumas a cero.",
"5":"10 entre 4 son 2 tandas; por 4, {enteras} números. Hasta ahí se puede leer de cuatro en cuatro sin salirse.",
"6":["Primera tanda. `i` vale {i}.","Segunda tanda. `i` vale {i}."],"6fin":"La siguiente tanda empezaría en el 8 y solo quedan dos números. El bucle se para aquí.",
"7":"Lee cuatro: {x}.",
"8":"Cada carril añade su cuadrado: {sumas}.",
"9":"Se juntan los carriles: {suma}. Todavía faltan el 9 y el 10.",
"10":["Segundo bucle, de uno en uno. `i` vale {i}.","`i` vale {i}, el último."],"10fin":"Ya están los diez.",
"11":"Añade el cuadrado de un solo número. La suma va por {suma}.",
"12":"Escribe el resultado."}}
```

Ese segundo bucle se llama **el resto**. Olvidarlo, o leer de más, es el error más típico de este capítulo.

### 4 · Cada carril, a su manera

La palanca es una, pero a veces no quieres lo mismo para todos. Por ejemplo, sumar solo las notas aprobadas.

De uno en uno pondrías un `if`. Con cuatro carriles no vale, y Mojo no te deja ni comparar:

```text
if notas > 5:
```

```text
note: constraint failed: Strict inequality is only defined for `Scalar`s;
did you mean to use `SIMD.gt(...)`?
```

Tiene razón. Hay cuatro notas: unas aprueban y otras no. ¿Qué debería hacer el `if`?

Lo que se hace es preguntar a los cuatro carriles y guardar las cuatro respuestas. Eso es una **máscara**: un `True` o un `False` por carril. `ge` significa *mayor o igual*.

:::{tip} Predice
Las notas son 7, 3, 9 y 4. ¿Qué máscara sale? ¿Y qué quedará en los carriles de los suspensos?
:::

```{literalinclude} ../programas/14-simd-5.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-5.json","titulo":"Una máscara en lugar de un if","etiqueta":"5 · Máscara","idea":"La pregunta se hace a los cuatro a la vez, y cada carril guarda su respuesta.",
"notas":{
"2":"Cuatro notas: {notas}.",
"3":"¿Mayor o igual que 5? Cada carril contesta por su cuenta: {aprueba}.",
"4":"`select` mira la máscara. Donde hay `True` deja la nota; donde hay `False`, un cero: {puntos}.",
"5":"La máscara, tal como la escribe Mojo.",
"6":"Las notas ya filtradas.",
"7":"Sumar los ceros no cambia nada: 7 + 9 = 16."}}
```

Fíjate en que no se ha saltado ningún carril. Los cuatro han hecho el mismo trabajo, y donde no interesaba hemos puesto un cero.

### 5 · ¿Cuántas ranuras tiene tu ordenador?

Depende del procesador y de lo que ocupe cada número. Se lo puedes preguntar:

```text
from std.sys import simd_width_of

def main():
    print(simd_width_of[DType.float64]())
    print(simd_width_of[DType.float32]())
    print(simd_width_of[DType.int8]())
```

En el ordenador donde he preparado este capítulo salen 8, 16 y 64. Son 64 bytes en los tres casos: caben ocho números de 8 bytes, dieciséis de 4 o sesenta y cuatro de 1. En el tuyo puede salir otra cosa.

¿Y se nota? He sumado los cuadrados de 8192 números con distintos anchos, como aprendimos en el capítulo 13: muchas veces, y quedándome con la mediana.

| Carriles | Tarda | Frente a uno |
|---:|---:|---:|
| 1 | 9,96 µs | |
| 2 | 4,89 µs | 2,0 veces menos |
| 4 | 2,49 µs | 4,0 veces menos |
| 8 | 1,40 µs | 7,1 veces menos |
| 16 | 0,72 µs | 13,8 veces menos |
| 32 | 0,60 µs | 16,6 veces menos |
| 64 | 0,63 µs | 15,8 veces menos |

Medido con Mojo 1.3 en un Intel Xeon a 2,1 GHz. Un microsegundo (µs) es una millonésima de segundo.

Hasta ocho, más o menos lo esperado: el doble de carriles, la mitad de tiempo. Lo raro viene después. Si solo hay ocho ranuras, ¿por qué dieciséis va aún más rápido?

Porque Mojo parte los dieciséis en dos grupos de ocho, y son **dos sumas independientes**. Con una sola, cada suma tiene que esperar a que acabe la anterior. Con dos, mientras una espera, la otra avanza. A partir de 32 ya no se gana nada: el procesador va lleno.

::::{div}
:class: afondo
### 6 · El orden de las sumas

Los ocho números del apartado 2 han dado 204 de las dos maneras. No siempre es así. Suma mil veces 0,1:

```text
de uno en uno:         99.9999999999986
de cuatro en cuatro:  100.00000000000034
```

Ninguna de las dos da 100, y no dan lo mismo. En binario, 0,1 no cabe exacto, y cada suma redondea un poco. Si cambias el orden de las sumas, cambian los redondeos.

La diferencia es ridícula, pero tiene consecuencias. Un compilador prudente **no puede cambiar el orden por su cuenta**, porque cambiaría el resultado de tu programa. Por eso un bucle que suma decimales no se acelera solo: tienes que decir tú que el orden no te importa. En Mojo lo dices al escribir cuatro sumas en lugar de una.

En C se dice con una opción del compilador. El mismo bucle, con `gcc -O3`, tarda unos 5 µs. Con `-ffast-math`, que da permiso para reordenar, 1,5.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python con NumPy | C |
|---|---|---|---|
| Sumar los cuadrados | El bucle del apartado 3 | `(v * v).sum()` | El bucle de siempre |
| Quién reparte en carriles | Tú, o `vectorize` (capítulo 15) | NumPy, por dentro | El compilador, con `-O3` |
| Quién se ocupa del resto | Tú, o `vectorize` | NumPy | El compilador |
| Solo las aprobadas | Máscara y `select` | Máscara y `np.where` | Un `if` en el bucle |
| 8192 números | 1,4 µs con 8 carriles | 5,7 µs | 5 µs; 1,5 con `-ffast-math` |

Medido en el mismo ordenador, con Mojo 1.3, NumPy 2.5 en Python 3.13 y GCC 13.3. Un bucle de Python, sin NumPy, tarda 175 µs.
:::

## Conexiones

- Pensar en la operación con todos a la vez, y no en el bucle, es lo que en MATLAB se llama **vectorizar**. Allí lo haces por claridad. Aquí ves qué hay debajo.
- Las máscaras son las mismas que filtran un vector en R, en Julia o en NumPy.
- Cuatro sumas parciales que se juntan al final: con la misma idea se reparte un trabajo entre varios hilos (capítulo 16) y se programa una GPU (capítulo 20).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"c","ruta":"/capitulos/optimizador","texto":"El otro lado de la palanca: GCC mete los carriles él solo, y se ven en el ensamblador."},
{"libro":"matlab","ruta":"/capitulos/vectorizar","texto":"Del bucle a la operación con el vector entero, y cuánto se gana de verdad."},
{"libro":"matlab","ruta":"/capitulos/indices-mascaras","texto":"Las máscaras, para preguntar a todas las casillas a la vez."},
{"libro":"julia","ruta":"/capitulos/rendimiento","texto":"Un lenguaje donde escribir el bucle ya es rápido, y el porqué."}
]}
```

## La grieta

He escrito el 4 a mano, y también el bucle del resto. Los dos me incomodan.

En otro ordenador, el ancho bueno será otro. Y el bucle del resto es siempre igual: si tengo veinte funciones así, lo copiaré veinte veces y en alguna me equivocaré. ¿No puede encargarse Mojo de repartir, y yo decir solo qué hay que hacer con cada tanda?

## Ejercicios

1. **A mano.** `a` tiene los carriles 2, 4, 6 y 8, y `b` tiene 1, 1, 2 y 2. ¿Qué hay en cada carril de `a * b + a`? ¿Y cuánto da `reduce_add`?

2. **Contar tandas.** Tienes 100 números y ocho carriles. ¿Cuántas tandas completas salen? ¿Cuántos números quedan para el resto?

3. **El más alto.** Este programa busca la temperatura más alta de ocho. Completa los dos huecos. Pista: `max(a, b)` también funciona carril a carril.

   ```text
   def main():
       var t: List[Float64] = [12, 31, 8, 25, 19, 28, 33, 7]
       var p = t.unsafe_ptr()
       var mayores = p.unsafe_load[width=4](0)
       for i in range(4, len(t), 4):
           mayores = ______
       print(______)
   ```

4. **Encuentra el error.** Alguien suma los cuadrados de una lista de diez números con este bucle y sin nada detrás. ¿Qué hace en la tercera vuelta? ¿Por qué es peor que si diera un error?

   ```text
   for i in range(0, len(v), 4):
       var x = p.unsafe_load[width=4](i)
       sumas += x * x
   ```

5. **Cuántos aprueban.** Con las notas 7, 3, 9, 4, 5, 10, 2 y 6 en un valor de ocho carriles, cuenta cuántas son 5 o más. Pista: ¿qué pasa si `select` elige entre unos y ceros?

6. **¿Sirve la tostadora?** ¿En cuáles de estos trabajos se pueden usar los carriles sin cambiar la idea?
   - Pasar mil temperaturas de grados Celsius a Fahrenheit.
   - Contar cuántos días ha hecho más de 30 grados.
   - Una búsqueda del tesoro: cada pista dice dónde está la siguiente.

::::{div}
:class: afondo
7. **Con enteros.** El apartado 6 dice que el compilador no puede reordenar por su cuenta una suma de decimales. ¿Y una suma de enteros? ¿Por qué?
::::

## Solucionario

1. Primero `a * b`: 2, 4, 12 y 16. Después se suma `a`: **4, 8, 18 y 24**. `reduce_add` da 54.
2. `100 // 8` son **12** tandas, que cubren 96 números. Quedan **4** para el resto.
3. `mayores = max(mayores, p.unsafe_load[width=4](i))` y `mayores.reduce_max()`. Los cuatro carriles acaban con 19, 31, 33 y 25, el mayor de cada columna, y el resultado es **33**.
4. En la tercera vuelta `i` vale 8, y lee las posiciones 8, 9, 10 y 11. Las dos últimas no son de la lista: son lo que haya detrás en la memoria. Es peor que un error porque el programa puede terminar tan tranquilo, con un número falso. Y quizá hoy salga bien y mañana no. Se arregla con `enteras` y el bucle del resto.
5. **Cinco**: 7, 9, 5, 10 y 6. Donde aprueba ponemos un uno y donde no, un cero, y se suman:

   ```text
   var unos = SIMD[DType.float64, 8](1)
   print(notas.ge(5).select(unos, 0).reduce_add())
   ```

6. En los dos primeros. Las temperaturas no dependen unas de otras, así que cada una va en su carril. Contar días es el ejercicio 5. La búsqueda del tesoro, no: hasta que no lees una pista, no sabes cuál es la siguiente.

::::{div}
:class: afondo
7. Con enteros, sí. Sumar enteros da exactamente lo mismo en cualquier orden, porque no hay redondeos. En el [libro de C](https://c.antonychanes.com/capitulos/optimizador) puedes ver a GCC hacerlo sin que nadie se lo pida.
::::
