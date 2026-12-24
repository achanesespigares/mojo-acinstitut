---
title: Cómo leer este libro
subtitle: Qué necesitas y qué vas a ver
---

## Para quién es

Para ti, si ya has escrito algún programa en Python y quieres que vaya deprisa. No hace falta saber mucho: variables, `if`, bucles y funciones.

Si estás empezando a programar, empieza por el [libro de Python](https://python.antonychanes.com) y vuelve después. Mojo se le parece mucho, pero pide más: hay que decir de qué tipo es cada cosa y, más adelante, de quién es.

## Cómo es cada capítulo

Todos hacen el mismo camino:

1. Un **punto de partida** de la vida diaria, sin código.
2. La **pregunta** que sale de ahí.
3. La **idea**, en una tabla pequeña.
4. La **construcción**, con programas cortos.
5. Las **conexiones** con otros temas y otros libros.
6. Una **grieta**: algo que queda abierto y lleva al capítulo siguiente.
7. Los **ejercicios** y, al final del todo, el **solucionario**.

## Las dos rutas

Lo que no es imprescindible lleva la marca **A fondo**. Con este interruptor lo escondes, y el libro se sigue entendiendo:

```{anywidget} ../widgets/rutas.mjs
{}
```

::::{div}
:class: afondo
Esto es un trozo «A fondo». Si eliges la ruta base, desaparece.
::::

## Los visualizadores

Debajo de cada programa hay un visualizador. Pulsa **Paso ▶** y mira qué cambia.

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-1.json","titulo":"Un programa, paso a paso","etiqueta":"Prueba","idea":"No hace falta que lo entiendas todavía: es del capítulo 2. Mira solo cómo funciona.",
"notas":{
"2":"La línea marcada es la que se acaba de ejecutar. A un lado, sus datos: `edad` ya tiene valor.",
"3":"Cada dato dice su tipo y cuántos bytes ocupa. Un cuadradito es un byte.",
"4":"Lo que acaba de cambiar sale en color vino.",
"5":"Los datos que todavía no existen tienen el borde discontinuo.",
"6":"Si un dato cambia, se marca otra vez: ahora `edad` vale {edad}.",
"7":"Aquí abajo sale lo que escribe el programa."}}
```

El **modo predicción** esconde los datos antes de cada paso, para que digas tú primero qué va a pasar. Es como más se aprende.

Los visualizadores no calculan nada. Enseñan lo que vio el depurador de Mojo al ejecutar ese mismo programa, línea a línea.

## Instalar Mojo

Mojo funciona en Linux y en Mac. En Windows se usa dentro de WSL, el Linux que se puede instalar en Windows.

La forma más corta es con [uv](https://docs.astral.sh/uv/), un programa que prepara proyectos de Python:

```text
uv init prueba
cd prueba
uv add mojo
```

Crea ahí un archivo `hola.mojo` con esto:

```text
def main():
    print("Hola")
```

Y ejecútalo:

```text
uv run mojo hola.mojo
```

La [guía oficial](https://docs.modular.com/mojo/manual/install) cuenta otras formas de instalarlo.

## Con qué versión

Todo el libro está hecho y comprobado con **Mojo 1.3**. Es un lenguaje joven y cambia deprisa. Si algo no te funciona, mira primero tu versión con `mojo --version`.
