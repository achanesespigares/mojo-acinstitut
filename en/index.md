---
title: Mirar y ver · Mojo
subtitle: how your code thinks
---

You write Mojo almost like Python, and it can run like C. This book teaches what you need to know to make that happen.

*Mirar y ver* is Spanish for “to look and to see”. In each chapter there are short programs and, below each one, a viewer: you move forward line by line and see each piece of data, its type, how much room it takes up, and its value.

```{anywidget} ./widgets/rutas.mjs
{}
```

:::{note} Which version
All the programs have been run with **Mojo 1.3**. It's a young language and it changes fast: if something doesn't compile for you, first check your version.
:::

Start with [How to read this book](chapters/00-how-to-read.md).

**Part I · First steps**

1. [From Python to Mojo](chapters/01-python.md)
2. [Variables and types](chapters/02-variables.md)
3. [Deciding and repeating](chapters/03-deciding.md)
4. [Functions](chapters/04-functions.md)

**Part II · Who owns each piece of data**

5. [Values and copies](chapters/05-copies.md)
6. [Lending and changing](chapters/06-borrowing.md)
7. [Giving a value away](chapters/07-giving.md)
8. [When a value dies](chapters/08-last-use.md) (In depth)

**Part III · Giving data a shape**

9. [Your own types](chapters/09-types.md)
10. [Lists, dictionaries, and optionals](chapters/10-lists.md)
11. [Traits](chapters/11-traits.md)
12. [Calculating at compile time](chapters/12-comptime.md) (In depth)

**Part IV · Going fast**

13. [Measure before you run](chapters/13-measuring.md)
14. [Several numbers at once: SIMD](chapters/14-simd.md)
15. [Vectorizing a loop](chapters/15-vectorizing.md)
16. [Several threads](chapters/16-threads.md) (In depth)
17. [Keeping memory close](chapters/17-memory.md) (In depth)

**Part V · With the rest of the world**

18. [Python from Mojo](chapters/18-using-python.md)
19. [Mojo from Python](chapters/19-from-python.md)
20. [Reading a GPU program](chapters/20-gpu.md) (In depth)

**Part VI · Projects**

21. [The words of *Don Quixote*](chapters/21-quixote.md)
22. [The Mandelbrot set](chapters/22-mandelbrot.md)

:::{note} How to cite this book
Chanes Espigares, A. (2026). *Mirar y ver · Mojo · cómo piensa tu código* (version 0.1.0). AC Institut. [https://doi.org/10.5281/zenodo.25641642](https://zenodo.org/records/25641642)

That reference is for the original Spanish edition; you're reading its English translation. The version cited is stored on Zenodo and doesn't change. To recommend the book, use [https://doi.org/10.5281/zenodo.25641641](https://zenodo.org/records/25641641), which always leads to the latest one.
:::
