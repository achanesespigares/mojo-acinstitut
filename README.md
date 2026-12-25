# Mirar y ver · Mojo · cómo piensa tu código

[![DOI](https://zenodo.org/badge/github/1509843675.svg)](https://doi.org/10.5281/zenodo.25641641)

Libro de Mojo para quien ya sabe algo de Python. Forma parte de la colección «Mirar y ver»: Jupyter Book 2 (motor MyST), dos rutas (base y «A fondo») y publicación en GitHub Pages, en <https://mojo.antonychanes.com>.

Completo: 22 capítulos en seis partes. Hecho y comprobado con **Mojo 1.3**.

## Estructura

```
myst.yml                      configuración e índice
index.md                      portada
capitulos/                    un fichero por capítulo
programas/                    los programas que enseñan los visualizadores
widgets/datos.mjs             el visualizador de datos: tipo, bytes, valor, dueña y montón
widgets/carriles.mjs          el visualizador de SIMD
widgets/deprisa.mjs           los visualizadores de medidas de las partes IV, V y VI
widgets/buscador.mjs          el buscador de palabras del Quijote
textos/                       el Quijote del capítulo 21
widgets/{rutas,hilo}.mjs      el interruptor de rutas y los enlaces a los otros libros
datos/trazas/                 lo que vio el depurador de Mojo, línea a línea
herramientas/trazar.py        ejecuta los programas en el depurador y escribe las trazas
herramientas/medir.py         repite las medidas de las partes IV, V y VI (MOJO_MAX: un Mojo con el paquete max) y las guarda en datos/medidas
herramientas/vista.py         una vista previa del libro en una sola página
comprobaciones/               lo que afirma el texto y no sale en un visualizador, con su salida
comprobaciones/errores/       programas que no deben compilar
estilo/                       piel AC Institut
.github/workflows/            publicación automática
```

## Trabajar con el libro

```bash
npm ci
npx myst start                                        # vista previa
MOJO=/ruta/a/mojo python3 herramientas/trazar.py      # tras cambiar un programa
MOJO=/ruta/a/mojo python3 herramientas/trazar.py --comprobar
```

Los visualizadores no calculan nada: solo enseñan las trazas.

## Cómo citarlo

Chanes Espigares, A. (2026). *Mirar y ver · Mojo · cómo piensa tu código* (versión 0.1.0). AC Institut. <https://doi.org/10.5281/zenodo.25641642>

Ese DOI lleva siempre a la 0.1.0. Para recomendar el libro en general, usa <https://doi.org/10.5281/zenodo.25641641>, que lleva a la última versión.

## Licencia

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Además, los programas escritos para el libro pueden copiarse, modificarse y compartirse libremente para aprender o enseñar. © Antonio Chanes Espigares · AC Institut.
