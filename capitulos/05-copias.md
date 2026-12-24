---
title: Valores y copias
subtitle: ¿Compartes el documento o mandas una copia?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Preparas un viaje con una amiga y tienes la lista de cosas que llevar.

Puedes **compartirle** el documento. Hay uno solo, y los dos lo veis. Si ella tacha el paraguas, desaparece también del tuyo.

O puedes mandarle una **copia**. Ahora hay dos listas. La suya es suya, y la tuya sigue como estaba.

Las dos cosas están bien. Lo que está mal es creer que has mandado una copia cuando has compartido el original.

## La pregunta

En Python, si `a` es una lista y escribes `b = a`, has compartido. Cambias algo en `b` y cambia en `a`. A todo el mundo le ha pasado alguna vez, y siempre un viernes.

¿Qué hace Mojo?

## La idea

| El viaje | En Mojo |
|---|---|
| Un dato pequeño, como la hora de salida | Se **copia** solo |
| La lista de cosas | No se copia sin permiso |
| «Te mando una copia» | `a.copy()` |
| Dónde está la lista | En el **montón**; en la caja solo va la dirección |

## Construcción

### 1 · Los números se copian

:::{tip} Predice
Sumamos uno a `b`. ¿Cambiará `a`?
:::

```{literalinclude} ../programas/05-copias-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copias-1.json","titulo":"Dos cajas, dos sietes","etiqueta":"1 · Números","idea":"`var b = a` no pone otro nombre a la misma caja: hace una caja nueva.",
"notas":{
"2":"Una caja con un {a}.",
"3":"Otra caja, con otro 7. Desde ahora no tienen nada que ver.",
"4":"`b` pasa a {b}. `a` ni se entera.",
"5":"Escribe los dos."}}
```

Copiar un número cuesta lo mismo que mirarlo, así que Mojo lo hace sin preguntar. Pasa igual con los decimales y con los `Bool`.

### 2 · Con una lista, pregunta

Ahora lo mismo, con una lista.

```{literalinclude} ../programas/05-copias-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copias-2.json","titulo":"¿Compartir o copiar?","etiqueta":"2 · Listas","idea":"El mismo programa, en Python, escribe `[10, 8, 9] [10, 8, 9]`: ha cambiado las dos.",
"traduce":"Una `List[Int]` no se copia sin que lo digas. Si quieres copiarla, usa `.copy()`; si quieres dársela, usa `^`."}
```

Python **comparte** y no dice nada. Mojo se para y te hace elegir. En el mensaje completo vienen las dos opciones: copiarla, que es este capítulo, o darla, que es el 7.

### 3 · Con permiso

```{literalinclude} ../programas/05-copias-3.mojo
:language: text
```

:::{tip} Predice
Mira el recuadro del montón. ¿Cuántas listas habrá al final?
:::

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copias-3.json","titulo":"Dos listas de verdad","etiqueta":"3 · copy","idea":"En la caja de una lista no están los números. Está la dirección del sitio donde viven.","monton":true,
"notas":{
"2":"Los tres números van al montón, al bloque A. En la caja `a` queda la dirección.",
"3":"`copy` pide otro bloque, el B, y copia allí los números. `b` guarda la dirección del nuevo.",
"4":"Cambia el primero de `b`. Solo se toca el bloque B.",
"5":"Dos listas distintas."}}
```

Aquí está la respuesta que te debía desde el capítulo 2. Una lista de tres números y una de tres millones ocupan lo mismo en su caja: **24 bytes**. En ellos cabe una dirección, cuántos elementos hay y para cuántos hay sitio.

Los elementos viven en otra parte de la memoria, que se llama **montón**. Allí se pide el espacio que haga falta, y luego hay que devolverlo.

Por eso hay que elegir. Copiar la caja es copiar 24 bytes. Copiar la lista es pedir otro bloque y copiar todos los elementos.

### 4 · Los textos, a medio camino

```{literalinclude} ../programas/05-copias-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copias-4.json","titulo":"Un texto se puede copiar sin más","etiqueta":"4 · Textos","idea":"`var b = a` funciona con un `String`, y al cambiar uno no cambia el otro.",
"notas":{
"2":"Un texto: {a}.",
"3":"Se copia, sin pedir permiso.",
"4":"Se añade algo a `b`, que ahora es {b}.",
"5":"`a` sigue siendo {a}."}}
```

El resultado es el de una copia, como con los números. Quien hizo los textos de Mojo decidió que se pudieran copiar solos, y quien hizo las listas, que no. Cuando hagas tus propios tipos, en el capítulo 9, lo decidirás tú.

### 5 · ¿Tanto cuesta?

He medido lo que se tarda en copiar una lista de diez millones de decimales, 80 megas, y lo que se tarda en mirarla sin copiar:

| | Tarda |
|---|---:|
| Copiar la lista entera | 12 ms |
| Mirarla donde está | Menos de una millonésima de segundo |

Medido con Mojo 1.3 en un Intel Xeon a 2,3 GHz; mediana de quince veces.

Doce milisegundos no son nada. Pero si pasa sin que lo sepas, dentro de un bucle de mil vueltas, son doce segundos.

::::{div}
:class: afondo
### 6 · La copia perezosa

He dicho que los textos se copian solos. No es del todo así, y tiene gracia.

Con un texto largo, `var b = a` no copia las letras: los dos miran al mismo sitio. La copia de verdad se hace la primera vez que alguien **cambia** uno de los dos. Mientras nadie toque nada, da igual que haya uno o dos, y la copia sale gratis.

```text
var a = "hola a todos, esto es un texto bastante largo de verdad"
var b = a
print(Int(a.unsafe_ptr()) == Int(b.unsafe_ptr()))
b += "!"
print(Int(a.unsafe_ptr()) == Int(b.unsafe_ptr()))
```

Escribe `True` y después `False`. Se llama **copiar al escribir**, y lo usa también tu sistema operativo.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| `b = a`, con números | Copia | Comparte, pero no se nota: un número no cambia | Copia |
| `b = a`, con una lista | No compila | **Comparte** | La **da**: `a` ya no se puede usar |
| Copiar una lista | `a.copy()` | `a.copy()` | `a.clone()` |
:::

## Conexiones

- En Python, el mismo susto aparece con las listas dentro de listas: `copy` copia solo la de fuera.
- Saber cuándo se copia es saber dónde se va el tiempo. En el capítulo 17 volveremos a esto.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/listas-a-fondo","texto":"El otro reparto: cuando dos nombres son la misma lista."},
{"libro":"c","ruta":"/capitulos/malloc","texto":"El montón a mano: pedir memoria, y acordarse de devolverla."},
{"libro":"cpp","ruta":"/capitulos/copiar","texto":"Donde `b = a` copia la lista entera sin avisar."}
]}
```

## La grieta

Ya no hay sustos, pero hemos pagado un precio: para cada cosa, una copia.

Si tengo una lista de un millón de notas y quiero una función que me diga la suma, no quiero copiarla. Ni regalarla. Solo quiero que la función **la mire un momento** y me la deje donde estaba.

## Ejercicios

1. **¿Qué escribe?** Sin ejecutarlo.

   ```text
   def main():
       var i = 3
       var j = i
       var k = j
       j = 10
       print(i, j, k)
   ```

2. **Con lista.** ¿Y este?

   ```text
   def main():
       var x: List[Int] = [1, 2]
       var y = x.copy()
       x[0] = 9
       print(x, y)
   ```

3. **Cuántos bloques.** Tienes una lista `a` y haces tres copias, `b`, `c` y `d`. ¿Cuántas cajas hay? ¿Y cuántos bloques en el montón?

4. **En Python.** ¿Qué escribiría el ejercicio 2 en Python si, en lugar de `y = x.copy()`, pusiera `y = x`?

5. **¿Compartir o copiar?** Di qué harías en cada caso.
   - Una función que calcula la media de una lista enorme.
   - Guardar cómo estaba el tablero antes de probar una jugada.
   - Dos personas que rellenan a la vez la misma lista de la compra.

## Solucionario

1. **3 10 3**. Son tres cajas. `k` copió el 3 que había en `j` en ese momento, y lo que le pase después a `j` ya no le importa.
2. **[9, 2] [1, 2]**. Se cambia `x`, y `y` guarda la copia de antes.
3. Cuatro cajas y cuatro bloques, uno para cada lista.
4. `[9, 2] [9, 2]`: sería una sola lista con dos nombres.
5. La media no cambia nada: ni copiar, solo mirar (capítulo 6). El tablero, copiar: quieres el de antes, pase lo que pase después. La lista de la compra, compartir.
