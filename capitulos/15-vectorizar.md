---
title: Vectorizar un bucle
subtitle: ¿Y si la tostadora se llenara sola?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

En el capítulo anterior llenábamos la tostadora a mano. Cuatro rebanadas, palanca. Cuatro más, palanca. Las dos que sobran, aparte.

En la cocina de un hotel no lo hacen así. Dejan el pan en una cinta y la máquina reparte: tandas completas mientras puede, y al final lo que quede.

Quien trabaja allí solo decide una cosa: **qué se le hace a una tanda**.

## La pregunta

El bucle del resto es siempre igual, y siempre es donde uno se equivoca. ¿Se lo podemos dejar a Mojo?

## La idea

| La cinta | En Mojo |
|---|---|
| La máquina que reparte | `vectorize` |
| Las ranuras | Lo que va entre corchetes: `vectorize[4]` |
| Cuánto pan hay | El primer dato: `len(v)` |
| Qué se le hace a una tanda | Una función tuya, con `ancho` entre corchetes |

## Construcción

### 1 · Tú dices qué, él dice cuántos

La función `tanda` recibe dos cosas. Entre paréntesis, `i`: por dónde va. Entre corchetes, `ancho`: cuántos números le tocan **esta vez**.

:::{tip} Predice
Diez números y cuatro carriles. ¿Cuántas veces llamará `vectorize` a `tanda`? ¿Y con qué anchos?
:::

```{literalinclude} ../programas/15-vectorizar-1.mojo
:language: text
```

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/15-tandas.json","tipo":"tandas","titulo":"La cinta reparte","etiqueta":"1 · vectorize","idea":"Prueba con otros carriles. El programa es el mismo: solo cambia el número entre corchetes."}
```

No hay bucle. Ni el de las tandas ni el del resto. `vectorize` ha llamado dos veces con ancho 4 y dos con ancho 1.

Y el código de `tanda` no se ha enterado. `x * x` vale igual con cuatro números que con uno, porque un `Float64` también es SIMD, de un carril.

Mira la línea de las llaves, `{imm p, mut suma}`. Como en el capítulo 13, la función dice qué usa de fuera: `p` para mirar, `suma` para cambiarla.

### 2 · Que el ancho lo ponga el ordenador

La primera grieta del capítulo 14 era ese 4 escrito a mano. Se cierra con `simd_width_of`, que mira tu procesador al compilar.

:::{tip} Predice
Este programa no suma nada: **cambia** cada temperatura. ¿Qué hay que hacer con el resultado de cada tanda?
:::

```{literalinclude} ../programas/15-vectorizar-2.mojo
:language: text
```

```text
[32.0, 50.0, 68.0, 86.0, 98.60000000000001, 212.0, -40.0, 59.0, 77.0, 41.0]
```

`unsafe_store` es la pareja de `unsafe_load`: escribe toda la tanda de una vez, en el mismo sitio de donde salió.

Y ahora esta función vale para cualquier ordenador y para cualquier cantidad de números. Diez, mil o tres.

### 3 · ¿Cuánto se gana?

Con 8192 números y la receta del capítulo 13:

| | Cambiar cada número | Sumar los cuadrados |
|---|---:|---:|
| El bucle de siempre | 2,17 µs | 8,42 µs |
| `vectorize`, con 8 carriles | 1,14 µs | 1,21 µs |
| | 1,9 veces menos | **6,9 veces menos** |

Medido con Mojo 1.3 en un Intel Xeon a 2,3 GHz. No es el mismo ordenador que en el capítulo 14, y por eso los números no coinciden.

A mano, con el bucle del resto y todo, el primero tarda lo mismo: 1,14 µs. La comodidad no se paga.

Pero hay algo raro. ¿Por qué en una columna se gana el doble y en la otra casi siete?

Porque en la primera, **el compilador ya había puesto carriles por su cuenta**. Cambiar un número no depende de los demás, así que puede hacerlo de varios en varios sin preguntar.

En la suma no se atreve. Cambiar el orden de una suma de decimales cambia un poco el resultado, y eso tienes que decidirlo tú. Al usar `vectorize`, lo decides.

### 4 · Lo que no se deja

`vectorize` reparte trabajo que se pueda hacer en cualquier orden. Este bucle no es así:

```text
for i in range(1, len(v)):
    v[i] = v[i] + v[i - 1]
```

Cada casilla necesita que la de antes **ya esté hecha**. Si coges cuatro a la vez, tres leen un valor viejo.

La pregunta que hay que hacerse es corta: *¿esta vuelta necesita algo de la vuelta anterior?*

- Si no, adelante.
- Si solo es para ir acumulando (una suma, un máximo), también se puede.
- Si necesita el resultado exacto de la anterior, no.

::::{div}
:class: afondo
### 5 · Por qué el ancho va entre corchetes

`tanda[ancho: Int]` recibe el ancho al compilar, como en el capítulo 12. No es una manía.

`vectorize[8]` usa `tanda[8]` y `tanda[1]`. El compilador fabrica **dos funciones distintas**, cada una con sus instrucciones. Dentro de ninguna se pregunta «¿cuántos me tocan?». Ya se sabe.

Prueba esto: pide 16 carriles para diez números. No cabe ni una tanda, y salen diez llamadas de ancho 1. Un ancho enorme no siempre es mejor.

También se le puede pedir que haga varias tandas por vuelta, con `vectorize[8, unroll_factor=4]`. En estas dos pruebas no he visto diferencia: 1,14 y 1,19 µs.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python con NumPy | Julia |
|---|---|---|---|
| Cambiar cada número | `vectorize` y `tanda` | `t * 1.8 + 32` | `t .* 1.8 .+ 32` |
| Quién reparte | `vectorize`, y lo ves | NumPy, por dentro | El compilador |
| Permiso para reordenar una suma | Usar `vectorize` | `t.sum()` ya lo hace a su manera | `@simd` |
:::

## Conexiones

- El [capítulo 14](14-simd.md) enseña lo que pasa dentro de cada tanda. Este, quién las reparte.
- Antes de repartir trabajo entre varios hilos (capítulo 16) hay que hacerse la misma pregunta: ¿una vuelta necesita la anterior?

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"matlab","ruta":"/capitulos/vectorizar","texto":"Escribir la operación con el vector entero, sin bucle."},
{"libro":"python","ruta":"/capitulos/funciones-valores","texto":"Funciones que se le pasan a otras funciones, y las que se llevan algo de fuera."},
{"libro":"c","ruta":"/capitulos/optimizador","texto":"Qué bucles vectoriza GCC solo, y cuáles no."}
]}
```

## La grieta

Tenemos una tostadora llena hasta arriba. Pero mira la cocina: hay otra tostadora al lado, apagada.

Tu ordenador tiene varios **núcleos**, y hasta ahora solo hemos usado uno. ¿Y si trabajan todos?

## Ejercicios

1. **Las llamadas.** Con `vectorize[8]` y 27 números, ¿qué llamadas se hacen? Di el ancho y el sitio de cada una.

2. **¿Se puede?** ¿Cuáles de estos trabajos se pueden repartir en tandas?
   - Subir un 10 % todos los precios.
   - Buscar el precio más alto.
   - El saldo de una cuenta después de cada movimiento.

3. **El doble.** Escribe `doble(v)`, que multiplica por 2 cada número de la lista, con `vectorize` y el ancho de tu ordenador.

4. **Encuentra el error.** Esto no compila. ¿Qué falta?

   ```text
   def tanda[ancho: Int](i: Int) {imm p, imm suma}:
       suma += p.unsafe_load[width=ancho](i).reduce_add()
   ```

5. **La distancia.** Dadas dos listas `a` y `b` igual de largas, suma `(a - b)²` de todas las parejas. Pista: hacen falta dos punteros.

::::{div}
:class: afondo
6. **El resto, caro.** Con 64 carriles y 63 números, ¿cuántas llamadas hay? ¿Y con 8 carriles? ¿Qué te dice eso de pedir anchos muy grandes para listas cortas?
::::

## Solucionario

1. Tres tandas de 8, desde el 0, el 8 y el 16. Y tres de 1: el 24, el 25 y el 26. **Seis** llamadas.
2. Las dos primeras. El saldo necesita el saldo anterior.
3. Por ejemplo:

   ```text
   def doble(mut v: List[Float64]):
       var p = v.unsafe_ptr()

       def tanda[ancho: Int](i: Int) {mut p}:
           p.unsafe_store(i, p.unsafe_load[width=ancho](i) * 2)

       vectorize[simd_width_of[DType.float64]()](len(v), tanda)
   ```

4. `suma` cambia, así que tiene que ir con `mut`: `{imm p, mut suma}`.
5. Con `a` = 1, 2, 3, 4, 5 y `b` = 1, 1, 1, 1, 1 salen 0 + 1 + 4 + 9 + 16 = **30**:

   ```text
   def distancia(a: List[Float64], b: List[Float64]) -> Float64:
       var p = a.unsafe_ptr()
       var q = b.unsafe_ptr()
       var suma = 0.0

       def tanda[ancho: Int](i: Int) {imm p, imm q, mut suma}:
           var d = p.unsafe_load[width=ancho](i) - q.unsafe_load[width=ancho](i)
           suma += (d * d).reduce_add()

       vectorize[4](len(a), tanda)
       return suma
   ```

::::{div}
:class: afondo
6. Con 64 carriles, **63** llamadas de uno en uno: no cabe ninguna tanda. Con 8, siete tandas y siete sueltos: **14**. Si la lista es corta, un ancho grande se queda en nada.
::::
