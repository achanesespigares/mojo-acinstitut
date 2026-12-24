---
title: "Proyecto: las palabras del Quijote"
subtitle: ¿Qué palabra usa más Cervantes?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Coge un libro gordo y un lápiz. Vas palabra por palabra, y por cada una haces una rayita en su ficha. Si es nueva, abres ficha.

Con el *Quijote* son 383 633 rayitas. A una por segundo, sin dormir, más de cuatro días.

## La pregunta

¿Cuál es la palabra que más usa Cervantes? ¿Cuántas veces sale Sancho? ¿Y cuántas palabras distintas hay?

Ya no hay capítulo que te diga qué herramienta toca. Primero, que funcione. Después, **medir**. Y solo entonces, correr.

## La idea

| Con lápiz | En Mojo | De qué capítulo |
|---|---|---|
| Abrir el libro | `open` y `read` | Nuevo |
| Ver dónde empieza y acaba cada palabra | Mirar los bytes | 3 |
| Las fichas | Un `Dict` | 10 |
| Ordenarlas | Un `struct` y `sort` | 9 y 10 |
| ¿En qué se me va el tiempo? | Medir por etapas | 13 |

Hay que fijar las reglas antes de empezar:

- Una **palabra** son letras seguidas. Lo demás la corta: espacios, comas, rayas, números.
- Mayúsculas y minúsculas cuentan igual. Las tildes, no: `el` y `él` son dos palabras.
- Se ordenan de más a menos y, si empatan, por orden alfabético.

El texto está en `textos/quijote.txt`, en el [repositorio del libro](https://github.com/achanesespigares/mojo-acinstitut/blob/main/textos/quijote.txt). Es de dominio público, y la transcripción viene de [Project Gutenberg](https://www.gutenberg.org/ebooks/2000). Los libros de C, C++, Rust, Go y Haskell de esta colección usan el mismo, así que **tiene que salir lo mismo**.

## Construcción

### 1 · ¿Dónde acaba una palabra?

En la memoria no hay letras, hay números: los **bytes**. La `a` es el 97 y la `z`, el 122. Hasta ahí, fácil.

Pero la `é` no cabe en un byte. Ocupa dos: el 195 y otro. La `ñ`, igual. El 195 es el aviso de que viene una letra especial, y entonces hay que avanzar de dos en dos.

:::{tip} Predice
«¡Él, SEÑOR!» tiene 11 caracteres. ¿Cuántos bytes serán? El `¡` también ocupa dos.
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/21-corte.json","tipo":"corte","titulo":"Cortar un texto en palabras","etiqueta":"1 · Los bytes","idea":"Arriba, la letra. En la caja, su byte. El punto es la segunda mitad de una letra de dos bytes."}
```

Dos marcadores, `i` y `j`. `i` se queda donde empieza la palabra y `j` avanza mientras haya letras. Cuando se para, la palabra es lo que hay entre los dos.

### 2 · El programa entero

```{literalinclude} ../programas/21-quijote-1.mojo
:language: text
```

```text
383633 palabras, 22943 distintas
20769 que
18410 de
18272 y
10492 la
9876 a
8285 en
8265 el
6346 no
4769 los
4752 se
```

Gana **que**. Sale lo mismo que en los otros cinco libros.

Reconoces casi todo: `with open` cierra el archivo al acabar, como en Python. `veces.get(p, 0) + 1` es el contador del capítulo 10. Y `return veces^` entrega el diccionario sin copiarlo, como en el 7.

Busca las que quieras:

```{anywidget} ../widgets/buscador.mjs
{"archivo":"datos/medidas/21-palabras.txt","titulo":"¿Cuántas veces sale…?","etiqueta":"Las 22 943 palabras","idea":"La lista la ha escrito el programa. Prueba con y sin tilde.","prueba":["quijote","sancho","dulcinea","rocinante","él","barcelona","ordenador"]}
```

### 3 · ¿Dónde se va el tiempo?

Funciona. Ahora, a medir: 60 ms en total.

:::{tip} Predice
El programa hace cuatro cosas: leer el archivo, pasarlo a minúsculas, contar y ordenar. ¿Cuál tarda más?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/21-etapas.json","tipo":"etapas","titulo":"Cuatro versiones del mismo programa","etiqueta":"3 y 4 · Medir y cambiar","idea":"Cada barra es una versión, partida en sus cuatro etapas. Avanza con el texto de abajo.",
"notas":[
"La sorpresa: lo que más tarda es **pasar a minúsculas**. 34 de los 60 ms, más de la mitad. Contar, que parecía lo gordo, se lleva 19.",
"Las minúsculas, con carriles: de 34 ms a **0,25**. La franja casi no se ve. El programa entero baja a 24.",
"Sin copiar cada palabra: contar pasa de 18 a 14 ms. En total, 19.",
"Con dos hilos: unos 18 ms de mediana. Pero entre 15 y 22 según la vez. No es una mejora de la que te puedas fiar."]}
```

Yo habría apostado por contar. Habría pasado la tarde afinando el diccionario, para ganar unos milisegundos, con el problema de verdad en una línea que ni miraba: `.lower()`.

Por eso se mide **antes**.

### 4 · Tres cambios

**Minúsculas con carriles.** `lower` sirve para cualquier idioma del mundo, y eso cuesta. Nosotros solo necesitamos español: a las mayúsculas, sumarles 32. Es el mismo trabajo para todos los bytes, así que caben 64 a la vez.

```{literalinclude} ../programas/21-quijote-2.mojo
:language: text
```

`simple` y `doble` son máscaras, como las del [capítulo 14](14-simd.md). `simple` marca de la A a la Z. `doble`, la segunda mitad de una letra con tilde, que se reconoce porque el byte **previo** es un 195 (en el programa, `0xC3`). Por eso se leen dos tandas, una corrida un sitio.

De 34 ms a 0,25. Más de **cien veces** menos.

**Sin copiar palabras.** La línea `String(texto[byte=i:j])` fabrica un texto nuevo por cada palabra: 383 633 textos. No hacen falta. La palabra **ya está** en el libro, así que basta con decir dónde empieza y dónde acaba. Eso es un `StringSpan`: un trozo prestado, sin copia.

```text
def cuenta_palabras(texto: StringSpan) raises -> Dict[StringSpan[texto.origin], Int]:
```

El tipo dice algo más: `texto.origin`. Las fichas están hechas de trozos **de ese texto**, y Mojo no dejará que el texto muera antes que ellas. Son los préstamos del [capítulo 6](06-prestar.md), haciendo guardia.

**Dos hilos.** Medio libro cada uno, cada cual con sus fichas, y juntarlas al final. Está bien hecho y da el resultado correcto. Pero unas veces gana 3 ms y otras los pierde: hay que poner en marcha los hilos y luego juntar 16 000 fichas. Más código, más cosas que pueden fallar, y nada seguro a cambio.

Así que **lo he quitado**. Saber no poner algo también es programar deprisa.

### 5 · El susto

Con la primera versión de las minúsculas salió esto:

```text
383633 palabras, 22943 distintas
...
8264 el
```

El total, bien. Las distintas, bien. Pero `el` sale 8264 veces, y tenían que ser 8265. Falta **uno**.

¿Lo ves? Como cada tanda mira el byte de antes, empecé en el segundo. Y el primero se quedó sin tocar. El primer byte del *Quijote* es la E de «**E**l ingenioso hidalgo». Seguía en mayúscula, el programa no la reconocía como letra, y contó una palabra `l`.

De ahí las tres últimas líneas de `minusculas`.

Un error entre 383 633, en un resultado que parecía perfecto. Lo cacé porque tenía **la versión lenta** para comparar. Cuando aceleres algo, no tires la versión lenta: es tu examen.

### 6 · ¿Y los demás?

El programa entero, desde que arranca hasta que escribe:

| | Tarda |
|---|---:|
| Python, con `Counter` | 115 ms |
| Mojo, la primera versión | 65 ms |
| Mojo, la última | 28 ms |
| Rust, el del libro de Rust | 28 ms |
| C, el del libro de C | 24 ms |

Los cinco escriben lo mismo. Mojo queda junto a Rust, y C va un poco por delante, con una tabla hecha a mano para esto. La versión de Python tiene siete líneas y se escribe en cinco minutos: para hacerlo **una vez**, gana ella.

Medianas de 41 ejecuciones, con Mojo 1.3, Python 3.13, Rust 1.97 y GCC 13.3, en un Intel Xeon a 2,3 GHz.

::::{div}
:class: afondo
### 7 · La versión final

Este es el programa con los dos cambios que se quedan. El de los dos hilos está en `programas/21-quijote-4.mojo`, por si quieres mirarlo.

```{literalinclude} ../programas/21-quijote-3.mojo
:language: text
```
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| Leer | `open` y `read` | `open` y `read` | `fs::read_to_string` |
| Contar | `Dict` y `get` | `Counter` | `HashMap` y `entry` |
| No copiar palabras | `StringSpan` | Con textos, siempre copia | `&str` |
| Ordenar | `sort` con `va_antes` | `most_common` | `sort_by` |
:::

## Conexiones

- Cien palabras, de las casi 23 000, hacen **más de la mitad** del libro. Pasa en todos los idiomas, y se llama ley de Zipf.
- Lo de la versión lenta como examen vale para todo: es la idea de las **pruebas**.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"c","ruta":"/capitulos/palabras","texto":"El mismo encargo, con la tabla hash hecha a mano."},
{"libro":"rust","ruta":"/capitulos/palabras","texto":"De C a Rust, sin quitar ni añadir nada."},
{"libro":"go","ruta":"/capitulos/palabras","texto":"El Quijote, contado por gorrutinas."},
{"libro":"cpp","ruta":"/capitulos/palabras","texto":"Y con las piezas de la biblioteca de C++."}
]}
```

## La grieta

Aquí los carriles han hecho milagros en un sitio y los hilos no han servido de nada. El trabajo de verdad estaba en ir y venir a las fichas.

Falta un problema al revés: sin archivos, sin fichas, solo cuentas. Muchísimas. Y con premio, porque al final sale un dibujo.

## Ejercicios

1. **Las siguientes.** Cambia el programa para que escriba de la 11 a la 20.

2. **Una sola vez.** ¿Cuántas palabras salen una única vez en todo el libro? ¿Qué parte de las distintas son?

3. **La más larga.** Encuentra la palabra con más bytes. ¿Tiene más letras que ninguna otra, seguro?

4. **¿Y los números?** ¿Qué cambiarías en `largo_letra` para que «1605» contara como palabra?

5. **Otra vez el susto.** Alguien prueba `minusculas` solo con la frase «hola MUNDO», y sale bien. ¿Por qué no ha visto el fallo? ¿Qué frase habría probado tú?

6. **¿Merece la pena?** Contar y ordenar se llevan ahora 17 de los 19 ms. Si alguien te propone leer el archivo el doble de rápido (son 1,6 ms), ¿qué le dices?

## Solucionario

1. `for k in range(10, 20)`. Salen con (4275), por (3945), lo (3492), las (3486), le (3420), su (3388), don (2714), del (2536), me (2345) y como (2270).
2. **11 151**, casi la mitad de las distintas:

   ```text
   var unicas = 0
   for f in fichas:
       if f.veces == 1:
           unicas += 1
   ```

3. **bienintencionadamente**, con 21 bytes. No es seguro en general: una palabra con tildes gasta más bytes que letras. En este caso sí, porque no lleva ninguna y las demás tienen menos bytes, y nunca hay más letras que bytes.
4. Que devuelva 1 también entre el 48 y el 57, que son del `0` al `9`.
5. Porque su primera letra ya era minúscula. Hay que probar los **bordes**: una frase que empiece por mayúscula, una que acabe en tilde, una sola letra y un texto vacío.
6. Que se ganarían 0,8 ms de 19, un 4 %. Hay sitios mejores donde mirar.
