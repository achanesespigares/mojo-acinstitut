---
title: Cálculo al compilar
subtitle: ¿Qué dejas hecho la noche antes?
---

:::{note} Un capítulo A fondo
Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **lo que va entre corchetes se decide antes de empezar; lo que va entre paréntesis, mientras el programa corre**.
:::

## Punto de partida

Un restaurante abre a la una. A las once ya hay gente en la cocina: pican cebolla, pelan patatas, dejan el caldo hecho.

A la una y media entra un cliente y pide sopa. Tarda dos minutos. No porque el cocinero corra mucho, sino porque el caldo ya estaba.

No todo se puede adelantar. El punto de la carne hay que preguntarlo. Pero lo que **no depende del cliente** se hace antes.

## La pregunta

En un programa también hay cuentas que no dependen de nadie. ¿Por qué hacerlas cada vez que se ejecuta?

## La idea

| El restaurante | En Mojo |
|---|---|
| Por la mañana | Al **compilar** |
| Con el cliente delante | Al **ejecutar** |
| «Esto, hecho de antes» | `comptime` |
| Lo que hay que saber antes de abrir | Lo que va entre **corchetes** |

*Comptime* es un recorte de *compile time*, el tiempo de compilar.

## Construcción

### 1 · Un factorial que ya estaba hecho

:::{tip} Predice
Se piden dos factoriales. ¿Cuántas veces verás trabajar a la función?
:::

```{literalinclude} ../programas/12-comptime-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/12-comptime-1.json","titulo":"Una hecha de antes y otra al momento","etiqueta":"1 · comptime","idea":"La línea 9 no se ejecuta nunca. Cuando el programa empieza, ya está hecha.",
"notas":{
"10":"`a` ya vale {a}, y `factorial` no se ha movido. Lo calculó el compilador.",
"11":"Este, en cambio, se pide ahora: hay que trabajar.",
"2":"Empieza en 1.",
"3":["Multiplica por {k}…","…y por {k}."],
"3fin":"No hay más.",
"4":"Va por {f}.",
"5":"Devuelve {b}.",
"12":"Los dos, escritos. Solo uno ha costado algo."}}
```

Fíjate en que `factorial` es **una función normal**. No tiene nada especial. Quien decide cuándo se hace la cuenta es quien la pide: con `comptime`, antes; sin él, ahora.

En el capítulo 2 usamos `comptime IVA = 21`. Era esto mismo, con una cuenta muy fácil.

### 2 · ¿Se nota?

He contado los números primos que hay hasta 200 000, que son 17 984, de las dos maneras:

| | Compilar | Ejecutar |
|---|---:|---:|
| Sin `comptime` | 0,77 s | 20 ms |
| Con `comptime` | 0,82 s | 7 ms |

Medido con Mojo 1.3 en un Intel Xeon a 2,3 GHz; medianas.

Esos 7 ms son lo que tarda cualquier programa en arrancar y escribir una línea. La cuenta ha desaparecido de la segunda columna y se ha ido a la primera. **No es gratis: se paga una sola vez.**

### 3 · Corchetes y paréntesis

Una función de Mojo puede tener dos puertas:

```text
def repite[veces: Int](texto: String):
```

- Entre **corchetes**, lo que se tiene que saber antes de empezar. Se llaman *parámetros*.
- Entre **paréntesis**, lo que llega mientras corre. Son los argumentos de siempre.

Se llama así: `repite[3]("hola")`. ¿Y si el 3 está en una variable?

```{literalinclude} ../programas/12-comptime-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/12-comptime-3.json","titulo":"El cliente todavía no ha llegado","etiqueta":"3 · Un error","idea":"Aunque se vea que `n` vale 3, es una variable: podría cambiar.",
"traduce":"Entre corchetes no puede ir un valor que solo se conoce al ejecutar. `n` es uno de esos."}
```

Con `comptime n = 3` en lugar de `var n = 3`, sí funciona.

### 4 · Preguntar por la mañana

Si algo se sabe antes de empezar, también se puede **comprobar** antes de empezar.

```{literalinclude} ../programas/12-comptime-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/12-comptime-2.json","titulo":"Un dado de una cara","etiqueta":"4 · Comprobar","idea":"`comptime assert` exige algo al compilar. El de seis caras lo cumple. El otro, no.",
"traduce":"No se cumple una condición, y repite el aviso que escribimos nosotros: un dado necesita al menos dos caras. El culpable es `dado[1]`."}
```

El programa con el dado imposible **no llega a existir**. No es que falle al tirarlo: es que no se puede construir.

### 5 · Para qué se usa de verdad

En los programas que van deprisa sale por todas partes:

- `SIMD[DType.float64, 8]`: cuántos números van a la vez se decide al compilar, porque cada cantidad usa instrucciones distintas del procesador.
- `simd_width_of[DType.float64]()`: el compilador mira tu procesador y pone el número.
- `comptime for`: un bucle que el compilador deja ya desenrollado, vuelta a vuelta.

En la parte IV lo usarás todo el rato.

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | C++ | Python |
|---|---|---|---|
| Hecho de antes | `comptime A = factorial(5)` | `constexpr auto a = factorial(5);` | No hay |
| La función | Una normal | Marcada con `constexpr` | — |
| Exigir algo | `comptime assert` | `static_assert` | `assert`, al ejecutar |
| Un número entre corchetes | `dado[6]` | `dado<6>` | — |
:::

## Conexiones

- Las letras de los *traits*, `[F: Figura]`, son lo mismo: un parámetro que, en vez de un número, es un tipo.
- Hacer antes lo que no cambia es una idea general: una tabla de senos, un índice, una caché.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/capitulos/constexpr","texto":"`constexpr`: la misma cocina, por la mañana."},
{"libro":"cpp","ruta":"/capitulos/plantillas","texto":"Números y tipos entre corchetes angulares."},
{"libro":"c","ruta":"/capitulos/optimizador","texto":"Lo que un compilador adelanta sin que se lo pidas."}
]}
```

## La grieta

Llevamos doce capítulos diciendo que Mojo va deprisa, y he dado algunos tiempos sueltos. Pero los tiempos engañan: el primero que sale nunca es el bueno, y a veces el compilador se salta la cuenta que querías medir.

Antes de correr, hay que aprender a medir.

## Ejercicios

1. **¿Antes o ahora?** Di cuáles de estas cosas se podrían hacer al compilar.
   - Los cuadrados del 1 al 100.
   - La media de unas notas que teclea el usuario.
   - Cuántos segundos tiene un año.

2. **Arréglalo.** ¿Qué hay que cambiar para que compile?

   ```text
   def main():
       var lados = 20
       print(dado[lados](7))
   ```

3. **¿Corchetes o paréntesis?** Quieres una función que escriba un texto varias veces, y que las veces las diga el usuario al ejecutar. ¿Dónde pones las veces?

4. **Una condición más.** Escribe una función `media` que reciba entre corchetes cuántas notas hay, y que no deje compilar si son cero. Basta con la primera línea y la condición.

5. **Haz la cuenta.** Con los tiempos del apartado 2, ¿a partir de cuántas ejecuciones compensa el `comptime`?

## Solucionario

1. La primera y la tercera: no dependen de nadie. La segunda, no: hasta que alguien teclee, no hay notas.
2. `lados` tiene que saberse antes: `comptime lados = 20`.
3. Entre paréntesis. Entre corchetes no podría ser, porque aún no se sabe.
4. Por ejemplo:

   ```text
   def media[cuantas: Int](notas: List[Float64]) -> Float64:
       comptime assert cuantas > 0, "hace falta al menos una nota"
   ```

5. Compilar cuesta 50 ms más, y cada ejecución ahorra 13. A partir de la **cuarta** ya compensa: 4 · 13 = 52.
