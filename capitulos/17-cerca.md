---
title: La memoria cerca
subtitle: ¿Irías al súper a por un huevo?
---

:::{note} Un capítulo A fondo
Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **recorre los datos en el orden en que están guardados**.
:::

## Punto de partida

Estás haciendo una tortilla. Los huevos pueden estar en tres sitios: en la encimera, en la nevera o en el supermercado.

De la encimera, un segundo. De la nevera, diez. Del súper, media hora.

Por eso nadie va al súper a por **un** huevo. Traes la docena, la dejas en la nevera y sacas unos cuantos a la encimera.

## La pregunta

En el capítulo 16, dos hilos tardaban lo mismo que uno. No estaban trabajando: estaban **esperando los datos**.

¿Dónde están los datos, y por qué unos llegan antes que otros?

## La idea

| La cocina | El ordenador |
|---|---|
| La encimera | La **caché** L1: muy cerca y muy pequeña |
| La nevera | La caché L2: más grande y un poco más lejos |
| El supermercado | La **memoria** principal: enorme y lejos |
| La docena | Una **línea**: 64 bytes, que viajan juntos |

El procesador nunca trae un número suelto. Trae la línea entera. En 64 bytes caben **ocho** decimales.

## Construcción

### 1 · La docena

Una matriz de 6 filas y 16 columnas. En la memoria no hay filas ni columnas: están las 96 casillas seguidas, una fila detrás de otra.

El programa pide su dirección a cada casilla, y con eso se sabe en qué línea cae.

:::{tip} Predice
Vas a leer las 96 casillas. Por filas, ¿cuántas veces habrá que cambiar de línea? ¿Y por columnas?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/17-lineas.json","tipo":"lineas","titulo":"Leer una matriz, casilla a casilla","etiqueta":"1 · Las líneas","idea":"En vino, la casilla que se lee. Con borde, la línea en la que está. Dale a Reproducir, y después cambia a «Por columnas»."}
```

Las mismas 96 casillas. Por filas, 12 cambios de línea. Por columnas, **96**.

En esta matriz tan pequeña da igual, porque las doce líneas caben de sobra en la encimera. En una grande, cuando vuelves a una línea ya la han quitado para hacer sitio. Y hay que ir otra vez a por ella.

### 2 · Ahora, en grande

Una matriz de 4096 por 4096. Son casi 17 millones de números y 128 MB. Las dos funciones hacen **las mismas sumas**. Solo cambia qué bucle va por fuera.

:::{tip} Predice
¿Cuánto más tardará por columnas? ¿Un 10 %? ¿El doble?
:::

```{literalinclude} ../programas/17-cerca-1.mojo
:language: text
```

| | Tarda |
|---|---:|
| Por filas | 20 ms |
| Por columnas | 160 ms |

**Ocho veces más.** Por cambiar dos líneas de sitio.

Es la mediana de 15 ejecuciones, con Mojo 1.3 en un Intel Xeon a 2,3 GHz. Ese ocho cuadra con la docena: por filas se aprovechan los ocho números de cada línea, y por columnas, uno. No es una ley exacta. En tu ordenador puede salir seis o doce.

### 3 · La escalera

¿Cómo de lejos está cada sitio? Se puede medir desde fuera.

El truco es una búsqueda del tesoro: una lista en la que cada casilla dice **cuál es la siguiente**, en desorden. Así el procesador no puede adelantarse. Se repite con listas cada vez más grandes, y se mira cuánto tarda cada lectura.

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/17-escalera.json","tipo":"escalera","titulo":"Una lectura, según lo lejos que esté","etiqueta":"3 · La escalera","idea":"El programa es siempre el mismo. Solo cambia lo que ocupa la lista.",
"notas":[
"Hasta 32 KB, 1,3 ns por lectura. La lista entera cabe en la encimera: la L1 de este procesador tiene 48 KB.",
"A partir de 64 KB ya no cabe, y hay que ir a la nevera: entre 4 y 5 ns. La L2 tiene 2 MB.",
"Al pasar de la L2, salta a 19 ns y sigue subiendo. Hay una tercera caché, más grande y compartida.",
"Y con listas de 16 MB o más, entre 127 y 168 ns. Más de **cien veces** lo de la encimera."]}
```

Un solo procesador, la misma instrucción, y tarda 1,3 o 168 nanosegundos. Depende de dónde esté el dato.

Los dos primeros escalones coinciden con lo que dice el fabricante. Los últimos mezclan varias cosas, y desde fuera no sé separarlas del todo.

Un aviso: esto es el peor caso. Si lees **en orden**, el procesador ve venir lo siguiente y lo pide antes. Por eso recorrer por filas va tan rápido, aunque la matriz no quepa en ninguna caché.

### 4 · Lo que no usas también viaja

Dos maneras de guardar dos millones de alumnos.

```text
var fichas: List[Alumno]     # cada ficha, 8 datos: 64 bytes
var notas: List[Float64]     # solo las notas, seguidas
```

Quieres la media de las notas. Con las fichas, cada nota llega con siete datos que nadie ha pedido: es una línea entera para un solo número.

| Sumar dos millones de notas | Tarda |
|---|---:|
| De una lista de fichas | 7,7 ms |
| De una lista de notas | 2,8 ms |

Casi tres veces más. No quiere decir que las fichas estén mal. Si vas a usar todos los datos de un alumno, tenerlos juntos es lo mejor.

La pregunta es siempre la misma: **¿lo que voy a usar junto, está junto?**

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python con NumPy | Julia |
|---|---|---|---|
| Cómo se guarda una matriz | Como tú la escribas; aquí, por filas | Por filas | **Por columnas** |
| Qué recorrido conviene | Filas por fuera | Filas por fuera | Columnas por fuera |
| Sumar la de 4096 × 4096, bien y mal | 20 y 160 ms | 12 y 204 ms | Sin medir |

Las de NumPy las he medido sumando de fila en fila y de columna en columna. En Julia, en MATLAB y en R es **al revés**: guardan primero toda la primera columna. El mismo bucle que aquí va bien, allí va mal.
:::

## Conexiones

- Copiar también es ir al súper. Copiar esta matriz cuesta 20 ms, lo mismo que sumarla entera. De ahí la manía del [capítulo 5](05-copias.md) con las copias.
- Una lista guarda sus números seguidos. Por eso gana casi siempre a otras formas más listas en el papel.
- El [capítulo 16](16-hilos.md) ya se entiende: dos cocineros no van más deprisa si los dos esperan el mismo pan.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"c","ruta":"/capitulos/rendimiento","texto":"La caché vista desde C, y un array contra una lista enlazada."},
{"libro":"julia","ruta":"/capitulos/matrices","texto":"El lenguaje que guarda por columnas."},
{"libro":"rust","ruta":"/capitulos/medir","texto":"La estantería: lo que está al lado llega antes."}
]}
```

## La grieta

Ya sabemos medir, llenar los carriles, repartir entre hilos y tener los datos cerca. Nuestros programas van deprisa.

Pero están solos. Los gráficos, las tablas, la inteligencia artificial: casi todo eso está escrito en Python, y no lo vamos a reescribir. ¿Se pueden usar las bibliotecas de Python desde Mojo?

## Ejercicios

1. **Cuántas caben.** En una línea de 64 bytes, ¿cuántos `Int8` caben? ¿Y cuántos `Float32`, que ocupan 4 bytes?

2. **¿Qué bucle por fuera?** Una tabla tiene 1000 alumnos (filas) y 10 asignaturas (columnas), guardada por filas. Quieres la media de cada asignatura. El primer impulso es ir asignatura por asignatura. ¿Hay una manera de recorrerla por filas?

3. **¿Dónde cabe?** La L1 tiene 48 KB. ¿Cabe una lista de 5000 `Float64`? ¿Y una de 10 000?

4. **Adivina.** Con la matriz de 4096, cambias `Float64` por `Float32`. ¿Cuántos números trae ahora cada línea? ¿La diferencia entre filas y columnas será mayor o menor?

5. **Escríbelo.** Haz el ejercicio 2 con una tabla de 3 alumnos y 2 asignaturas, `[5, 6, 7, 8, 9, 10]`, recorriéndola por filas.

6. **Por bloques.** Para dar la vuelta a una matriz (que las filas pasen a ser columnas) hay que leer por filas y escribir por columnas. Una de las dos siempre va mal. ¿Qué se gana si lo haces por cuadrados de 8 por 8?

## Solucionario

1. **64** y **16**.
2. Sí: lleva las diez sumas a la vez, una por asignatura, y recorre la tabla alumno a alumno. Cada fila se lee seguida y cada nota va a la suma que le toca.
3. 5000 × 8 = 40 000 bytes: **cabe**. 10 000 × 8 = 80 000: **no**.
4. **Dieciséis**. Por filas se aprovechan los dieciséis y por columnas, uno. La diferencia debería ser mayor.
5. Escribe `[7.0, 8.0]`:

   ```text
   def main():
       var t: List[Float64] = [5, 6, 7, 8, 9, 10]
       var medias: List[Float64] = [0, 0]
       for a in range(3):
           for j in range(2):
               medias[j] += t[a * 2 + j] / 3
       print(medias)
   ```

6. En un cuadrado de 8 por 8 intervienen ocho líneas para leer y ocho para escribir. Las dieciséis caben en la encimera, y se usan enteras antes de soltarlas.
