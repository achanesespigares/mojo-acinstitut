---
title: "Proyecto: el conjunto de Mandelbrot"
subtitle: ¿Se escapa o no se escapa?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Un juego con una regla. Piensas un número, y empiezas en el cero. En cada turno: **eleva al cuadrado lo que tengas y súmale tu número**.

Con el 1: 0, 1, 2, 5, 26, 677… Se dispara.

Con el −1: 0, −1, 0, −1, 0… Para siempre igual.

Hay números que se escapan y números que no. ¿Cuáles?

## La pregunta

Si el juego se hace con puntos del plano en lugar de números sueltos, y pintas de negro los que nunca se escapan, sale uno de los dibujos más famosos de las matemáticas.

Son muchísimas cuentas. ¿Lo hacemos en un parpadeo?

## La idea

| El juego | En el programa |
|---|---|
| Tu número | Un punto, `c`: dos coordenadas |
| Un turno | `z = z² + c` |
| «Se ha escapado» | Se ha alejado más de 2 del centro |
| Los turnos que aguanta | Su color |
| Si aguanta 200 | Negro: decimos que no se escapa |

Lo del 2 no es a ojo. Está demostrado que, en cuanto un punto se aleja más de 2, ya no vuelve.

Y lo de 200 es una decisión. No podemos jugar para siempre, así que algún punto negro quizá se escaparía en el turno 5000.

## Construcción

### 1 · Seguir a un punto

:::{tip} Predice
Hay seis puntos. ¿Cuáles crees que se escapan? Mira si caen dentro o fuera de lo negro.
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/22-orbitas.json","tipo":"orbita","titulo":"El viaje de un punto","etiqueta":"1 · La regla","idea":"La cruz es el punto elegido, c. El camino azul, por donde va pasando z. Todos los números los ha calculado Mojo."}
```

Los hay que se quedan quietos. Otros acaban dando saltos entre dos sitios, entre cuatro o entre ocho, siempre en el mismo orden. Y otros salen disparados. Todo con la misma regla.

¿Cómo se eleva al cuadrado un punto? Con los números complejos, y da esto: si el punto es (x, y), su cuadrado es (x² − y², 2xy). Con eso basta.

### 2 · Un dibujo en la pantalla

```{literalinclude} ../programas/22-mandelbrot-1.mojo
:language: text
```

```text
                                          .++..
                                        ....++++.
                                      ......+++....
                                   .......+####++......
                                ....+....++####++......+.
                          .........+##+############++++++.
                     ............+++###################+...
                  ..+...........+++####################+++.
               ......++++++++..++#######################+..
             .......+++#######++########################+..
           ......++++##########+########################...
     ################################################++....
           ......++++##########+########################...
             .......+++#######++########################+..
               ......++++++++..++#######################+..
                  ..+...........+++####################+++.
                     ............+++###################+...
                          .........+##+############++++++.
                                ....+....++####++......+.
                                   .......+####++......
                                      ......+++....
                                        ....++++.
                                          .++..
```

Veinticinco líneas de letras, y ya se reconoce. La `#` es lo negro.

### 3 · Ahora, de verdad

Una imagen de 960 por 720 son 691 200 puntos. Con 200 turnos como mucho, salen **30 millones** de turnos.

Cada punto es independiente de los demás. Es justo lo que pide un procesador con carriles: ocho puntos vecinos en una tanda.

:::{tip} Predice
Los ocho no se escapan a la vez. Uno aguanta 8 turnos y otro, 23. ¿Qué hacen los que ya se han ido?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/22-tanda.json","tipo":"caen","titulo":"Los que se van y los que esperan","etiqueta":"3 · Carriles","idea":"Son ocho puntos seguidos del dibujo, cerca del borde. Cada columna, un carril."}
```

Esperan. La palanca es una, y no se suelta hasta que acaba el último. Por eso el programa lleva una máscara, `dentro`: solo suma turnos donde aún hay `True`.

¿Se tira mucho trabajo? Aquí, bastante. Pero en el dibujo entero se aprovecha el **94 %**, porque los puntos vecinos suelen durar lo mismo. Donde se pierde es en el borde.

### 4 · El programa completo

```{literalinclude} ../programas/22-mandelbrot-2.mojo
:language: text
```

Necesita el paquete `max`, por `parallelize` ([capítulo 16](16-hilos.md)). Léelo buscando lo que ya sabes:

- `comptime CARRILES`: el ancho lo pone tu procesador, al compilar.
- `Tanda` es un nombre corto para un tipo largo.
- `any(dentro)`: ¿queda alguien? Si no, fuera, sin llegar a 200.
- `parallelize(fila, ALTO, ALTO)`: una fila por encargo. Cada fila escribe en sus casillas, sin pizarra compartida.
- El final escribe un archivo `.pgm`, el formato de imagen más simple que hay: una línea con las medidas y un byte por punto. Lo abren muchos visores de imágenes, y si el tuyo no puede, cualquier conversor lo pasa a PNG.

### 5 · Medir

| | Tarda | Frente a la primera |
|---|---:|---:|
| Mojo, punto a punto | 66 ms | |
| 8 carriles | 14 ms | 4,6 veces menos |
| 16 carriles | 9,0 ms | 7,4 veces menos |
| 16 carriles y dos hilos | 5,2 ms | **12,7 veces menos** |

Es la mediana de 21 ejecuciones, con Mojo 1.3 en un Intel Xeon a 2,3 GHz con dos núcleos.

Lo de los 16 carriles, cuando el procesador solo tiene 8, es el truco del capítulo 14: dos tandas a la vez, y mientras una espera, la otra avanza.

¿Y Python? El mismo cálculo, con un bucle, tarda **1,9 segundos**. Con NumPy, 1,1. De 1,9 segundos a 5 milésimas hay casi **400 veces**.

¿Cómo sé que todos hacen lo mismo? He sumado los turnos de todos los puntos: 30 461 580 en Python, en NumPy y en Mojo, punto a punto y con carriles. Ni uno más ni uno menos.

En el *Quijote* los hilos no servían, y aquí sí. La diferencia está en el trabajo: allí se iba el tiempo en ir y venir a las fichas. Aquí solo hay cuentas.

::::{div}
:class: afondo
### 6 · Un reparto con suerte

En el capítulo 16, partir los primos en dos mitades salía mal: una mitad costaba mucho más.

Aquí las filas también son muy distintas. Las de arriba se van enseguida, y las del centro, llenas de negro, agotan los 200 turnos. Y sin embargo, con dos hilos y dos mitades, 9,0 ms. Fila a fila, 8,3. Casi igual.

¿Por qué? Mira el dibujo. La mitad de arriba es **el espejo** de la de abajo: cuestan exactamente lo mismo.

Con cuatro hilos se acabaría la suerte. A los dos del centro les tocaría casi todo lo negro. El reparto fila a fila no depende de la suerte, y por eso es el que se queda en el programa.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python con NumPy | Julia |
|---|---|---|---|
| Un turno | `x * x - y * y + cx` | `z * z + c` | `z^2 + c` |
| Dejar de contar a los que se van | Una máscara y `select` | Una máscara y `np.where` | Un `break` en cada punto |
| Parar cuando no queda nadie | `any(dentro)` | Aquí no lo hace: da siempre las 200 | El mismo `break` |
| Repartir entre núcleos | `parallelize` | Cuesta | `Threads.@threads` |
:::

## Conexiones

- Los ocho carriles que esperan al más lento son los hilos de brazos cruzados del [capítulo 16](16-hilos.md), en pequeño.
- Cada punto por su cuenta y sin escribir en el sitio de otro: es el programa perfecto para la GPU del [capítulo 20](20-gpu.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/capitulos/rayos","texto":"Otro dibujo que sale solo de hacer cuentas: un trazador de rayos."},
{"libro":"sage","ruta":"/capitulos/preparador","texto":"Un lenguaje donde los complejos y las cuentas exactas vienen de serie."},
{"libro":"julia","ruta":"/capitulos/paralelismo","texto":"El mismo reparto entre núcleos, en Julia."}
]}
```

## Y hasta aquí

Empezamos con un programa de Python que casi era de Mojo. Desde entonces has visto de quién es cada dato, quién lo presta y cuándo muere. Has hecho tus propios tipos. Has llenado carriles, repartido hilos y mirado qué hay cerca y qué hay lejos. Has cruzado a Python y has vuelto.

Si te quedas con una sola cosa, que sea el orden: **primero que funcione, después medir, y solo entonces correr.** Y guarda siempre la versión lenta, que es la que sabe la verdad.

Mojo es un lenguaje joven y cambia deprisa. Este libro usa la versión 1.3. Si algo no te compila, mira primero si ha cambiado de nombre o de sitio, como `parallelize`. Lo que hay debajo, los bytes, los dueños, los carriles, no caduca.

## Ejercicios

1. **A mano.** Juega con c = −2 y con c = 0,5. ¿Se escapan? ¿En qué turno pasan de 2?

2. **Más turnos.** Cambia `TOPE` de 200 a 1000. ¿Qué le pasa al tiempo? ¿Y a lo negro, crece o mengua?

3. **Acércate.** El dibujo va de −2,2 a 1 y de −1,2 a 1,2. Cambia los números para ver la zona de −0,8 a −0,7 y de 0,05 a 0,125. ¿Por qué hay que subir también el tope?

4. **La mitad gratis.** La imagen es simétrica. ¿Cómo ahorrarías la mitad de las cuentas?

5. **Doble ración.** Consigue los 16 carriles del apartado 5 cambiando una sola línea del programa. ¿Por qué 960 es un ancho cómodo?

::::{div}
:class: afondo
6. **Los primos de Mandelbrot.** Si en lugar de empezar en 0 y sumar el punto, **empiezas en el punto** y sumas siempre el mismo número, sale otro dibujo: un conjunto de Julia. Haz la versión en letras con (−0,8; 0,156).

7. **Con menos decimales.** Con `Float32` cabrían el doble de carriles. ¿Qué se pierde? ¿Cuándo se notaría?
::::

## Solucionario

1. Con −2: 0, −2, 2, 2, 2… Llega justo a 2 y **no se escapa**: hay que pasarse. Con 0,5: 0; 0,5; 0,75; 1,0625; 1,63; 3,15… **Se escapa** en el turno 5.
2. Tarda bastante más, porque cada punto negro cuesta ahora 1000 turnos y no 200. Lo negro **mengua** un poco: algunos que aguantaban 200 no aguantan 1000.
3. `cx = -0.8 + 0.1 * …` y `cy = 0.125 - 0.075 * …`. Cerca del borde, los puntos tardan más en decidirse. Con un tope bajo, se pintarían de negro muchos que no lo son.
4. Calcula las filas de la 0 a la 359 y copia cada una en su espejo: la fila `f` va a la `ALTO - 1 - f`.
5. `comptime CARRILES = 2 * simd_width_of[DType.float64]()`. 960 se puede dividir entre 8 y entre 16, así que no hay resto.

::::{div}
:class: afondo
6. Cambia el principio de `vueltas` y lo que se suma. Con x de −1,6 a 1,6 y 70 columnas:

   ```text
   def julia(x0: Float64, y0: Float64, tope: Int) -> Int:
       var x = x0
       var y = y0
       for n in range(tope):
           if x * x + y * y > 4:
               return n
           var nuevo = x * x - y * y - 0.8
           y = 2 * x * y + 0.156
           x = nuevo
       return tope
   ```

7. Precisión. `Float32` tiene unas 7 cifras buenas, y `Float64`, unas 16. En la imagen entera no se nota a simple vista. Al acercarte mucho, dos puntos vecinos acabarían siendo **el mismo número**, y el dibujo saldría a cuadros.
::::
