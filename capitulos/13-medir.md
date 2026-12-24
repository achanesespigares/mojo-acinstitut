---
title: Medir antes de correr
subtitle: ¿Cuánto tarda el ascensor?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

¿Cuánto tarda el ascensor de tu casa en subir a tu piso? Unos veinte segundos.

Un día, un vecino sujetó la puerta mientras bajaba la compra. Diez minutos. ¿Ha cambiado el ascensor? No. Ha pasado algo que no tiene que ver con él.

Si solo hubieras medido ese día, dirías que tu ascensor es un desastre.

## La pregunta

En la parte IV vamos a hacer que los programas corran. Pero antes hay que saber si han corrido.

¿Cómo se mide un programa sin que te engañe el vecino?

## La idea

| El ascensor | En Mojo |
|---|---|
| Mirar el reloj al entrar y al salir | `perf_counter_ns()`, antes y después |
| No fiarte de un solo viaje | Medir muchas veces |
| No contar el día del vecino | Quedarse con la **mediana** |
| Que suba de verdad | `keep`, para que no se salte el trabajo |

## Construcción

### 1 · Un cronómetro

`perf_counter_ns` da la hora en **nanosegundos**. En un segundo caben mil millones. Se mira dos veces y se resta.

```{literalinclude} ../programas/13-medir-1.mojo
:language: text
```

Lo he ejecutado cuatro veces seguidas, sin tocar nada:

```text
5000.0 en 5997 ns
5000.0 en 5948 ns
5000.0 en 5796 ns
5000.0 en 6155 ns
```

Unos 6000 nanosegundos: seis millonésimas de segundo para sumar diez mil números. Y cada vez, un tiempo distinto.

¿Cuál es el bueno?

### 2 · Sesenta y una veces

Vamos a medir lo mismo 61 veces, una detrás de otra. `keep` lo explico enseguida.

:::{tip} Predice
De 61 medidas, un par salen altísimas porque el ordenador estaba a otra cosa. ¿Qué se estropea más, la media o la mediana?
:::

```{literalinclude} ../programas/13-medir-2.mojo
:language: text
```

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/13-medidas.json","tipo":"medidas","titulo":"61 veces lo mismo","etiqueta":"2 · Muchas veces","idea":"Son tres ejecuciones de verdad del mismo programa. Empieza por la 1.",
"notas":[
"La primera medida: {primera} ns. Si te paras aquí, te llevas este número. ¿Es bueno? Todavía no puedes saberlo.",
"Diez medidas. Casi todas son iguales. Eso ya dice algo.",
["Las 61. Y ahí está el vecino, dos veces. La peor tardó {mayor} ns, unas cincuenta veces más. El programa no cambió. El ordenador estaba haciendo otra cosa.","Las 61. Aquí el tropiezo es más pequeño: {mayor} ns.","Las 61, y ningún tropiezo. La más lenta fue de {mayor} ns. También pasa."],
["Las ponemos en fila, de menor a mayor. La de en medio es la **mediana**: {mediana} ns. El vecino se ha ido a la punta y no molesta.","En fila, de menor a mayor. La de en medio es la **mediana**: {mediana} ns. La misma que en la ejecución 1.","En fila, de menor a mayor. La de en medio es la **mediana**: {mediana} ns. La misma que en las otras dos."],
["La media sale {media} ns. Está por encima de **{bajo} de las 61** medidas. Los dos tropiezos la han arrastrado.","La media sale {media} ns, por encima de {bajo} de las 61. También se ha movido.","Sin tropiezos, la media y la mediana dan lo mismo: {media} ns. Pero eso solo lo sabes después de mirar."]]}
```

Cambia de ejecución y fíjate en las dos cifras. La mediana es la misma en las tres. La media, no.

He ejecutado este programa 60 veces. En 29 hubo algún tropiezo. No es mala suerte: es lo normal.

Hay una razón para fiarse de la zona baja. Un programa puede tardar más de la cuenta por mil motivos, pero **nunca tarda menos de lo que cuesta**. El ruido solo suma.

### 3 · El compilador que se salta el examen

Ahora, una trampa peor. Este programa mide dos veces la misma suma.

:::{tip} Predice
La primera vez, el resultado no se usa para nada. ¿Se nota en el tiempo?
:::

```{literalinclude} ../programas/13-medir-3.mojo
:language: text
```

```text
sin usarla: 31 ns
con keep:   5675 ns
```

¿Diez mil sumas en 31 nanosegundos? No. Es que **no las ha hecho**.

El compilador ha visto que nadie mira el resultado y ha pensado: ¿para qué? Tiene razón, y por eso los programas de Mojo van deprisa. Pero tú querías medir ese trabajo.

`keep(x)` significa «haz como si alguien fuera a mirar `x`». No cambia el valor. Solo impide que se salte la cuenta.

:::{important}
Si una medida te parece demasiado buena, lo más probable es que no se haya hecho el trabajo.
:::

### 4 · Que lo mida Mojo

Mojo trae un banco de pruebas. Repite la función hasta tener una medida estable y te da el resumen.

```{literalinclude} ../programas/13-medir-4.mojo
:language: text
```

```text
5.178795927698927 µs de media, en 1178793 veces
```

Aquí hay algo nuevo: `prueba` está **dentro** de `main`. Una función así puede usar lo que hay a su alrededor, pero tiene que decirlo. Va entre llaves:

- `{imm v}`: usa `v`, solo para mirar.
- `{mut v}`: usa `v`, y puede cambiarla.

Son los préstamos del capítulo 6. `imm` viene de *immutable*, que no se puede cambiar. La volveremos a usar en los dos capítulos que vienen.

`run` da la media, y acabo de hablar mal de la media. ¿Entonces? Entre más de un millón de repeticiones, un tropiezo casi no pesa. Con 61, sí.

### 5 · La receta

Los tiempos de esta parte del libro están hechos así:

1. **Que haga el trabajo.** `keep` con el resultado.
2. **Muchas veces.** Y la mediana.
3. **Todo en el mismo ordenador**, y diciendo cuál. En el tuyo saldrán otros números.
4. **Sin nada más en marcha.** Preparando el capítulo 16 lancé dos medidas a la vez y tuve que tirarlas: se estorbaban.

::::{div}
:class: afondo
### 6 · ¿Cuál de las dos es más rápida?

Tienes dos versiones. Las medianas son 5151 y 5163 ns. ¿Gana la primera?

Mira cuánto se mueve cada una cuando la repites. Si la primera va de 5148 a 5196 y la segunda de 5150 a 5190, se pisan. Lo honesto es decir «**no veo diferencia**».

En cambio, 5151 contra 1214 no necesita discusión.

Y otra cosa: aunque la diferencia sea real, ¿importa? Ganar un 2 % en una función que ocupa la décima parte del programa es ganar un 0,2 %. Antes de acelerar algo, mira si es ahí donde se va el tiempo.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| Un cronómetro | `perf_counter_ns()` | `time.perf_counter_ns()` | `Instant::now()` |
| Un banco de pruebas | `std.benchmark`, con `run` | `timeit` | `criterion`, aparte |
| Que no se salte la cuenta | `keep` | No hace falta: Python no se la salta | `black_box` |
:::

## Conexiones

- La mediana aguanta los valores raros y la media no. Es estadística de siempre, y aquí se ve por qué importa.
- El capítulo 12 contaba lo que el compilador adelanta. Este, lo que se ahorra.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/capitulos/medir","texto":"El trabajo que nadie mira, contado desde Rust."},
{"libro":"go","ruta":"/capitulos/medir","texto":"Un lenguaje que trae el cronómetro de serie."},
{"libro":"r","ruta":"/capitulos/rendimiento","texto":"Medir antes de acelerar, con vectores."},
{"libro":"julia","ruta":"/capitulos/rendimiento","texto":"Antes de cronometrar, cuenta."}
]}
```

## La grieta

Ya sabemos medir: diez mil sumas, 5151 ns. Más o menos medio nanosegundo por suma.

¿Es mucho o es poco? El bucle coge un número, lo suma y va a por el siguiente. De uno en uno. Y resulta que el procesador tiene sitio para varios.

## Ejercicios

1. **Media y mediana.** Cinco medidas, en ns: 100, 101, 99, 100 y 600. Calcula la media y la mediana. ¿Cuál contarías?

2. **¿Qué falla?** Alguien mide esto y anuncia que ha encontrado una suma de diez mil números en 40 ns.

   ```text
   var a = perf_counter_ns()
   _ = suma(v)
   print(perf_counter_ns() - a)
   ```

3. **En segundos.** Un programa tarda 2 500 000 ns. ¿Cuántos milisegundos son? ¿Y cuántas veces cabe en un segundo?

4. **La más rápida.** Escribe `la_menor(t)`, que recibe la lista de tiempos y devuelve el más pequeño. ¿Por qué ese número también es útil?

5. **Diez veces más.** Si sumar 10 000 números cuesta 5151 ns, ¿cuánto esperas que cueste sumar 100 000? ¿Y qué pensarías si salieran 5200?

::::{div}
:class: afondo
6. **Dónde apretar.** Un programa tarda 10 segundos. La función A se lleva 8, y la B, 2. ¿Qué es mejor: hacer que A vaya el doble de rápido, o que B no tarde nada?
::::

## Solucionario

1. La media es 1000 / 5 = **200**. La mediana, **100**. Contaría la mediana: cuatro de las cinco medidas están pegadas a ella.
2. Nadie usa el resultado, así que el compilador se ha saltado la suma. Falta `keep(suma(v))`.
3. **2,5 ms**. En un segundo cabe **400** veces.
4. Por ejemplo:

   ```text
   def la_menor(t: List[Int]) -> Int:
       var menor = t[0]
       for x in t:
           if x < menor:
               menor = x
       return menor
   ```

   Es útil porque el ruido solo suma: la medida más pequeña es la que menos ruido lleva.

5. Unos **51 500 ns**, diez veces más. Si salieran 5200, sospecharía: seguramente no ha hecho el trabajo.

::::{div}
:class: afondo
6. Con A el doble de rápida: 4 + 2 = **6 segundos**. Con B a cero: **8 segundos**. Mejor A, aunque lo de B suene más espectacular.
::::
