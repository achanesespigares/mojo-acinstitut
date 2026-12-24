---
title: Funciones
subtitle: ¿Qué le pides a quien te ayuda?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Llevas unos zapatos al zapatero. Le das los zapatos, le dices «medias suelas» y te vas.

No sabes qué cola usa ni te importa. Él tampoco sabe adónde vas con ellos. Entre los dos solo hay un mostrador: por un lado entran unos zapatos y por el otro salen arreglados.

En la puerta pone lo que hace: *se arreglan zapatos*. Si le llevas un reloj, no hace falta que se ponga a trabajar para que te diga que no.

## La pregunta

¿Cómo se monta un taller así dentro de un programa? ¿Y qué hay que poner en la puerta?

## La idea

| El taller | En Mojo |
|---|---|
| El taller | Una **función**, `def` |
| Lo que entra | Los **argumentos**, cada uno con su tipo |
| Lo que sale | Lo que da `return`, y su tipo detrás de `->` |
| El cartel de la puerta | La **primera línea** de la función |
| «Esto no lo puedo arreglar» | Un **error**, `raises` |

## Construcción

### 1 · Dar un encargo

:::{tip} Predice
Dentro de `media` hay una variable `suma`. ¿Se verá desde `main`?
:::

```{literalinclude} ../programas/04-funciones-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-funciones-1.json","titulo":"Un taller que hace medias","etiqueta":"1 · Llamar","idea":"Hay dos cajas, una por función. La que trabaja va en vino; la otra espera.",
"notas":{
"7":"`main` llama a `media`. El programa salta a la línea 1 y deja `main` esperando. Han entrado {a} y {b}.",
"2":["Dentro de `media`, `suma` vale {suma}.","Otra vez, con otros números: {suma}."],
"3":["`return` devuelve la mitad y cierra el taller. Todo lo que había dentro desaparece. `main` recoge el resultado: `ana` vale {ana}.","Y la segunda media va a `leo`: {leo}."],
"8":"Segundo encargo, con {a} y {b}. El taller se abre de nuevo, y no recuerda nada del primero.",
"9":"Escribe las dos medias."}}
```

Tres cosas que se ven en las cajas:

- Mientras trabaja `media`, `main` **espera** en la línea donde llamó.
- Cada función tiene **sus propias variables**. `suma` es de `media`, y `main` no la ve.
- Al terminar, lo de dentro se borra. Lo único que sale es lo que lleva `return`.

### 2 · El cartel de la puerta

En Python puedes escribir `def media(a, b):` y ya está. En Mojo, no: hay que decir **qué entra y qué sale**.

```text
def media(a: Float64, b: Float64) -> Float64:
```

Se lee así: entran dos decimales y sale un decimal. A cambio de escribirlo, el compilador vigila la puerta:

```{literalinclude} ../programas/04-funciones-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-funciones-2.json","titulo":"Un reloj al zapatero","etiqueta":"2 · Los tipos","idea":"El error no está dentro de la función, sino en quien la llama.",
"traduce":"`media` pide un `Float64` en `a`, y le has dado el texto `\"siete\"`. No sé convertirlo."}
```

Fíjate en dónde lo marca: en la línea 7, donde se hizo mal el encargo. En Python, el error saldría **dentro** de `media`, al sumar, y tendrías que buscar quién mandó aquello.

Si la función no devuelve nada, como `main`, se quita la flecha y listo.

### 3 · Lo prestado no se toca

Un profesor quiere subir un punto un examen.

:::{tip} Predice
En Python, ¿qué escribiría este programa: 6.0 o 7.0?
:::

```{literalinclude} ../programas/04-funciones-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-funciones-3.json","titulo":"Cambiar un argumento","etiqueta":"3 · Solo mirar","idea":"`nota` ha llegado de fuera. La función la puede leer, y nada más.",
"traduce":"`nota` no se puede cambiar: te la han dejado para mirar."}
```

Python escribiría 6.0 sin decir ni pío: el profesor cree que ha subido la nota, y no ha subido nada. Mojo no te deja llegar a esa confusión.

La manera de hacerlo bien es calcular una nota nueva y **devolverla**:

```{literalinclude} ../programas/04-funciones-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-funciones-4.json","titulo":"Una nota nueva","etiqueta":"4 · Devolver","idea":"`examen` se queda como estaba. El resultado va a otra caja.",
"notas":{
"7":"El examen tiene un {examen}.",
"8":"Llama a `sube`. En `nota` está el mismo número que en `examen`: {nota}.",
"2":"Una caja nueva, que es de la función: {nueva}.",
"3":"La devuelve, y `main` la guarda en `final`: {final}.",
"9":"Las dos: la de antes y la de después."}}
```

### 4 · Con menos palabras

Un argumento puede traer un valor puesto, por si no dices nada:

```text
def precio(base: Float64, iva: Float64 = 21) -> Float64:
    return base * (1 + iva / 100)
```

`precio(100)` da 121.0. Y `precio(100, iva=4)` da 104.0. Poner el nombre, `iva=4`, no hace falta, pero quien lo lea te lo agradecerá.

### 5 · «Esto no lo puedo arreglar»

Hay encargos que pueden salir mal sin que nadie se haya equivocado al programar. Por ejemplo, convertir en número un texto que ha escrito otra persona.

Una función así tiene que avisar en el cartel, con **`raises`**. Quien la llama lo sabe, y prepara un plan B con `try` y `except`.

:::{tip} Predice
¿Se ejecutará la línea 10, el segundo `print`?
:::

```{literalinclude} ../programas/04-funciones-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-funciones-5.json","titulo":"Un texto que no es un número","etiqueta":"5 · Errores","idea":"La primera vez sale bien. La segunda, no.",
"notas":{
"7":"Primer encargo: el texto {texto}.",
"2":["Se puede convertir: `a` vale {a}, y ya es un número.","`\"diez\"` tiene letras, no cifras. `Int` no sabe, y lanza el error. El programa sale de `lee` y del `try`, y va directo al `except`."],
"8":"17 + 1, escrito.",
"9":"Segundo encargo: {texto}.",
"12":"El plan B. La línea 10 no se ha ejecutado."}}
```

Si te olvidas del `try`, el compilador te lo recuerda:

```text
error: cannot call function that may raise in a context that cannot raise
```

Es decir: *esta función puede fallar, y tú no has dicho qué harías*. En Python no te enteras hasta el día que falla.

Si tu plan B es «que se pare el programa y ya está», también vale. Se dice poniendo `raises` en `main`: `def main() raises:`.

::::{div}
:class: afondo
### 6 · El mismo nombre para dos cosas

En Mojo puede haber dos funciones que se llamen igual, si lo que entra es distinto:

```text
def doble(x: Int) -> Int:
    return 2 * x


def doble(x: String) -> String:
    return x + x
```

`doble(4)` da 8, y `doble("ja")` da `jaja`. El compilador mira los tipos y elige. Se llama **sobrecarga**, y ya la usas sin saberlo: el `+` de los números y el `+` de los textos son dos funciones distintas.

### 7 · Devolver dos cosas

A veces hay dos resultados. Se ponen los dos tipos dentro de `Tuple`:

```text
def reparte(total: Int, entre: Int) -> Tuple[Int, Int]:
    return total // entre, total % entre
```

Y se recogen los dos a la vez: con `var toca, sobra = reparte(17, 5)`, `toca` vale 3 y `sobra` vale 2.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| La primera línea | `def media(a: Float64, b: Float64) -> Float64:` | `def media(a, b):` | `fn media(a: f64, b: f64) -> f64` |
| Cambiar un argumento | No compila | Cambia solo la copia de dentro | No compila |
| Avisar de que puede fallar | `raises` | No se avisa | `-> Result<…>` |
| Olvidar el `return` | No compila | Devuelve `None` | No compila |
:::

## Conexiones

- Una función que solo mira lo que entra y solo cambia lo que devuelve es lo más parecido a una **función de matemáticas**: con los mismos datos, siempre lo mismo.
- El cartel de la puerta es también lo que se lee cuando usas código de otros. Con la primera línea ya sabes qué darle.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/funciones","texto":"El mismo taller, sin cartel en la puerta."},
{"libro":"haskell","ruta":"/capitulos/tipos","texto":"Donde el cartel de la puerta lo dice casi todo."},
{"libro":"rust","ruta":"/capitulos/prestar","texto":"Lo prestado no se toca, contado con todo detalle."}
]}
```

## La grieta

En el apartado 3 he dicho que la función tiene la nota «para mirar». Y en el 4, que en `nota` está el mismo número que en `examen`.

¿Es el mismo, o es una copia? Con un número da un poco igual. Pero si en lugar de una nota fuera una lista con un millón de notas, copiarla costaría lo suyo. Y si no la copia, entonces hay dos nombres para una sola lista. ¿De quién es?

## Ejercicios

1. **El mayor de dos.** Escribe `mayor(a, b)`, que recibe dos enteros y devuelve el más grande.

2. **Lee el cartel.** ¿Qué hay que darle a cada una y qué devuelve? ¿Cuál puede fallar?

   ```text
   def area(base: Float64, altura: Float64 = 1) -> Float64:
   def saluda(nombre: String):
   def abre(archivo: String) raises -> String:
   ```

3. **Encuentra el error.** ¿Por qué no compila?

   ```text
   def doble(x: Int) -> Int:
       var y = 2 * x
   ```

4. **¿Qué escribe?** Sin ejecutarlo.

   ```text
   def cambia(x: Int) -> Int:
       var y = x * 10
       return y


   def main():
       var x = 3
       var z = cambia(x)
       print(x, z)
   ```

5. **La media de las aprobadas.** Convierte en función el programa del apartado 4 del capítulo 3. La primera línea será `def media_aprobadas(notas: List[Float64]) -> Float64:`. Pruébala con dos clases.

::::{div}
:class: afondo
6. **Una función que se llama a sí misma.** El factorial de 5 es 5 por el factorial de 4. Y el de 0 es 1. Escribe `factorial(n)` con esa idea, sin bucles.
::::

## Solucionario

1. Si el primer `return` se ejecuta, la función acaba ahí, y no hace falta `else`:

   ```text
   def mayor(a: Int, b: Int) -> Int:
       if a > b:
           return a
       return b
   ```

2. `area` pide un decimal, y otro si quieres (si no, vale 1), y devuelve un decimal. `saluda` pide un texto y no devuelve nada. `abre` pide un texto y devuelve otro, y es la que puede fallar: lleva `raises`.
3. Promete un `Int` en el cartel y no devuelve nada. Falta `return y`. El compilador lo dice así: `return expected at end of function with results`.
4. **3 30**. La `x` de `main` no cambia: la función devuelve un número nuevo.
5. Es el mismo código, con `return` en lugar de `print`:

   ```text
   def media_aprobadas(notas: List[Float64]) -> Float64:
       var suma = 0.0
       var aprobadas = 0
       for nota in notas:
           if nota < 5:
               continue
           suma += nota
           aprobadas += 1
       return suma / Float64(aprobadas)


   def main():
       print(media_aprobadas([7, 3, 9, 8]))
       print(media_aprobadas([5, 4, 6]))
   ```

   Escribe 8.0 y 5.5. Ojo: si no aprueba nadie, divide cero entre cero, y sale `nan`, que quiere decir «esto no es un número».

::::{div}
:class: afondo
6. Hace falta el caso que para la cadena, el 0. Si no, no acabaría:

   ```text
   def factorial(n: Int) -> Int:
       if n == 0:
           return 1
       return n * factorial(n - 1)
   ```

   `factorial(5)` da 120.
::::
