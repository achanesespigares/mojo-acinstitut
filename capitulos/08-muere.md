---
title: Cuándo muere un dato
subtitle: ¿Quién apaga la luz?
---

:::{note} Un capítulo A fondo
Este capítulo entero es «A fondo». Si vas por la ruta base, puedes saltar al siguiente sin perderte nada. Quédate con una frase: **en Mojo, cada dato desaparece justo después de usarse por última vez**.
:::

## Punto de partida

En casa hay tres maneras de apagar las luces.

Una es que pase alguien por la noche y apague las que nadie usa. Funciona, pero hasta que pasa, ahí siguen.

Otra es apagar la de cada habitación **al salir**. Mejor. Aunque si te quedas tres horas leyendo en la cocina con el horno encendido, el horno también sigue encendido, porque no has salido.

La tercera es apagar cada cosa **en cuanto acabas con ella**. Sacas la bandeja y apagas el horno, aunque sigas en la cocina.

## La pregunta

Una lista ocupa memoria. Un archivo abierto está cogido. Todo eso hay que soltarlo.

¿Quién lo hace, y cuándo?

## La idea

| La casa | Quién lo hace así |
|---|---|
| Pasa alguien y apaga | Java, Go, Julia: el **recolector de basura** |
| Al salir de la habitación | C++ y Rust: al cerrar el bloque |
| En cuanto acabas | **Mojo**: tras el último uso |

En C, por cierto, te toca a ti. Y si se te olvida, nadie te avisa.

## Construcción

### 1 · Una lámpara que avisa

Para verlo, necesitamos un dato que hable. Este dice algo al nacer y al morir:

```text
struct Lampara:
    var sitio: String

    def __init__(out self, sitio: String):
        self.sitio = sitio
        print("Enciendo la de la", self.sitio)

    def __deinit__(deinit self):
        print("Apago la de la", self.sitio)
```

Es un tipo propio, de los que haremos en el capítulo 9. Aquí solo hay que saber que Mojo llama a `__init__` cuando nace una lámpara y a `__deinit__` cuando muere. **A la segunda no la llamamos nunca nosotros.**

:::{tip} Predice
Encendemos dos lámparas y las usamos. ¿En qué momento se apagará la de la mesa?
:::

```text
def main():
    var a = Lampara("mesa")
    var b = Lampara("cocina")
    print("Leo con la de la", a.sitio)
    print("Voy a cenar")
    print("Ceno con la de la", b.sitio)
    print("Fin")
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/08-muere-1.json","titulo":"Se apaga sola","etiqueta":"1 · El último uso","idea":"Mira la pantalla: hay líneas que nadie ha pedido escribir.","muertes":true,"desde":12,
"notas":{
"13":"Nace la lámpara de la mesa, y lo dice.",
"14":"Nace la de la cocina.",
"15":"Se usa la de la mesa. Es la **última vez** que sale `a` en el programa, así que se apaga en ese mismo momento.",
"16":"La de la mesa ya no existe. Y todavía queda programa.",
"17":"Último uso de `b`, y se apaga.",
"18":"Fin, con todo apagado."}}
```

La de la mesa se ha apagado **antes** de «Voy a cenar». En C++ o en Rust habría seguido encendida hasta el final de `main`.

¿Cómo lo sabe? El compilador ha leído el programa entero. Busca la última línea en la que sale cada variable y pone allí el apagado. No hay nadie dando vueltas por la casa mientras el programa corre.

### 2 · Si la das, no la apagas tú

```text
def main():
    var a = Lampara("mesa")
    var b = a^
    print("Leo con la de la", b.sitio)
    print("Fin")
```

:::{tip} Predice
¿Cuántas veces saldrá «Apago»?
:::

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/08-muere-2.json","titulo":"Un apagado por lámpara","etiqueta":"2 · Dar","idea":"Hay dos variables y una sola lámpara.","muertes":true,"desde":12,
"notas":{
"13":"Nace una lámpara, y es de `a`.",
"14":"Pasa a `b`. No nace otra, y tampoco muere ninguna: no se escribe nada.",
"15":"Último uso de `b`. Se apaga, una sola vez.",
"16":"`a` no tenía nada que apagar."}}
```

Aquí se entiende para qué servía lo de las dueñas. Cada dato tiene **una**, y ella lo apaga. Si hubiera dos, se apagaría dos veces. Si no hubiera ninguna, se quedaría encendido para siempre. Con memoria, esos dos errores tienen nombre, *double free* y *memory leak*, y en C son de los más habituales.

### 3 · Dentro de una función

```text
def recoge(var l: Lampara):
    print("Recojo la de la", l.sitio)
    print("Cierro la puerta")


def main():
    var a = Lampara("mesa")
    recoge(a^)
    print("Fin")
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/08-muere-3.json","titulo":"La última que la usa","etiqueta":"3 · Funciones","idea":"Ahora la dueña es `l`, la de la función.","muertes":true,"desde":12,
"notas":{
"18":"Nace la lámpara.",
"19":"`main` se la da a `recoge`. Ahora es de `l`.",
"13":"Último uso de `l`. Se apaga aquí, sin esperar a que acabe la función.",
"14":"La puerta se cierra con la luz ya apagada.",
"20":"`main` no tiene nada pendiente."}}
```

Si `recoge` la hubiera recibido prestada, sin `var`, no la apagaría ella: seguiría siendo de `main`. Quien te presta algo cuenta con recuperarlo.

### 4 · Para qué sirve tanta prisa

La memoria se devuelve antes. Si un programa crea una lista enorme, la usa y después trabaja un buen rato en otra cosa, en Mojo esa lista ya no está ocupando sitio.

Y hay una consecuencia que verás poco, pero conviene saberla. Si guardas algo solo porque su apagado hace algo útil, como cerrar un archivo, se apagará en cuanto dejes de nombrarlo. Para esos casos está `with`, que funciona como en Python: lo mantiene abierto mientras dure su bloque.

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | Python | C++ |
|---|---|---|---|
| Cuándo muere | Tras el último uso | Cuando nadie lo nombra ya | Al cerrar el bloque |
| Quién lo decide | El compilador, antes | Un contador, mientras corre | El compilador, antes |
| Lo que se escribe | `__deinit__` | `__del__` | `~Lampara()` |
:::

## Conexiones

- El contador de Python cuesta un poco en cada asignación. Es parte de la diferencia de tiempos del capítulo 1.
- «Quien lo coge lo suelta» vale también para los archivos, los candados entre hilos y las conexiones.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/capitulos/destructor","texto":"El destructor, y apagar al salir de la habitación."},
{"libro":"rust","ruta":"/capitulos/propiedad","texto":"Una dueña para cada dato, y cuándo lo suelta."},
{"libro":"c","ruta":"/capitulos/malloc","texto":"Lo mismo a mano, con `malloc` y `free`."}
]}
```

## La grieta

He usado una `Lampara` sin explicar de dónde salía. Tenía un dato dentro, `sitio`, y sabía hacer dos cosas.

¿Se puede hacer un tipo así para lo que uno quiera: una fracción, un alumno, un punto en el plano?

## Ejercicios

1. **¿En qué orden?** Sin ejecutarlo, escribe lo que saldrá en la pantalla.

   ```text
   def main():
       var a = Lampara("mesa")
       print("Uno")
       print("La de la", a.sitio)
       print("Dos")
   ```

2. **Una línea más.** Al programa del apartado 1 le añadimos al final `print(a.sitio)`. ¿Qué cambia?

3. **La que nadie usa.** ¿Qué crees que pasa con esta lámpara?

   ```text
   def main():
       var a = Lampara("mesa")
       print("Fin")
   ```

4. **Dueñas.** Si en el apartado 2 pusiéramos `var b = a`, sin `^`, el programa no compilaría. ¿Por qué? ¿Qué pasaría con el apagado si compilara?

## Solucionario

1. Uno es después de encender, porque la lámpara nace en la primera línea. Y se apaga tras su último uso, antes de «Dos»:

   ```text
   Enciendo la de la mesa
   Uno
   La de la mesa
   Apago la de la mesa
   Dos
   ```

2. Que la de la mesa ya no se apaga antes de cenar. Su último uso es ahora la línea nueva, así que aguanta encendida hasta el final. Has añadido una línea al final y ha cambiado algo de en medio.
3. Nace y se apaga en el acto, antes de «Fin». Su último uso es el nacimiento. Mojo, además, te avisa de que has creado algo que no usas.
4. Porque una `Lampara` no se copia sin permiso, igual que una lista. Si `a` y `b` fueran dueñas de la misma lámpara, cada una la apagaría al acabar: dos apagados para una sola lámpara.
