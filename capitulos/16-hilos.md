---
title: Varios hilos
subtitle: Dos porteros y una sola pizarra
---

:::{note} Un capítulo A fondo
Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **repartir el trabajo es fácil; lo difícil es que dos no escriban a la vez en el mismo sitio**.
:::

## Punto de partida

Un local tiene dos puertas y un portero en cada una. Hay que saber cuánta gente ha entrado, y solo hay una pizarra.

Entra alguien por la puerta A. El portero mira la pizarra: 41. Hace la cuenta: 42. Y va a escribirlo.

Pero justo entonces entra alguien por la B. El otro portero ha mirado la pizarra un segundo antes, y también ha visto 41. También escribe 42.

Han entrado dos personas y la pizarra solo ha subido uno. Los dos lo han hecho todo bien.

## La pregunta

Tu ordenador tiene varios **núcleos**, y cada uno puede llevar su propio trabajo. A cada trabajo en marcha se le llama **hilo**.

¿Cómo se reparte la faena entre varios? ¿Y cómo se evita lo de la pizarra?

## La idea

| El local | En Mojo |
|---|---|
| Un portero | Un **hilo** |
| Repartir las puertas | `parallelize(trozo, 8)` |
| Los dos miran 41 y escriben 42 | Una **carrera**: se pierde una suma |
| Que cada uno cuente en su libreta | Una casilla por hilo, y sumarlas al final |

## Construcción

### 1 · Ocho trozos, dos hilos

Vamos a contar los números primos que hay hasta 400 000. Es mucho trabajo, y se parte bien: que cada trozo mire 50 000 números.

:::{note} Hace falta una instalación más
`parallelize` no viene en la biblioteca básica de Mojo 1.3. Está en el paquete `max`, de los mismos autores: `pip install max`. En tutoriales antiguos verás `from algorithm import parallelize`. Ya no está ahí.
:::

```{literalinclude} ../programas/16-hilos-1.mojo
:language: text
```

```text
[5133, 4459, 4256, 4136, 4060, 3953, 3980, 3883]
33860
```

`parallelize(trozo, 8)` llama a `trozo(0)`, `trozo(1)`… hasta `trozo(7)`, y los reparte entre los hilos que haya. Cuando sigue la línea de debajo, **están todos hechos**.

Fíjate en `parte`: tiene ocho casillas, y cada trozo escribe **solo en la suya**. Nadie se cruza con nadie.

:::{tip} Predice
Mi ordenador tiene dos núcleos. Uno detrás de otro, los ocho trozos tardan 31 ms. Con dos hilos, ¿tardarán la mitad?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/16-hilos.json","tipo":"hilos","titulo":"Quién hace qué, y cuándo","etiqueta":"1 · Repartir","idea":"Los tiempos son de verdad: cada trozo apuntó en qué hilo estaba, y a qué hora empezó y acabó. Vino es un hilo; azul, el otro.",
"notas":[
"Un solo hilo hace los ocho trozos: {uno}. Mira los anchos. El trozo 7 tarda casi el triple que el 0, porque los números grandes cuestan más de comprobar.",
"Dos hilos. Al vino le han tocado del 0 al 3, y al azul, del 4 al 7. Tardan {dos}, no la mitad. El vino, con los fáciles, acaba y se queda **{libre} de brazos cruzados**.",
"El tercer número pide ocho encargos sueltos, y cada hilo coge el siguiente en cuanto acaba. Ahora sí van los dos llenos hasta el final: {tres}, casi la mitad."]}
```

De 31,1 a 16,6 ms. El programa es el mismo. Lo que ha cambiado es **el reparto**.

Cuando los trozos no cuestan lo mismo, más vale hacer bastantes y pequeños que dos muy grandes.

### 2 · La pizarra

Otro encargo. Una lista tiene un millón de notas, y hay que contar los aprobados. Dos hilos, media lista cada uno, y un solo contador.

:::{tip} Predice
Primero se cuentan las dos mitades una detrás de otra: 545 454 aprobados. ¿Qué saldrá con las dos a la vez?
:::

```{literalinclude} ../programas/16-hilos-2.mojo
:language: text
```

```text
una detrás de otra: 545454
las dos a la vez:   365188
```

Faltan 180 000 aprobados. Y no ha habido ningún error.

`aprobados += 1` parece una sola cosa, pero son tres: **leer** el número, **sumarle** uno y **escribirlo**. Entre leer y escribir cabe otro hilo.

He puesto dos hilos a sumar en el mismo contador, apuntando cada lectura y cada escritura con su hora. Este es un rato de verdad:

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/16-carrera.json","tipo":"carrera","titulo":"Los dos han leído lo mismo","etiqueta":"2 · La carrera","idea":"Cada paso es una lectura o una escritura, en el orden en que ocurrieron. Todo esto pasa en menos de 200 nanosegundos."}
```

A esto se le llama **carrera** (en inglés, *data race*). Y tiene algo peor que dar mal el resultado.

He ejecutado el programa cien veces. La que más se equivocó contó 291 353. Pero **21 veces dio el número correcto**.

Piénsalo. Lo pruebas en tu casa, sale bien, lo entregas. Y falla el martes.

:::{warning}
Mojo 1.3 compila este programa sin decir nada. En el capítulo 6 vimos que no te deja prestar algo para cambiarlo a dos sitios a la vez. Aquí se le escapa. Rust, en cambio, no lo compila. En Mojo, de momento, te toca vigilarlo a ti.
:::

### 3 · Una libreta por portero

La solución no es correr menos. Es que nadie comparta la pizarra.

Cada hilo cuenta en su propia variable, `mios`, y al acabar apunta el total en **su** casilla. Las casillas se suman al final, cuando ya no corre nadie.

```{literalinclude} ../programas/16-hilos-3.mojo
:language: text
```

```text
[272729, 272725] 545454
```

¿Te suena? Es lo que hicimos con los carriles en el capítulo 14: varias sumas parciales, y juntarlas al final. Cambia quién las hace.

### 4 · ¿Y si no hay más remedio que compartir?

Existe un contador que hace las tres cosas de golpe, sin que nadie se cuele. Se llama **atómico**:

```text
from std.atomic import Atomic

var aprobados = Atomic[Int64](0)
_ = aprobados.fetch_add(1)
print(aprobados.load())
```

Siempre da 545 454. Pero mira lo que cuesta:

| Contar un millón de notas | Tarda | ¿Está bien? |
|---|---:|---|
| Un solo hilo | 0,5 ms | Sí |
| Dos hilos, una pizarra | | A veces |
| Dos hilos, contador atómico | 11 ms | Sí |
| Dos hilos, cada uno su cuenta | 0,5 ms | Sí |

El atómico tarda **veinte veces más** que un solo hilo. Los dos se pasan el rato pidiéndose la pizarra.

Y hay otra sorpresa: con cada uno su cuenta está bien, pero **no se gana nada**. Mirar una nota es tan rápido que el tiempo no se va en contar, sino en traer las notas. Lo vemos en el capítulo que viene.

### 5 · Cuándo no merece la pena

Poner en marcha los hilos también cuesta. En mi ordenador, `parallelize` con dos trozos que no hacen nada tarda unos **24 µs**.

En ese tiempo, un solo hilo suma más de cuarenta mil números. Así que, con una lista corta, repartir es perder.

| Reparte si… | No repartas si… |
|---|---|
| Cada trozo da trabajo de verdad, como los primos | Es una cuenta corta |
| Los trozos no se necesitan entre sí | Cada uno espera al anterior |
| Cada trozo escribe en su sitio | Todos escriben en el mismo |

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| Repartir | `parallelize` | `ThreadPoolExecutor` | `thread::scope` |
| Contar primos con dos hilos | La mitad de tiempo | Lo mismo que con uno | La mitad de tiempo |
| Si dos escriben en el mismo sitio | Compila, y sale mal | Puede salir mal | No compila |

En el Python de siempre, los hilos se turnan: solo uno ejecuta código a la vez. Lo he probado con primos hasta 100 000: 88 ms con un hilo y 91 con dos. Hay versiones de Python sin esa limitación, pero no es la que se instala por defecto. Lo de Rust lo digo por cómo funciona; no lo he medido.
:::

## Conexiones

- «Muchos para mirar, o uno para cambiar» es la regla del [capítulo 6](06-prestar.md). Aquí se ve qué pasa cuando se rompe.
- Trozos que no dependen unos de otros: es la misma pregunta que para [vectorizar](15-vectorizar.md). Y se pueden juntar las dos cosas: hilos por fuera, carriles por dentro.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/capitulos/hilos","texto":"El compilador que no te deja compartir la pizarra."},
{"libro":"go","ruta":"/capitulos/carreras","texto":"La misma carrera, con un detector que la encuentra."},
{"libro":"julia","ruta":"/capitulos/paralelismo","texto":"Todas las maneras en que dos hilos se pueden cruzar."},
{"libro":"cpp","ruta":"/capitulos/hilos","texto":"Hilos, cerrojos y atómicos, uno a uno."}
]}
```

## La grieta

Contar un millón de notas tarda lo mismo con un hilo que con dos. He dicho que el tiempo se va en **traer** las notas.

¿Traerlas de dónde? ¿No estaban ya en la memoria?

## Ejercicios

1. **A mano.** El contador vale 10. El hilo A lee. El hilo B lee. A escribe. B escribe. A lee y escribe. ¿Cuánto vale al final? ¿Cuántas sumas se han perdido?

2. **¿Hay carrera?** Dos hilos trabajan a la vez. ¿En qué casos hay peligro?
   - Los dos leen la misma lista y nadie la cambia.
   - Uno escribe en `parte[0]` y el otro en `parte[1]`.
   - Uno cambia `total` mientras el otro lo lee.

3. **El reparto.** Seis trabajos tardan 1, 1, 1, 1, 4 y 4 minutos. Dos personas. ¿Cuánto tardan si una hace los tres primeros y la otra los tres últimos? ¿Y si cada una coge el siguiente en cuanto acaba?

4. **La nota más alta.** Escribe un programa que busque el mayor de una lista de un millón con dos hilos y sin carreras. ¿Qué guarda cada hilo en su casilla?

5. **La prueba.** Un compañero dice: «lo he ejecutado diez veces y siempre sale bien, no hay carrera». ¿Qué le contestas?

6. **El techo.** Un programa tarda 10 segundos. De ellos, 2 no se pueden repartir. ¿Cuánto tardará, como poco, con cuatro núcleos? ¿Y con mil?

## Solucionario

1. A y B leen 10. A escribe 11, y B escribe 11. Después A lee 11 y escribe **12**. Son tres sumas y el contador ha subido dos: se ha perdido **una**.
2. Solo en el tercero. Leer a la vez no molesta a nadie, y las casillas distintas no se pisan.
3. De la primera manera, una acaba en 3 minutos y la otra en 1 + 4 + 4 = **9**. Cogiendo el siguiente al acabar: cada una hace dos cortos y uno largo, **6** minutos.
4. Cada hilo guarda el mayor **de su mitad**:

   ```text
   def mitad(k: Int) {imm notas, mut parte}:
       var mayor = notas[k * 500_000]
       for i in range(k * 500_000, (k + 1) * 500_000):
           mayor = max(mayor, notas[i])
       parte[k] = mayor

   parallelize(mitad, 2)
   print(max(parte[0], parte[1]))
   ```

5. Que diez veces no demuestran nada. El programa del apartado 2 sale bien una de cada cinco veces, y está mal. Hay que mirar el código: ¿dos hilos escriben en el mismo sitio?
6. Con cuatro: 2 + 8 / 4 = **4 segundos**. Con mil, algo más de **2**. La parte que no se reparte pone el techo.
