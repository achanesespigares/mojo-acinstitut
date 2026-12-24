---
title: Dar un dato
subtitle: ¿Y si te lo regalo?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Vendes el coche. Firmas los papeles, das las llaves y vuelves a casa andando.

El coche es el mismo. No se ha fabricado otro ni se ha movido de donde estaba aparcado. Lo que ha cambiado es **un nombre en un papel**.

Desde ese momento, si le pasa algo es cosa del otro. Y tú ya no puedes cogerlo, aunque te acuerdes de la matrícula.

## La pregunta

Copiar deja dos. Prestar deja uno, y sigue siendo tuyo. ¿Cómo se dice «ahora es tuyo»?

## La idea

| El coche | En Mojo |
|---|---|
| Firmar los papeles | `a^` |
| El coche no se mueve | Los datos se quedan en su bloque |
| Ya no lo puedes usar | Usar `a` después no compila |
| Quien compra | Un argumento con `var` |

El signo `^` se pone detrás del nombre. Se lee «te lo doy».

## Construcción

### 1 · Cambiar de dueña

:::{tip} Predice
¿Cuántos bloques habrá en el montón: uno o dos?
:::

```{literalinclude} ../programas/07-dar-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-dar-1.json","titulo":"El mismo bloque, otra dueña","etiqueta":"1 · Dar","idea":"Mira la letra del bloque antes y después de la línea 3.","monton":true,
"notas":{
"2":"Tres números en el bloque A. Es de `a`.",
"3":"`a` se lo da a `b`. El bloque A no se ha movido; solo ha cambiado de quién es.",
"4":"`b` hace lo que quiere con él.",
"5":"Escribe la lista de `b`."}}
```

Dar cuesta lo mismo con tres números que con tres millones: solo pasan de una caja a otra los 24 bytes de la dirección.

### 2 · Lo dado, dado está

```{literalinclude} ../programas/07-dar-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-dar-2.json","titulo":"Volver a por el coche","etiqueta":"2 · Ya no es tuyo","idea":"`a` dio su lista en la línea 3. En la 5 quiere usarla.",
"traduce":"`a` no tiene ningún valor. Se creó en la línea 2, pero ya no hay nada dentro."}
```

La variable `a` no ha desaparecido: se ha quedado **vacía**. Si le das un valor nuevo, `a = [1, 2]`, puedes volver a usarla.

### 3 · Una función que se lo queda

En la puerta de la función se pone `var`. Quiere decir: «lo que entre aquí será mío».

```{literalinclude} ../programas/07-dar-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-dar-3.json","titulo":"Una función con var","etiqueta":"3 · Quedárselo","idea":"Al acabar la función, ¿qué pasa con la lista?","monton":true,
"notas":{
"7":"La lista es de `a`.",
"8":"`a^`: se la da a `guarda`. Ahora la dueña es `notas`.",
"2":"Es suya, así que la puede cambiar sin pedir permiso.",
"3":"Devuelve cuántas hay, {cuantas}. La función se acaba y, con ella, la lista: el bloque se devuelve.",
"9":"Queda solo el número."}}
```

¿Y si quiero que la función se quede una, pero yo también? Entonces le das una copia: `guarda(a.copy())`. Lo decides tú, al llamar, y se ve.

### 4 · Una función que te lo da

Funciona también en el otro sentido. Quien crea la lista está dentro, y la da al salir.

```{literalinclude} ../programas/07-dar-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-dar-4.json","titulo":"Hecha dentro, usada fuera","etiqueta":"4 · Devolver","idea":"La lista nace en una función y sigue viva cuando la función ya no existe.","monton":true,
"notas":{
"7":"Se encarga la tabla del {n}.",
"2":"`v` crea la lista. Es suya.",
"3":"`return v^` se la da a quien ha llamado. La función se cierra, y el bloque A sigue ahí, ahora de `siete`.",
"8":"Escribe la tabla."}}
```

Sin el `^` no compila: `return v` querría copiarla, y las listas no se copian sin permiso.

### 5 · Las tres puertas

Ya las tienes todas. Lo que se pone delante del nombre dice qué va a pasar:

| En la puerta | Quiere decir | Después, tu dato |
|---|---|---|
| `notas: List[Int]` | Déjame mirar | Está igual |
| `mut notas: List[Int]` | Déjame cambiarlo | Es tuyo, y quizá ha cambiado |
| `var notas: List[Int]` | Dámelo, o dame una copia | Ya no lo tienes, si lo diste con `^` |

¿Cuál poner? La primera que te sirva, empezando por arriba.

::::{div}
:class: afondo
### 6 · Por qué no preguntarle al ordenador

Podrías pensar que esto lo podría hacer Mojo solo: que mire si `a` se usa después y, si no, que la dé en lugar de copiarla.

En parte lo hace. Pero si lo hiciera siempre en silencio, una línea añadida al final del programa, un inocente `print(a)`, convertiría un regalo en una copia de 80 megas, y nadie sabría por qué hoy va más lento.

Con `^` escrito, esa línea nueva da un error, y eres tú quien decide.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | C++ | Rust |
|---|---|---|---|
| Dar | `var b = a^` | `auto b = std::move(a);` | `let b = a;` |
| Usar `a` después | No compila | Compila, y está vacía o a saber | No compila |
| Copiar | `a.copy()` | `auto b = a;` | `a.clone()` |
| Lo que sale sin escribir nada | Un error | Una copia | Se da |

En Python no existe: todo se comparte.
:::

## Conexiones

- Dar es lo que hace que devolver una lista enorme desde una función sea gratis.
- Con un archivo abierto o una conexión pasa igual: hay cosas que no tiene sentido copiar, y solo se pueden dar.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/capitulos/mover","texto":"`std::move`: lo mismo, con menos vigilancia."},
{"libro":"rust","ruta":"/capitulos/propiedad","texto":"Donde dar es lo normal y copiar es lo raro."},
{"libro":"c","ruta":"/capitulos/malloc","texto":"Sin dueños: ¿a quién le toca devolver la memoria?"}
]}
```

## La grieta

En el apartado 3 se me ha escapado algo: «la función se acaba y, con ella, la lista: el bloque se devuelve».

¿Quién lo devuelve? Yo no he escrito nada. Y si la lista muere cuando nadie la va a usar, ¿cuándo es eso, exactamente? ¿Al acabar la función, o antes?

## Ejercicios

1. **¿De quién es?** Al final de este programa, ¿qué variables tienen lista?

   ```text
   def main():
       var c: List[Int] = [1, 2]
       var d = c^
       c = [5]
       print(c, d)
   ```

2. **Encuentra el error.** Y arréglalo de dos maneras.

   ```text
   def main():
       var notas: List[Int] = [7, 8]
       print(guarda(notas))
   ```

   `guarda` es la del apartado 3, con `var` en la puerta.

3. **Elige la puerta.** ¿Qué pondrías delante del argumento: nada, `mut` o `var`?
   - Una función que cuenta cuántas palabras hay en una lista.
   - Una que quita de una lista las palabras repetidas.
   - Una que recibe la lista de jugadores y monta con ella un equipo, que se la queda.

4. **Ordenar sin estropear.** Tienes esta función:

   ```text
   def ordena(var v: List[Int]) -> List[Int]:
       sort(v)
       return v^
   ```

   Escribe la llamada para que `a` se quede como estaba y `b` sea la ordenada. Y otra para que `a` quede ordenada sin hacer ninguna copia.

::::{div}
:class: afondo
5. **Cuántas copias.** En el ejercicio 4, ¿cuántos bloques del montón hay al final en cada caso?
::::

## Solucionario

1. Las dos. `d` tiene la primera, `[1, 2]`, y `c` una nueva, `[5]`. Escribe `[5] [1, 2]`.
2. `guarda` se queda lo que recibe, y `notas` no se copia sola. O se la das, `guarda(notas^)`, y ya no la tienes, o le das una copia, `guarda(notas.copy())`.
3. Contar: nada, solo mira. Quitar las repetidas: `mut`, cambia la tuya. El equipo: `var`, se la queda.
4. Con copia: `var b = ordena(a.copy())`. Sin copia: `a = ordena(a^)`. Se la das, la ordena y te la devuelve.

::::{div}
:class: afondo
5. Con copia, dos: el de `a` y el de `b`. Sin copia, uno: es el mismo todo el rato, y solo ha ido cambiando de dueña.
::::
