---
title: Traits
subtitle: ¿Qué tiene que tener para enchufarlo?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

En la pared hay un enchufe. No sabe si le vas a poner una lámpara, un cargador o una tostadora, y le da igual.

Solo pide una cosa: que lo que venga tenga **una clavija de dos patas**. Quien inventó el enchufe no conocía tu cargador, y funciona.

Un zapato, en cambio, no se enchufa. Y lo ves antes de intentarlo.

## La pregunta

¿Cómo se escribe una función que sirva para cosas que todavía no existen, y que rechace las que no valen **antes** de empezar?

## La idea

| El enchufe | En Mojo |
|---|---|
| «Dos patas» | Un **`trait`**: la lista de lo que hay que saber hacer |
| La lámpara tiene clavija | `struct Cuadrado(Figura):` |
| El enchufe acepta lo que la tenga | `def pintura[F: Figura](pared: F)` |
| Un zapato | Un error al compilar |

Un *trait* no hace nada por sí solo. Es una promesa: «quien lleve este nombre sabrá hacer esto».

## Construcción

### 1 · Una función para muchas figuras

Un litro de pintura cubre diez metros cuadrados. Da igual la forma de la pared: solo hace falta que sepa decir **su área**.

:::{tip} Predice
Hay una sola función `pintura`. ¿Cómo sabrá qué fórmula usar?
:::

```{literalinclude} ../programas/11-traits-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/11-traits-1.json","titulo":"Dos paredes, una función","etiqueta":"1 · Traits","idea":"Mira el título de la caja `pintura`: dice para qué figura está trabajando.",
"notas":{
"28":"Un cuadrado de 5 metros. Se llama a `pintura`, la de los cuadrados.",
"23":["Pide el área. Como la pared es un `Cuadrado`, va a su `area`.","Ahora la pared es un `Rectangulo`, y la misma línea va a otra `area`."],
"10":"Lado por lado.",
"19":"Base por altura.",
"24":["Los metros, a diez por litro: hacen falta {a} litros.","Y para esta, {b}."],
"29":"Un rectángulo de 6 por 3. La misma función, para otro tipo.",
"30":"Los litros de cada una."}}
```

`trait Figura` pide una sola cosa: un método `area` que devuelva un decimal. Los puntos suspensivos quieren decir «cómo se hace, que lo diga cada uno».

Y `[F: Figura]` se lee: «`F` es un tipo cualquiera, con tal de que sea una `Figura`». Quién es `F` lo saca el compilador al ver lo que le das.

### 2 · Un punto no se pinta

```{literalinclude} ../programas/11-traits-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/11-traits-2.json","titulo":"Un zapato en el enchufe","etiqueta":"2 · No vale","idea":"`Punto` no ha prometido ser una `Figura`.",
"traduce":"`pintura` acepta cualquier `F` que sea `Figura`, y `Punto` no lo es."}
```

El error está en la llamada, no dentro de la función. En Python saldría dentro, al pedir un área que no existe, y solo si el programa llega hasta allí.

### 3 · Prometer y no cumplir

```{literalinclude} ../programas/11-traits-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/11-traits-3.json","titulo":"Una clavija de pega","etiqueta":"3 · La promesa","idea":"`Circulo` dice que es una `Figura`, pero no sabe decir su área.",
"traduce":"`Circulo` no tiene todo lo que pide `Figura`. En el mensaje completo dice qué falta: `area`."}
```

### 4 · Los que ya usas

Mojo trae muchos hechos, y llevas usándolos desde el primer capítulo:

| Trait | Promete | Lo pide |
|---|---|---|
| `Writable` | Se puede escribir | `print` |
| `Copyable` | Tiene `.copy()` | Una `List` para copiarse |
| `Comparable` | Se sabe cuál es menor | `sort` |
| `Hashable` | Se puede convertir en un número | La clave de un `Dict` |

Por eso `sort` ordena enteros, textos y, si cumples la promesa, a tus alumnos. Quien escribió `sort` no sabe nada de tus alumnos.

Se pueden pedir dos a la vez con `&`:

```text
def mayor[T: Comparable & ImplicitlyCopyable](a: T, b: T) -> T:
    if a > b:
        return a
    return b
```

`mayor(3, 8)` da 8, `mayor(2.5, 1.5)` da 2.5 y, con dos textos, el último por orden alfabético.

::::{div}
:class: afondo
### 5 · Cuántas funciones hay de verdad

He escrito **una** `pintura`. En el programa ya traducido hay **dos**. El depurador las llama `pintura<Cuadrado>` y `pintura<Rectangulo>`, y el visualizador lo enseña en el título de la caja.

El compilador escribe una copia para cada tipo que usas, con la fórmula que toca ya puesta. Mientras el programa corre, nadie pregunta «¿tú qué figura eres?». Esa pregunta ya se contestó antes.

Python lo hace al revés: una sola función que pregunta cada vez. Es más flexible, porque admite figuras que aparecen a mitad del programa. Y es más lento.

El precio de Mojo es que el programa ocupa más y tarda más en traducirse.

### 6 · Una respuesta por defecto

Un *trait* puede traer un método ya hecho, para quien no quiera escribir el suyo:

```text
trait Figura:
    def area(self) -> Float64: ...

    def nombre(self) -> String:
        return "figura"
```

Quien no diga nada se llamará «figura». Quien escriba su propio `nombre`, usará el suyo.
::::

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| La promesa | `trait Figura:` | Nada: si tiene `area`, vale | `trait Figura { … }` |
| Prometer | `struct Cuadrado(Figura):` | — | `impl Figura for Cuadrado` |
| Pedirla | `[F: Figura]` | — | `<F: Figura>` |
| Cuándo se comprueba | Antes de empezar | Al llegar a esa línea | Antes de empezar |
:::

## Conexiones

- En matemáticas pasa igual. Un grupo es «cualquier cosa con una operación que cumpla estas reglas», y lo que se demuestra vale para todos.
- `SIMD`, del capítulo 14, usa los corchetes de la misma manera: `SIMD[DType.float64, 4]`.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/capitulos/traits","texto":"Los traits, en el lenguaje del que Mojo toma la palabra."},
{"libro":"haskell","ruta":"/capitulos/clases","texto":"La idea original: las clases de tipos."},
{"libro":"go","ruta":"/capitulos/interfaces","texto":"Promesas que se cumplen sin decirlo."}
]}
```

## La grieta

Entre los corchetes de `pintura[F: Figura]` va un **tipo**. Pero en `SIMD[DType.float64, 4]` hay también un **número**, un 4.

¿Un número ahí? Si los corchetes son lo que se resuelve antes de empezar, eso quiere decir que el compilador sabe hacer cuentas. ¿Cuántas? ¿Se le puede dejar trabajo hecho?

## Ejercicios

1. **Otra figura.** Escribe un `Circulo` que sí cumpla la promesa. El área es π por el radio al cuadrado; usa 3.14159.

2. **¿Quién puede?** Con `trait Volador: def vuela(self): ...`, ¿cuál de estas llamadas compila?

   ```text
   def lanza[V: Volador](v: V):

   lanza(Paloma())      # struct Paloma(Volador)
   lanza(Piedra())      # struct Piedra
   ```

3. **Elige el trait.** ¿Qué tendría que prometer un tipo tuyo para…?
   - Escribirlo con `print`.
   - Ordenar una lista de ellos.
   - Usarlo como clave de un diccionario.

4. **La más grande.** Escribe `mas_grande`, que recibe dos figuras, quizá de tipos distintos, y devuelve el área mayor. Pista: hacen falta dos letras entre los corchetes.

::::{div}
:class: afondo
5. **Contar copias.** Si llamas a `pintura` con tres cuadrados y dos rectángulos, ¿cuántas versiones de la función escribe el compilador?
::::

## Solucionario

1. La promesa entre paréntesis y el método dentro:

   ```text
   @fieldwise_init
   struct Circulo(Figura):
       var radio: Float64

       def area(self) -> Float64:
           return 3.14159 * self.radio * self.radio
   ```

2. La primera. `Piedra` no ha prometido volar, y daría igual que tuviera un método `vuela`: en Mojo hay que decirlo.
3. `Writable`, `Comparable` y `Hashable`. Una clave tiene que ser también `Copyable` y saber si es igual a otra.
4. Cada figura puede ser de un tipo, así que cada una lleva su letra:

   ```text
   def mas_grande[F: Figura, G: Figura](a: F, b: G) -> Float64:
       if a.area() > b.area():
           return a.area()
       return b.area()
   ```

   Con una sola letra, las dos tendrían que ser del mismo tipo.

::::{div}
:class: afondo
5. Dos. Se escribe una por tipo, no una por llamada.
::::
