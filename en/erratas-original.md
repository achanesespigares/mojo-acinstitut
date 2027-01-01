# Erratas del original en español

Lo que han visto los seis revisores de la edición en inglés (1·I·2027) al comprobar cada afirmación ejecutándola con Mojo 1.3.0 y Python 3.13. El español no se ha tocado: lo decide Tony.
En inglés están ya corregidas (ver `en/diferencias.txt`), salvo las que dicen «en inglés, igual».

## Las que más importan

- `programas/22-mandelbrot-2.mojo`. El dibujo sale al revés de lo que dice el capítulo: el conjunto, «lo negro», sale **blanco**. El programa escribe 255 donde `n == TOPE`, y en un `.pgm` el 0 es negro y el 255 es blanco. Basta con `0 if n == TOPE else …` (ejecutado: los 137 046 puntos de dentro pasan a 0, y nadie más vale 0). En inglés se hace con una regla de `en/nombres.txt`: si se corrige el español, se borra.
- `capitulos/15-vectorizar.md`, apartado 3. «El compilador ya había puesto carriles por su cuenta» y «En la suma no se atreve». Mojo 1.3 no pone carriles en ninguno de los dos bucles: en el ensamblador hay un `vfmadd…sd`, de un número en un número, también para `sapphirerapids`, `x86-64-v4` y `znver4`, y tampoco con enteros. Los datos del libro lo confirman: el bucle de siempre y `vectorize` con 1 carril tardan lo mismo (2166 ns). La razón más probable es que en el primero cada número va por su cuenta y el procesador empieza uno sin esperar al anterior, y en la suma cada paso espera al total de antes.
  Propuesta: «Porque en la primera, **el bucle de siempre ya iba deprisa**. Cambiar un número no depende de los demás, así que el procesador empieza el siguiente sin esperar a que acabe el anterior.» / «En la suma sí tiene que esperar: cada una necesita el total de antes. Con carriles, cada espera sirve para ocho números. Pero eso cambia el orden de la suma, y con decimales cambia un poco el resultado. Eso tienes que decidirlo tú. Al usar `vectorize`, lo decides.»
- `capitulos/00-como-leer.md` y `capitulos/01-python.md`. Después de instalar con `uv add mojo`, `mojo --version`, `mojo hola.mojo` y `mojo build` dan «command not found»: hace falta `uv run` delante (probado con una instalación nueva). En inglés se avisa en el capítulo 0.
- `capitulos/19-desde-python.md`, apartado 6. La duda que se deja abierta tiene respuesta: `cuentas.so` **no** funciona donde no está Mojo. Necesita `libKGENCompilerRTShared.so`, que viene con él (`ImportError`, probado escondiendo la instalación).
- `capitulos/20-gpu.md`, ejercicio 4. El programa que se da por malo funcionaría: en Mojo 1.3, `map_to_host` espera por su cuenta. Está en el código que genera el compilador, y el ejemplo de la documentación (mojolang.org/docs/tools/notebooks) lee el resultado sin `synchronize`. No se ha podido ejecutar en una GPU.
- `capitulos/11-traits.md`, solución 3. «Una clave tiene que ser también `Copyable`». No: tiene que ser `Equatable` y `Hashable`. Lo de `Copyable` lo pide `sort`. El capítulo 9 (solución 6) lo dice bien.
- `capitulos/03-decidir.md`, ejercicio 2. «Este programa siempre dice «Aprobado»»: con un 3 no dice nada. Lo que no dice nunca es «Sobresaliente».

## Referencias y cuentas

- `capitulos/00-como-leer.md`, primer visualizador. «Los datos que todavía no existen tienen el borde discontinuo» sale en la línea 5, cuando ya existen los cuatro: no hay ninguno en pantalla.
- `capitulos/01-python.md`, La grieta. «Acabo de contarte que la velocidad viene de saber los tipos»: se cuenta en el apartado 6, que es «A fondo» y no lo ve quien va por la ruta base (en inglés, igual).
- `capitulos/02-variables.md`, apartado 4. «Acuérdate de la tostadora del capítulo 14»: el lector aún no ha llegado.
- `capitulos/04-funciones.md`, La grieta. «Y en el 4» quiere decir el visualizador 4, que está en el apartado 3. Y en la tabla, Python no cambia «la copia de dentro»: no copia nada.
- `capitulos/07-dar.md`, apartado 1. «Los 24 bytes de la dirección»: la dirección ocupa 8; los 24 son la caja entera.
- `capitulos/09-tipos.md`. Al borrar un nombre se descolocan los teléfonos que van detrás, no todos. La hucha admite «monedas» de 10 y de 5 euros. Y «los complejos los haremos en el capítulo 22»: allí se usa la fórmula, no se hace un tipo.
- `capitulos/10-listas.md`, ejercicio 4. Se titula «Contar letras» y cuenta notas.
- `capitulos/13-medir.md`, apartado 4. «La volveremos a usar en los dos capítulos que vienen»: en el 14 no sale; vuelve en el 15 y en el 16. Y en el apartado 5 se pide decir en qué ordenador se ha medido, pero el capítulo no dice cuál es el suyo (en inglés, igual).
- `capitulos/15-vectorizar.md`. En el visualizador, «el 8» es una posición: el número que hay ahí es el 9. Y en el ejercicio 4, «¿Qué falta?»: no falta nada, hay un `imm` que tendría que ser `mut`.
- `capitulos/16-hilos.md`, primer visualizador. «El tercer número» de `parallelize(trozo, 8, 8)` es el tercer argumento.
- `capitulos/17-cerca.md`, la escalera. Con 16 MB son 98 veces, no «más de cien»; lo son desde 32 MB.
- `capitulos/19-desde-python.md`, solución 4. Con esos números la aduana cuesta más del doble que la cuenta (51 y 22 ns), no «tanto como».
- `capitulos/21-quijote.md`. En el apartado 5, las líneas de `minusculas` que arreglan el susto son dos, no tres. Y la tabla de La idea manda al capítulo 3 por los bytes, y allí solo están los bucles.
- `capitulos/22-mandelbrot.md`. De las «veinticinco líneas» del dibujo se ven 23. La cabecera del `.pgm` son tres líneas, no una.

## Dudas, sin tocar en ningún idioma

- La portada dice que todos los programas se han ejecutado con Mojo 1.3. El de la GPU (capítulo 20) solo se ha compilado, y el capítulo lo dice.
- Capítulo 22, apartado 3. «Con 200 vueltas como mucho, salen 30 millones» parece una multiplicación, y 691 200 × 200 son 138 millones. En inglés se ha dicho de otra manera.
- Algunas cifras del texto no son las de `datos/medidas/`: 7,7 y 2,8 ms (capítulo 17, fichas; en los datos, 7,84 y 2,56), 24 µs (capítulo 16, `parallelize` vacío; en los datos, 25,2) y 0,5 ms (dos hilos, cada uno su cuenta; en los datos, 0,55).
- Capítulo 17, ejercicio 4. Con `Float32` «la diferencia debería ser mayor»: en el ordenador de la revisión no lo fue (8,4 veces con los dos tipos).
- Capítulo 6, ejercicio 4. La función se llama `vacia`, pero solo pone a cero la primera nota.
- Capítulo 14, apartado 6. «Un bucle que suma decimales no se acelera solo» vale para las sumas: GCC sí hace con carriles las multiplicaciones de ese mismo bucle.

## La web

- La cabecera se sale de la pantalla entre 320 y 340, 525 y 570, y 640 y 860 píxeles de ancho (hasta 194 píxeles). Pasaba en otros libros de la colección y se arregla en `estilo/ac-institut.css`, como en `git-acinstitut`. En inglés lo arregla `en/estilo-en.css`.
