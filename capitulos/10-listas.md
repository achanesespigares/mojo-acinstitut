---
title: Listas, diccionarios y opcionales
subtitle: ¿Lo buscas por el sitio o por el nombre?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

En el cine, tu butaca es un **número**: fila 5, asiento 12. Vas directo. Pero si te preguntan dónde está sentada Ana, no hay más remedio que mirar las caras una por una.

En el guardarropa es al revés. Das un **nombre** y te traen el abrigo. No sabes en qué percha estaba, ni falta que te hace.

Y a veces das un nombre y te dicen: «aquí no hay nada a ese nombre». Eso también es una respuesta.

## La pregunta

¿Cómo se guardan muchos datos para encontrarlos por su sitio? ¿Y por su nombre? ¿Y qué se devuelve cuando no están?

## La idea

| La vida | En Mojo | Se busca por |
|---|---|---|
| El cine | `List[Int]` | El sitio, empezando en 0 |
| El guardarropa | `Dict[String, Int]` | La **clave** |
| «Aquí no hay nada» | `Optional[Int]` | |

Entre corchetes va el tipo de lo que hay dentro. Un `Dict[String, Int]` tiene textos por clave y enteros por valor.

## Construcción

### 1 · Una lista que crece

Ya has usado listas. Ahora mira qué pasa por dentro cuando se les añade algo.

:::{tip} Predice
¿Cuántas veces se mudará la lista de bloque?
:::

```{literalinclude} ../programas/10-listas-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-listas-1.json","titulo":"La lista se muda","etiqueta":"1 · Crecer","idea":"Sigue la letra del bloque. Cambia, pero no siempre.","monton":true,
"notas":{
"2":"Una lista con un número. En su bloque, el A, cabe justo uno.",
"3":"No cabe otro. Se pide un bloque más grande, el B, se copia lo que había y se devuelve el A.",
"4":"Otra vez lleno, y otra mudanza: al C. Esta vez se pide sitio de sobra.",
"5":"Ahora sí cabe. Nadie se muda.",
"6":"Escribe la lista."}}
```

Cada vez que se llena, el bloque nuevo es **el doble** de grande. He añadido veinte números a una lista vacía y se ha mudado con 1, 2, 3, 5, 9 y 17 elementos: los huecos han ido de 1 a 2, 4, 8, 16 y 32.

Parece un derroche y es un ahorro. Si creciera de uno en uno, para llegar a mil habría que mudarse mil veces. Doblando, bastan once.

Lo que más vas a usar:

| Orden | Qué hace |
|---|---|
| `v.append(5)` | Añade al final |
| `v.pop()` | Quita el último y te lo da |
| `len(v)` | Cuántos hay |
| `5 in v` | ¿Está? |
| `sort(v)` | Ordena |
| `v[0]` | El primero |

Dos cosas cambian respecto a Python:

- **No hay índices negativos.** El último no es `v[-1]`, sino `v[len(v) - 1]`. Si escribes `v[-1]`, no compila.
- Si pides un sitio que no existe, el programa **se para** y dice dónde: `index 10 is out of bounds, valid range is 0 to 2`. No se puede recoger con `try`.

### 2 · Por el nombre

```{literalinclude} ../programas/10-listas-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-listas-2.json","titulo":"Edades","etiqueta":"2 · Diccionarios","idea":"A la izquierda, las claves; a la derecha, los valores.",
"notas":{
"2":"Dos parejas de clave y valor.",
"3":"«Vic» no estaba. Se añade.",
"4":"«Ana» sí estaba. Se cambia su valor, y no aparece otra.",
"5":"Se pide por el nombre: {a}.",
"6":"Escribe la edad de Ana y cuántas parejas hay."}}
```

Fíjate en `def main() raises:`. Pedir una clave **puede fallar**, porque quizá no esté. Por eso `edad["Zoe"]` lanza un error, y hay que decir qué se hace con él, como en el capítulo 4.

Hay otra manera, sin errores: `edad.get("Zoe", 0)` quiere decir «dame la de Zoe y, si no está, un 0».

### 3 · Contar palabras

Con `get` y un cero se hace uno de los programas más útiles que existen.

:::{tip} Predice
La palabra «sol» sale dos veces. ¿Cuántas parejas habrá al final?
:::

```{literalinclude} ../programas/10-listas-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-listas-4.json","titulo":"¿Cuántas veces sale cada una?","etiqueta":"3 · Contar","idea":"Una línea hace todo el trabajo: lo que llevaba, o cero si es nueva, más uno.",
"notas":{
"2":"Tres palabras, una repetida.",
"3":"Un diccionario vacío.",
"4":["Coge {p}.","Coge {p}.","Otra vez {p}."],
"4fin":"No quedan.",
"5":["«sol» no estaba: `get` da 0, y 0 + 1 es 1.","«luna» tampoco.","«sol» sí estaba, con un 1. Pasa a 2."],
"6":"Escribe el recuento."}}
```

En el capítulo 21 haremos esto mismo con el Quijote entero.

### 4 · «Aquí no hay nada»

Una función busca un número en una lista y dice en qué sitio está. ¿Y si no está? Hay quien devuelve un -1. El problema es que -1 es un número como otro cualquiera, y alguien acabará sumándolo.

Mojo tiene un tipo para eso: **`Optional[Int]`**, que es un entero **o nada**. «Nada» se escribe `None`.

```{literalinclude} ../programas/10-listas-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-listas-3.json","titulo":"Puede que sí, puede que no","etiqueta":"4 · Optional","idea":"Dos búsquedas: una encuentra y la otra no.",
"notas":{
"9":"La lista donde vamos a buscar.",
"10":"Primera búsqueda: el {cual}.",
"11":"Segunda búsqueda: el {cual}.",
"2":"Prueba el sitio {i}.",
"2fin":"Se han acabado los sitios, y no ha aparecido.",
"3":["¿Está aquí? No.","¿Está aquí? Sí.","¿Está aquí? No.","¿Aquí? Tampoco."],
"4":"Devuelve el sitio. La función acaba aquí, sin mirar el resto.",
"5":"Devuelve `None`: no hay nada que decir.",
"12":"`if ocho` pregunta si hay valor. Sí.",
"13":"Se saca con `.value()`.",
"14":"`if not diez`: no hay valor. Entra.",
"15":"Y lo dice."}}
```

Lo bueno es que no se te puede olvidar. `ocho + 1` no compila, porque `ocho` no es un número: es un quizá. Antes de usarlo hay que abrirlo:

- `if ocho:` y dentro `ocho.value()`.
- `ocho.or_else(0)`, si te vale un valor de repuesto.

Lo que no hay que hacer es `.value()` sin preguntar. Si no hay nada, el programa se para.

::::{div}
:class: afondo
### 5 · Cómo encuentra a Leo sin buscarlo

El guardarropa tiene un truco. No busca tu nombre entre todos: **lo convierte en un número**, y el número le dice la percha.

```{literalinclude} ../programas/10-listas-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-listas-5.json","titulo":"De nombre a casilla","etiqueta":"5 · A fondo","idea":"Las 16 casillas son las de verdad, leídas de la memoria. Mira en cuál cae cada nombre.","tabla":true,
"notas":{
"2":"Una pareja. ¿Por qué ha ido a esa casilla? Mira la cuenta debajo de la tabla.",
"3":"Leo, a otra. No va detrás de Ana, sino donde dice su número.",
"4":"Y Vic.",
"5":"Y Pol.",
"6":"Para encontrar a Pol, se hace su cuenta y se va directo a su casilla. No se mira ninguna otra."}}
```

El número grande sale de mezclar las letras del nombre, siempre de la misma manera. Se llama **hash**. Luego se divide entre 16, y el resto es la casilla.

Con cuatro nombres da igual. Con un millón, una lista necesitaría mirar medio millón de media, y el diccionario va igual de directo.

¿Y si dos nombres caen en la misma casilla? Pasa. El segundo se pone en otra libre, siguiendo un orden fijo, y al buscar se comprueba el nombre. Para que no pase mucho, la tabla crece antes de llenarse.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | C++ |
|---|---|---|---|
| Lista | `List[Int]` | `list` | `std::vector<int>` |
| Diccionario | `Dict[String, Int]` | `dict` | `std::unordered_map` |
| El último | `v[len(v) - 1]` | `v[-1]` | `v.back()` |
| Pasarse de sitio | Se para | `IndexError` | Cualquier cosa |
| Puede no estar | `Optional[Int]` | `None`, sin avisar | `std::optional<int>` |
:::

## Conexiones

- Dentro de una lista puede haber lo que quieras: `List[Alumno]` es una clase entera.
- Si solo te importa si algo está o no, y no cuántas veces, existe `Set`, el conjunto. Se trae con `from std.collections import Set`.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/diccionarios","texto":"Los diccionarios, desde cero y más despacio."},
{"libro":"c","ruta":"/capitulos/hash","texto":"Una tabla hash hecha a mano, casilla a casilla."},
{"libro":"rust","ruta":"/capitulos/option","texto":"`Option`: el mismo quizá, y todo lo que se puede hacer con él."}
]}
```

## La grieta

`sort` ordena una lista de números y también una de textos. `print` escribe casi cualquier cosa. Una `List` admite lo que le des.

Yo, en cambio, cuando escribo una función, tengo que decir el tipo. Si hago `mayor(a: Int, b: Int)`, no me sirve para decimales. ¿Cómo se escribe una función que valga para muchos tipos, pero no para cualquiera?

## Ejercicios

1. **¿Lista, diccionario u opcional?**
   - Las temperaturas de cada día de la semana.
   - El precio de cada producto de una tienda.
   - El segundo apellido de una persona.

2. **¿Qué escribe?**

   ```text
   def main():
       var v: List[Int] = [5, 3, 8]
       v.append(1)
       var u = v.pop()
       sort(v)
       print(u, v, len(v))
   ```

3. **Mudanzas.** Una lista vacía va doblando su sitio: 1, 2, 4, 8… Si le añades 100 números, ¿cuántas veces pide bloque?

4. **Contar letras.** Cambia el programa del apartado 3 para que cuente las notas de una clase: `[7, 5, 7, 9, 5, 7]`. ¿Qué tipo tendrá el diccionario?

5. **El último, si lo hay.** Escribe `ultimo(v)`, que devuelve un `Optional[Int]`: el último elemento, o `None` si la lista está vacía.

::::{div}
:class: afondo
6. **A mano.** El número de «Leo» es 375 411 445 529 564 341. En binario, dividir entre 16 y quedarse con el resto es mirar las últimas cuatro cifras. Con lápiz: ¿basta con las últimas cuatro cifras **decimales** del número, 4341, para saber el resto entre 16? ¿Cuál es?
::::

## Solucionario

1. Las temperaturas, lista: importan el orden y el día. Los precios, diccionario: se buscan por el nombre. El segundo apellido, opcional: hay quien no tiene.
2. **1 [3, 5, 8] 3**. `pop` quita el 1 que se acaba de poner.
3. **Ocho**: con sitio para 1, 2, 4, 8, 16, 32, 64 y 128.
4. `Dict[Int, Int]`: las claves son las notas y los valores, cuántas veces salen.

   ```text
   def main():
       var notas: List[Int] = [7, 5, 7, 9, 5, 7]
       var veces: Dict[Int, Int] = {}
       for n in notas:
           veces[n] = veces.get(n, 0) + 1
       print(veces)
   ```

   Escribe `{7: 3, 5: 2, 9: 1}`.

5. Hay que preguntar antes de pedir el último:

   ```text
   def ultimo(v: List[Int]) -> Optional[Int]:
       if len(v) == 0:
           return None
       return v[len(v) - 1]
   ```

::::{div}
:class: afondo
6. Sí, porque 10 000 es múltiplo de 16 (625 · 16), y lo de delante no cambia el resto. 4341 entre 16 da 271 y sobran **5**. Es la casilla en la que está Leo.
::::
