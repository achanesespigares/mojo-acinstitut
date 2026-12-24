---
title: Mojo desde Python
subtitle: ¿Cambiarías todo el coche por una rueda?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Se te pincha una rueda. Nadie cambia de coche por eso. Cambias la rueda, y el coche ni se entera: mientras encaje en el mismo sitio, le da igual quién la fabricó.

## La pregunta

Tienes un programa en Python que hace lo que debe. Mides, como en el capítulo 13, y resulta que casi todo el tiempo se va en **una** función.

¿Se puede escribir solo esa en Mojo y dejar el resto como está?

## La idea

| El coche | Entre Python y Mojo |
|---|---|
| La rueda nueva | Una función escrita en Mojo |
| El hueco donde encaja | Recibe y devuelve `PythonObject` |
| Las tuercas | `PyInit_cuentas`, que se la presenta a Python |
| Montarla | `import mojo.importer` y `import cuentas` |

## Construcción

### 1 · La rueda

Este es el archivo `cuentas.mojo`. La función es la de siempre, con dos aduanas: al entrar, traduce de Python a Mojo; al salir, al revés.

```{literalinclude} ../programas/cuentas.mojo
:language: text
```

La segunda parte asusta, pero es siempre igual. Solo cambian los nombres:

- `PyInit_` y el nombre del módulo. Python busca exactamente eso.
- Una línea `def_function` por cada función que quieras enseñar. La de los corchetes es la de Mojo. El texto, cómo la llamará Python.
- `finalize` lo cierra y lo entrega.

### 2 · Montarla

Y ahora, desde Python:

```{literalinclude} ../programas/19-desde-python.py
:language: python
```

```text
25
```

`import mojo.importer` enseña a Python a importar archivos `.mojo`. La primera vez compila, y guarda el resultado en la carpeta `__mojocache__`. Las siguientes, ya está hecho.

Para quien usa `cuentas.primos`, es una función más. No sabe que es de Mojo.

### 3 · ¿Ha valido la pena?

Aquí está la misma función, escrita igual en los dos lenguajes. Las dos se llaman desde Python.

:::{tip} Predice
Con `primos(100000)`, ¿cuántas veces menos tardará Mojo? ¿Y con `primos(3)`, que casi no trabaja?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/19-comparar.json","tipo":"comparar","titulo":"La rueda vieja y la nueva","etiqueta":"3 · Medir","idea":"La barra de Python siempre ocupa todo el ancho. Mira la de Mojo, y fíjate en las unidades."}
```

De dos veces menos a unas veinticinco. ¿Por qué cambia tanto?

Porque cada llamada tiene una parte fija, la aduana. Una función que solo calcula el doble de un número tarda 43 ns en Python y **51 en Mojo**. Va peor. Todo es aduana.

En cuanto hay trabajo de verdad, la aduana desaparece en el total.

| Pásalo a Mojo si… | Déjalo en Python si… |
|---|---|
| Se llama poco y trabaja mucho | Se llama un millón de veces y hace una tontería |
| Son bucles y cuentas | Es leer un archivo o esperar a internet |
| Lo has medido, y es ahí | «Seguro que es ahí» |

### 4 · Lo que ve Python cuando algo va mal

Los errores también cruzan:

```text
cuentas.primos("hola")
```

```text
Exception: invalid literal for int() with base 10: 'hola'
```

Pero cuidado con esto otro. `Int(py=n)` hace lo mismo que el `int()` de Python, y `int(3.7)` es 3. Así que `primos(3.7)` no se queja: cuenta los primos que hay antes de 3.

Si no quieres que pase, hay que comprobarlo tú.

::::{div}
:class: afondo
### 5 · Una maleta de un millón de números

¿Y si lo que hay que pasar es un vector entero? Con la ventana del capítulo 18, no se copia nada:

```text
def cuadrados(v: PythonObject) raises -> PythonObject:
    var vista = from_numpy_array[.float64](v)
    var p = vista.unsafe_ptr()
    var suma = 0.0

    def tanda[ancho: Int](i: Int) {imm p, mut suma}:
        var x = p.unsafe_load[width=ancho](i)
        suma += (x * x).reduce_add()

    vectorize[8](len(vista), tanda)
    return PythonObject(suma)
```

| Sumar los cuadrados de un millón de números | Tarda |
|---|---:|
| Python, con un bucle | 20 ms |
| NumPy, `(v * v).sum()` | 0,90 ms |
| Mojo, llamado desde Python | 0,35 ms |

Gana incluso a NumPy, y tiene explicación: NumPy primero construye un vector nuevo con todos los cuadrados y luego lo suma. Mojo lo hace en una pasada, sin guardar nada.

### 6 · Dárselo a otro

Quien reciba tu programa no tiene por qué tener Mojo para compilarlo. Se puede entregar ya compilado:

```text
mojo build cuentas.mojo --emit shared-lib -o cuentas.so
```

Con `cuentas.so` en la carpeta, basta `import cuentas`, sin `mojo.importer`. Eso sí, vale para un tipo de ordenador: el que has hecho en Linux no sirve en un Mac. Y no lo he probado en una máquina sin Mojo instalado, así que compruébalo antes de repartirlo.
::::

Medido con Mojo 1.3, Python 3.13 y NumPy 2.5 en un Intel Xeon a 2,3 GHz.

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | C | Rust |
|---|---|---|---|
| Una función para Python | `PythonModuleBuilder` | `ctypes`, o la API de Python | El paquete PyO3 |
| Traducir los datos | `Int(py=n)` | A mano | PyO3 lo hace por ti |
| Compilar al importar | `mojo.importer` | No | No |
:::

## Conexiones

- Es la recomendación del [capítulo 13](13-medir.md) llevada a la práctica: medir, encontrar el sitio y tocar **solo** ese sitio.
- NumPy es justo esto: una rueda escrita en C, montada en Python.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/capitulos/modulo","texto":"El mismo encargo, un módulo para Python, hecho con Rust."},
{"libro":"sage","ruta":"/capitulos/doctests-cython","texto":"Cython: acelerar Python añadiéndole tipos."},
{"libro":"python","ruta":"/capitulos/como-funciona-python","texto":"Por qué un bucle de Python va despacio."}
]}
```

## La grieta

Con carriles, hilos y la memoria cerca, hemos exprimido el procesador. Pero en muchos ordenadores hay **otro**, pensado para dibujar juegos, que no tiene ocho núcleos ni dieciséis. Tiene miles.

Mojo nació, en buena parte, pensando en él.

## Ejercicios

1. **¿Qué moverías?** Un programa de Python hace esto. ¿Qué pasarías a Mojo?
   - Descarga un archivo: 3 segundos.
   - Lo recorre con un bucle, haciendo cuentas: 40 segundos.
   - Escribe el resultado en la pantalla: 0,01 segundos.

2. **Cambia los nombres.** Quieres que el módulo se llame `geometria` y tenga una función `area`. ¿Qué tres sitios de `cuentas.mojo` tienes que cambiar, además de la función?

3. **Dos en uno.** Añade a `cuentas` una función `es_primo(n)` que devuelva verdadero o falso.

4. **La cuenta de los viajes.** Hay que saber si son primos los números del 1 al 10 000. ¿Qué es mejor, llamar 10 000 veces a `es_primo` o llamar una vez a una función que los devuelva todos? ¿Por qué?

5. **Sin colarse.** Cambia `primos` para que, si le dan un número negativo, salga un error con tu propio mensaje. Pista: `raise Error("…")`.

::::{div}
:class: afondo
6. **¿Cuánto como mucho?** Tu función se lleva el 80 % del tiempo del programa, y en Mojo va 25 veces más rápida. ¿Cuánto más rápido va el programa entero?
::::

## Solucionario

1. Solo el bucle. La descarga depende de internet, y lo de la pantalla ya es rápido.
2. `PyInit_geometria`, `PythonModuleBuilder("geometria")` y `def_function[area]("area")`. Y el archivo, claro: `geometria.mojo`.
3. La función, y su línea `m.def_function[es_primo]("es_primo")`:

   ```text
   def es_primo(n: PythonObject) raises -> PythonObject:
       var k = Int(py=n)
       if k < 2:
           return PythonObject(False)
       var d = 2
       while d * d <= k:
           if k % d == 0:
               return PythonObject(False)
           d += 1
       return PythonObject(True)
   ```

4. Una vez. Cada llamada paga la aduana, y con números tan pequeños la aduana cuesta tanto como la cuenta.
5. Justo después de traducir:

   ```text
   var hasta = Int(py=n)
   if hasta < 0:
       raise Error("primos: el número no puede ser negativo")
   ```

::::{div}
:class: afondo
6. De 100 partes, 20 no cambian y 80 pasan a 80 / 25 = 3,2. Quedan 23,2, así que va **4,3 veces** más rápido, no 25. Es el mismo techo del ejercicio 6 del capítulo 16.
::::
