---
title: Leer un programa para GPU
subtitle: ¿Un cocinero estrella o mil ayudantes?
---

:::{note} Un capítulo A fondo
Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **en una GPU escribes lo que hace un hilo, y lo hacen miles a la vez, cada uno con su número**.
:::

:::{warning} Qué he podido comprobar y qué no
El ordenador con el que preparo este libro no tiene GPU. He **compilado** el programa para tarjetas de NVIDIA, de AMD y de Apple, y las tres versiones salen sin errores. No lo he **ejecutado** en ninguna. Por eso aquí no hay tiempos. Vamos a leerlo.
:::

## Punto de partida

Hay que pelar diez mil patatas.

Un cocinero estrella es rapidísimo y sabe hacer de todo. Mil ayudantes son más lentos y solo saben pelar. Pero son mil, y las patatas no dependen unas de otras.

Para inventar un plato, el cocinero. Para las patatas, los ayudantes.

## La pregunta

El cocinero es el procesador de siempre, la **CPU**. Los ayudantes son la **GPU**, la tarjeta gráfica.

¿Cómo se le dice a mil a la vez lo que tienen que hacer, sin escribir mil órdenes?

## La idea

| La cocina | En la GPU |
|---|---|
| Un ayudante | Un **hilo** |
| Una mesa de ayudantes | Un **bloque** |
| La orden, igual para todos | El **núcleo**: una función normal |
| El número de su camiseta | `global_idx` |
| Llevar las patatas a su cocina, y volver | Copiar la memoria, de ida y de vuelta |

La clave es la camiseta. La orden dice: *«pela la patata que tenga tu número»*. Una sola frase, y cada uno sabe cuál es la suya.

## Construcción

### 1 · El programa entero

Suma dos listas de catorce números. Es ridículo para una GPU, pero se ve todo.

```{literalinclude} ../programas/20-gpu-1.mojo
:language: text
```

Es largo, pero tiene dos partes que no se mezclan. `suma` se ejecuta **en la tarjeta**. `main`, en el ordenador, como siempre.

### 2 · Lo que hace un hilo

```text
var i = Int(global_idx.x)
if i < N:
    c[unsafe_offset=i] = a[unsafe_offset=i] + b[unsafe_offset=i]
```

Busca el bucle. No hay. `suma` no recorre nada: **suma dos números y termina**. El bucle es que la hacen dieciséis hilos.

:::{tip} Predice
Hay 4 bloques de 4 hilos, y 14 números. ¿Qué número lleva el hilo 1 del bloque 3? ¿Qué hacen los que sobran?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/20-bloques.json","tipo":"gpu","titulo":"Dieciséis hilos, una sola orden","etiqueta":"2 · global_idx","idea":"Las cuentas son de verdad, pero hechas en el procesador, de hilo en hilo. En una GPU, cada paso lo darían los dieciséis a la vez.",
"notas":[
"Todos tienen el mismo programa. Lo único distinto es quiénes son: en qué bloque están y qué sitio ocupan.",
"Con eso sale su número: **bloque por 4, más su sitio**. El hilo 1 del bloque 3 es el 3 · 4 + 1 = 13. Eso es `global_idx`.",
"Cada uno lee su pareja, `a[i]` y `b[i]`. Los dos últimos tienen el 14 y el 15, y solo hay números hasta el 13. Por eso está el `if`.",
"Y escribe en su casilla de `c`. Nadie escribe donde otro, así que no pasa lo de la pizarra del capítulo 16."]}
```

El `if i < N` es el **resto** del capítulo 14 con otra ropa. Los bloques son de cuatro, los números no, y a los que sobran hay que decirles que se estén quietos.

Aquí olvidarlo es igual de peligroso: escribirían fuera de la lista.

### 3 · Lo que hace el ordenador

La tarjeta tiene **su propia memoria**. No ve la tuya. Por eso `main` parece una mudanza:

1. `DeviceContext()`: habla con la tarjeta.
2. `enqueue_create_buffer`: pide sitio **allí**, tres veces.
3. `map_to_host`: abre ese sitio desde aquí para rellenarlo. Al salir del `with`, lo que has escrito está en la tarjeta.
4. `enqueue_function[suma]`: que hagan `suma`, en 4 bloques de 4.
5. `synchronize`: espera a que acaben.
6. `map_to_host` otra vez, para leer el resultado.

En los Mac con chip de Apple, la memoria es la misma para los dos. El programa se escribe igual.

*Enqueue* quiere decir **poner en la cola**. Tu programa no se queda esperando: deja el encargo y sigue. Si lees `c` antes de tiempo, puede que aún no esté. Para eso está el paso 5.

### 4 · Lo que recibe la tarjeta

Esto es de verdad: lo que Mojo genera para una tarjeta de NVIDIA. He dejado las líneas que importan.

```text
mov.u32       %r1, %tid.x          mi sitio en el bloque
mov.u32       %r2, %ctaid.x        mi bloque
mov.u32       %r3, %ntid.x         cuántos somos por bloque
mul.wide.u32  %rd11, %r2, %r3      bloque × cuántos
add.s64       %rd12, %rd11, %rd10  + mi sitio: ya tengo i
setp.gt.u64   %p1, %rd12, 13       ¿i es mayor que 13?
@%p1 bra      $L__BB0_2            entonces, a la salida
ld.global.b32 %r4, [%rd2]          leo a[i]
ld.global.b32 %r5, [%rd1]          leo b[i]
add.f32       %r6, %r4, %r5        sumo
st.global.b32 [%rd3], %r6          escribo c[i]
```

A la derecha, mi traducción. Compáralo con el visualizador: son los mismos pasos, uno detrás de otro.

Y fíjate en el 13. `N` era un `comptime`, y el compilador ha dejado la cuenta hecha: `i < 14` se ha convertido en «si es mayor que 13, fuera».

### 5 · Cuándo sí y cuándo no

La GPU es otra cocina, y hay que llevar allí las patatas. Si son catorce, tardas más en ir que en pelarlas.

| Para la GPU | Para la CPU |
|---|---|
| Millones de datos | Pocos datos |
| La misma cuenta para todos | Cada caso, distinto |
| Los datos se quedan allí un buen rato | Van y vienen a cada paso |
| Imágenes, simulaciones, redes neuronales | Un menú, un formulario, buscar una palabra |

La inteligencia artificial cae en la primera columna: multiplicar tablas de números enormes, una y otra vez. De ahí el interés.

### 6 · Si tú sí tienes una

Necesitas el paquete `max`, como en el capítulo 16. Guarda el programa y ejecútalo:

```text
pip install mojo max
mojo run 20-gpu-1.mojo
```

Si escribe «Aquí no hay GPU», es que no encuentra ninguna compatible. En esta versión, la lista incluye tarjetas de NVIDIA y de AMD, y los Mac con chip de Apple. La lista completa sale con:

```text
mojo build --print-supported-accelerators
```

`comptime if not has_accelerator()` se decide **al compilar**. Sin tarjeta, la parte de la GPU ni se prepara. Por eso el mismo archivo vale en cualquier ordenador.

:::{admonition} La misma idea en tres lenguajes
:class: seealso
| | Mojo | CUDA (C++) | Julia |
|---|---|---|---|
| Marcar lo que va a la tarjeta | Una función normal | `__global__` | Una función normal |
| Lanzarlo | `enqueue_function` | `suma<<<4, 4>>>(…)` | `@cuda threads=4 blocks=4` |
| Qué número soy | `global_idx.x` | `blockIdx.x * blockDim.x + threadIdx.x` | Se calcula igual |
| Tarjetas | NVIDIA, AMD y Apple | NVIDIA | Un paquete para cada marca |
:::

## Conexiones

- Carriles, hilos y GPU son la misma pregunta a tres tamaños: ¿una vuelta necesita la anterior? Si no, se reparte.
- `comptime` ([capítulo 12](12-comptime.md)) decide aquí qué parte del programa existe.
- Mover datos es lo caro, como en el [capítulo 17](17-cerca.md). Solo que ahora el supermercado está en otra ciudad.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"julia","ruta":"/capitulos/paralelismo","texto":"Repartir entre núcleos, el paso anterior a la tarjeta."},
{"libro":"matlab","ruta":"/capitulos/rendimiento","texto":"El techo del paralelismo, con números."},
{"libro":"cpp","ruta":"/capitulos/hilos","texto":"Hilos en el procesador, con el lenguaje del que nació CUDA."}
]}
```

## La grieta

Ya tienes todas las piezas: tipos, préstamos, listas, traits, carriles, hilos, Python a un lado y la tarjeta al otro.

Falta lo que más enseña: un problema entero, de principio a fin, sin que nadie te diga qué capítulo toca.

## Ejercicios

1. **Tu número.** Con bloques de 8 hilos, ¿qué `global_idx` tiene el hilo 5 del bloque 2? ¿Y en qué bloque está el hilo 30?

2. **Los que sobran.** Tienes 100 números y bloques de 16. ¿Cuántos bloques hacen falta? ¿Cuántos hilos no harán nada?

3. **Cambia la orden.** Escribe el núcleo `doble`, que multiplique por 2 cada número de `a` y lo deje en `c`.

4. **Encuentra el error.** ¿Qué puede salir mal aquí?

   ```text
   gpu.enqueue_function[suma](a, b, c, grid_dim=4, block_dim=4)
   with c.map_to_host() as aqui_c:
       print(aqui_c[0])
   ```

5. **¿Vale para la GPU?** Di sí o no, y por qué.
   - Aclarar una foto de 12 millones de píxeles.
   - Calcular los intereses de una cuenta, mes a mes.
   - Mirar si una contraseña es correcta.

6. **Carrera en la tarjeta.** Alguien quiere sumar todos los números de `a` y escribe esto en el núcleo: `total[unsafe_offset=0] += a[unsafe_offset=i]`. ¿Qué pasará?

## Solucionario

1. 2 × 8 + 5 = **21**. Y 30 = 3 × 8 + 6: está en el bloque **3**, y es su hilo 6.
2. **7** bloques, que son 112 hilos. **12** no harán nada.
3. Por ejemplo:

   ```text
   def doble(a: Pointer[Float32, MutAnyOrigin], c: Pointer[Float32, MutAnyOrigin]):
       var i = Int(global_idx.x)
       if i < N:
           c[unsafe_offset=i] = a[unsafe_offset=i] * 2
   ```

4. Falta `gpu.synchronize()`. El encargo está en la cola, y nadie ha dicho que haya que esperar a que termine. Más vale pedirlo siempre.
5. La foto, **sí**: la misma cuenta para cada píxel, y son muchos. Los intereses, **no**: cada mes necesita el anterior. La contraseña, **no**: es una sola cosa.
6. La pizarra del capítulo 16, con miles de porteros. Casi todas las sumas se pierden. Hay que hacer sumas parciales y juntarlas después.
