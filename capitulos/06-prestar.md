---
title: Prestar y cambiar
subtitle: ¿Me dejas tus apuntes?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Un compañero te pide los apuntes. Hay dos maneras de decir que sí.

Una: «míralos, pero no me los pintes». Los lee, aprende lo que sea y te los devuelve igual.

La otra: «toma, y si ves algo mal, corrígelo». Confías en él. Cuando te los devuelve, son tus apuntes, pero han cambiado.

En ninguna de las dos has hecho fotocopias. Y en ninguna han dejado de ser tuyos.

Eso sí: puedes dejar que los **lean** diez a la vez. Que los **corrijan** dos a la vez, no. Acabaríais con un lío.

## La pregunta

Si le doy una lista a una función, ¿cómo le digo si puede tocarla o no?

## La idea

| Los apuntes | En Mojo |
|---|---|
| «Míralos, no los pintes» | `notas: List[Int]`, sin nada más |
| «Corrígelos» | `mut notas: List[Int]` |
| Siguen siendo tuyos | La **dueña** no cambia |
| Leer, muchos; corregir, uno | La regla que vigila el compilador |

`mut` viene de *mutable*, la palabra del capítulo 2: que se puede cambiar.

## Construcción

### 1 · Solo para mirar

:::{tip} Predice
¿Se pedirá otro bloque del montón al llamar a `total`?
:::

```{literalinclude} ../programas/06-prestar-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-prestar-1.json","titulo":"Una función que mira","etiqueta":"1 · Mirar","idea":"Dos nombres, `clase` y `notas`, y un solo bloque. Fíjate en de quién es.","monton":true,
"notas":{
"9":"Tres notas, en el bloque A. Es de `clase`.",
"10":"Se llama a `total`. `notas` apunta al mismo bloque: no se ha copiado nada. Y sigue siendo de `clase`.",
"2":"Una caja para ir sumando.",
"3":["Coge la primera nota: {n}.","Coge la siguiente: {n}."],
"3fin":"No quedan más.",
"4":"La suma va por {suma}.",
"5":"Devuelve {t}. El préstamo se acaba, y la lista está como estaba.",
"11":"Escribe la lista y la suma."}}
```

Es lo normal en Mojo: si no dices nada, lo que entra en una función **se presta para mirar**. Da igual que la lista tenga tres notas o tres millones, porque no se copia.

Si la función intenta cambiarla, por ejemplo con `notas[0] = 0`, el programa no compila. Es la misma regla que viste con la nota del examen en el capítulo 4.

### 2 · Para corregir

Con `mut` delante, sí puede.

```{literalinclude} ../programas/06-prestar-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-prestar-2.json","titulo":"Una función que corrige","etiqueta":"2 · mut","idea":"El mismo bloque, también prestado. Pero ahora con permiso para tocarlo.","monton":true,
"notas":{
"6":"Tres notas, de `clase`.",
"7":"Se prestan a `corrige`, con permiso para cambiarlas.",
"2":"Cambia la primera. Como el bloque es el mismo, `clase` también lo ve: ahora empieza por 10.",
"8":"Al volver, la lista ha cambiado, y sigue siendo de `clase`."}}
```

En Python, todas las funciones pueden hacer esto con una lista, y no lo dicen en ningún sitio. Aquí lo pone en el cartel de la puerta. Si ves `mut`, ya sabes que lo que le des puede volver distinto.

### 3 · Dos a la vez, no

Esta función pasa las notas de una lista a otra. Alguien le da **la misma** dos veces.

:::{tip} Predice
Va leyendo de `origen` y añadiendo a `destino`. Si son la misma lista, ¿cuándo acaba?
:::

```{literalinclude} ../programas/06-prestar-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-prestar-3.json","titulo":"Leer y corregir los mismos apuntes","etiqueta":"3 · La regla","idea":"Uno la quiere para cambiarla y el otro para mirarla, al mismo tiempo.",
"traduce":"Has dado lo mismo dos veces: a `destino` para cambiarlo y a `origen` para mirarlo. Las dos cosas a la vez no puede ser."}
```

La regla cabe en una línea:

> Prestado para mirar, a cuantos quieras. Prestado para cambiar, **a uno solo**, y mientras tanto nadie más mira.

Quien lee cuenta con que nadie le cambie la página. Si se la cambian a mitad, puede salir cualquier cosa, y además cada vez una distinta. Mojo no deja que ese programa exista.

### 4 · También en un bucle

Subir un punto a toda la clase.

```text
for n in notas:
    n += 1
```

No compila: en un `for`, cada elemento viene prestado **para mirar**. Si lo quieres para cambiarlo, se pide con `ref`:

```{literalinclude} ../programas/06-prestar-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-prestar-4.json","titulo":"Un punto para todos","etiqueta":"4 · ref","idea":"`n` no es una copia de la nota: es la nota. Mira cómo cambia la lista.","monton":true,
"notas":{
"2":"Tres notas.",
"3":["`n` es la primera nota, la de la lista: {n}.","`n` es ahora la siguiente: {n}."],
"3fin":"Ya están todas.",
"4":"Le suma uno, y el cambio se queda en la lista. Se acaba la vuelta, y `n` deja de existir hasta la siguiente.",
"5":"Todas con un punto más."}}
```

En Python, ese primer bucle funciona, pero no hace nada: suma uno a `n` y la lista se queda igual. Es otro de los sustos de los viernes.

::::{div}
:class: afondo
### 5 · Un préstamo que se queda viejo

`ref` también sirve fuera de un bucle, para ponerle nombre a un elemento. Y entonces puede pasar esto:

```{literalinclude} ../programas/06-prestar-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-prestar-5.json","titulo":"Se han mudado","etiqueta":"5 · A fondo","idea":"`primera` apunta a un sitio dentro de la lista. Después, la lista crece.",
"traduce":"Estás usando un préstamo que ya no vale. Dejó de valer en la línea 4, al añadir un elemento a `notas`."}
```

Cuando una lista crece y no cabe en su bloque, se pide otro más grande, se mudan todos los elementos y se devuelve el viejo. `primera` seguiría apuntando a la casa vacía.

En C y en C++, ese programa compila. A veces funciona, a veces escribe un número raro y a veces se estrella. Es uno de los fallos más caros de la historia de la informática.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| Para mirar | `notas: List[Int]` | No se puede decir | `notas: &Vec<i64>` |
| Para cambiar | `mut notas: List[Int]` | Siempre se puede | `notas: &mut Vec<i64>` |
| Al llamar | `corrige(clase)` | `corrige(clase)` | `corrige(&mut clase)` |
| Quién vigila | El compilador | Nadie | El compilador |
:::

## Conexiones

- La regla de «muchos leen o uno escribe» es la misma que usan las bases de datos y los documentos compartidos.
- Con varios hilos trabajando a la vez, saltarse esta regla sale carísimo. Y ahí, hoy por hoy, Mojo no siempre te avisa (capítulo 16).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/capitulos/prestar","texto":"La misma regla, en el lenguaje que la hizo famosa."},
{"libro":"cpp","ruta":"/capitulos/referencias","texto":"Prestar sin que nadie vigile."},
{"libro":"c","ruta":"/capitulos/punteros","texto":"Lo que hay debajo de un préstamo: una dirección."}
]}
```

## La grieta

Prestar sirve cuando después lo quieres de vuelta. Pero a veces no.

Preparo una lista larga, se la doy a otra parte del programa, que la va a guardar, y yo no la necesito más. Si se la presto, sigue siendo mía y soy yo quien tiene que cuidarla. Si se la copio, habrá dos, y una va a la basura. ¿No puedo **dársela** y ya está?

## Ejercicios

1. **Lee el cartel.** Tienes `var v: List[Int] = [3, 1, 2]`. Después de llamar a cada una, ¿puede haber cambiado `v`?

   ```text
   def mayor(v: List[Int]) -> Int:
   def duplica(mut v: List[Int]):
   ```

2. **Escribe `mayor`.** Que devuelva el número más grande de la lista. Pista: empieza con `v[0]`.

3. **Escribe `duplica`.** Que multiplique por dos cada elemento de la lista que le den.

4. **Encuentra el error.** ¿Por qué no compila? Hay dos maneras de arreglarlo. ¿Cuál es la buena?

   ```text
   def vacia(notas: List[Int]):
       notas[0] = 0
   ```

5. **¿Se puede?** Con una lista `clase`, di si estas llamadas cumplen la regla.
   - `compara(clase, clase)`, con `def compara(a: List[Int], b: List[Int]):`
   - `mezcla(clase, clase)`, con `def mezcla(mut a: List[Int], mut b: List[Int]):`

## Solucionario

1. Con `mayor`, no: es solo para mirar. Con `duplica`, sí: pone `mut`.
2. Con 3, 1 y 2 devuelve 3:

   ```text
   def mayor(v: List[Int]) -> Int:
       var m = v[0]
       for n in v:
           if n > m:
               m = n
       return m
   ```

3. Hace falta `mut` en la puerta y `ref` en el bucle:

   ```text
   def duplica(mut v: List[Int]):
       for ref n in v:
           n *= 2
   ```

4. `notas` está prestada para mirar. Se puede poner `mut`, o hacer una copia dentro y cambiar la copia. La segunda compila, pero no sirve: la copia desaparece al salir y la lista de fuera se queda igual. Si lo que se quiere es vaciar la de fuera, hace falta `mut`.
5. La primera, sí: dos que miran no se molestan. La segunda, no: dos que cambian lo mismo a la vez.
