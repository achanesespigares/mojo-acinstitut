---
title: "Project: the Mandelbrot set"
subtitle: Does it escape or not?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

A game with one rule. You think of a number, and you start at zero. On each turn: **square what you have and add your number**.

With 1: 0, 1, 2, 5, 26, 677… It takes off.

With −1: 0, −1, 0, −1, 0… The same forever.

Some numbers escape and some don't. Which ones?

## The question

If you play the game with points in the plane instead of single numbers, and you paint black the ones that never escape, you get one of the most famous pictures in mathematics.

It takes a huge number of calculations. Shall we do it in the blink of an eye?

## The idea

| The game | In the program |
|---|---|
| Your number | A point, `c`: two coordinates |
| A turn | `z = z² + c` |
| “It has escaped” | It's more than 2 away from the center |
| How many turns it lasts | Its color |
| If it lasts 200 | Black: we say that it doesn't escape |

The 2 isn't a guess. It has been proved that, as soon as a point goes more than 2 away, it never comes back.

And the 200 is a decision. We can't play forever, so some black point might escape on turn 5000.

## Building it

### 1 · Following a point

:::{tip} Predict
There are six points. Which ones do you think escape? See whether they fall inside or outside the black part.
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/22-orbitas.json","tipo":"orbita","titulo":"The journey of a point","etiqueta":"1 · The rule","idea":"The cross is the chosen point, c. The blue path shows the places z goes through. Mojo calculated all the numbers."}
```

Some of them settle down. Others end up jumping between two places, or among four or eight, always in the same order. And others shoot off. All with the same rule.

How do you square a point? With complex numbers, and it comes to this: if the point is (x, y), its square is (x² − y², 2xy). That's all you need.

### 2 · A drawing on the screen

```{literalinclude} ../programs/22-mandelbrot-1.mojo
:language: text
```

```text
                                          .++..
                                        ....++++.
                                      ......+++....
                                   .......+####++......
                                ....+....++####++......+.
                          .........+##+############++++++.
                     ............+++###################+...
                  ..+...........+++####################+++.
               ......++++++++..++#######################+..
             .......+++#######++########################+..
           ......++++##########+########################...
     ################################################++....
           ......++++##########+########################...
             .......+++#######++########################+..
               ......++++++++..++#######################+..
                  ..+...........+++####################+++.
                     ............+++###################+...
                          .........+##+############++++++.
                                ....+....++####++......+.
                                   .......+####++......
                                      ......+++....
                                        ....++++.
                                          .++..
```

Twenty-five lines of characters, the first and the last of them blank, and you can already recognize it. The `#` is the black part.

### 3 · Now, for real

A 960 by 720 image is 691,200 points. With a limit of 200 turns for each one, the whole picture takes **30 million** turns.

Each point is independent of the others. It's exactly what a processor with lanes asks for: eight neighboring points in a batch.

:::{tip} Predict
The eight don't escape at the same time. One lasts 8 turns and another lasts 23. What do the ones that have already left do?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/22-tanda.json","tipo":"caen","titulo":"The ones that leave and the ones that wait","etiqueta":"3 · Lanes","idea":"These are eight points in a row from the picture, near the edge. Each column is a lane."}
```

They wait. There's only one lever, and nobody lets go of it until the last one finishes. That's why the program has a mask, `inside`: it only adds turns where there's still a `True`.

Is a lot of work wasted? Here, quite a bit. But in the whole picture **94%** of it is used, because neighboring points usually last about the same number of turns. The waste is at the edge.

### 4 · The complete program

```{literalinclude} ../programs/22-mandelbrot-2.mojo
:language: text
```

It needs the `max` package, because of `parallelize` ([chapter 16](16-threads.md)). As you read it, look for what you already know:

- `comptime LANES`: your processor sets the width, at compile time.
- `Batch` is a short name for a long type.
- `any(inside)`: is anybody left? If not, we're out, without getting to 200.
- `parallelize(row, HEIGHT, HEIGHT)`: one row per job. Each row writes to its own elements, with no shared whiteboard.
- The last part writes a `.pgm` file, the simplest image format there is: a few lines with the dimensions and one byte per point. Many image viewers open it, and if yours can't, any converter will turn it into a PNG.

### 5 · Measuring

| | Time | Compared with the first |
|---|---:|---:|
| Mojo, point by point | 66 ms | |
| 8 lanes | 14 ms | 4.6 times faster |
| 16 lanes | 9.0 ms | 7.4 times faster |
| 16 lanes and two threads | 5.2 ms | **12.7 times faster** |

These are medians of 21 runs, with Mojo 1.3 on a 2.3 GHz Intel Xeon with two cores.

The 16 lanes, when the processor only has 8, are the trick from chapter 14: two batches at once, and while one waits, the other moves ahead.

What about Python? The same calculation, with a loop, takes **1.9 seconds**. With NumPy, 1.1. Going from 1.9 seconds to 5 thousandths of a second makes it almost **400 times** faster.

How do I know they all do the same thing? I added up the turns of all the points: 30,461,580 in Python, in NumPy, and in Mojo, point by point and with lanes. Not one more, not one less.

With *Don Quixote* the threads didn't help, and here they do. The difference is in the work: there the time went into going back and forth to the cards. Here there are only calculations.

::::{div}
:class: afondo
### 6 · A lucky split

In chapter 16, splitting the primes into two halves went badly: one half cost much more.

Here the rows are also very different. The ones at the top leave right away, and the ones in the center, full of black, use up all 200 turns. And yet, with two threads and two halves, it takes 9.0 ms. Row by row, 8.3. Almost the same.

Why? Look at the picture. The top half is **the mirror image** of the bottom one: they cost exactly the same.

With four threads our luck would run out. The two in the center would get nearly all the black. Going row by row doesn't depend on luck, and that's why the program does it that way.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python with NumPy | Julia |
|---|---|---|---|
| A turn | `x * x - y * y + cx` | `z * z + c` | `z^2 + c` |
| No longer counting the ones that leave | A mask and `select` | A mask and `np.where` | A `break` at each point |
| Stopping when nobody is left | `any(inside)` | It doesn't do it here: it always does all 200 | The same `break` |
| Dividing work among cores | `parallelize` | It's hard | `Threads.@threads` |
:::

## Connections

- The eight lanes that wait for the slowest one are the threads twiddling their thumbs in [chapter 16](16-threads.md), on a small scale.
- Each point on its own, without writing to anybody else's place: it's the perfect program for the GPU in [chapter 20](20-gpu.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/en/chapters/rays","texto":"Another picture made with nothing but calculations: a ray tracer."},
{"libro":"sage","ruta":"/en/chapters/preparser","texto":"A language where complex numbers and exact calculations are built in."},
{"libro":"julia","ruta":"/en/chapters/parallelism","texto":"The same way of dividing work among cores, in Julia."}
]}
```

## And that's it

We started with a Python program that was almost a Mojo one. Since then you've seen who owns each piece of data, who lends it, and when it dies. You've made your own types. You've filled lanes, divided work among threads, and looked at what's close and what's far away. You've crossed over to Python and come back.

If you remember just one thing, let it be the order: **first make it work, then measure, and only then make it fast.** And always keep the slow version, which is the one that knows the truth.

Mojo is a young language and it changes fast. This book uses version 1.3. If something doesn't compile, first check whether it has been renamed or moved, as happened with `parallelize`. What's underneath (the bytes, the owners, the lanes) doesn't go out of date.

## Exercises

1. **By hand.** Play with c = −2 and with c = 0.5. Do they escape? On which turn do they go past 2?

2. **More turns.** Change `LIMIT` from 200 to 1000. What happens to the time? What about the black part? Does it grow or shrink?

3. **Zoom in.** The picture goes from −2.2 to 1 and from −1.2 to 1.2. Change the numbers to see the area from −0.8 to −0.7 and from 0.05 to 0.125. Why do you have to raise the limit too?

4. **Half of it for free.** The image is symmetric. How would you save half of the calculations?

5. **Double helping.** Get the 16 lanes from section 5 by changing a single line of the program. Why is 960 a convenient width?

::::{div}
:class: afondo
6. **Mandelbrot's cousins.** If instead of starting at 0 and adding the point, **you start at the point** and always add the same number, you get another picture: a Julia set. Make the version with characters, using (−0.8, 0.156).

7. **With fewer digits.** With `Float32` you'd have room for twice as many lanes. What do you lose? When would you notice?
::::

## Answers

1. With −2: 0, −2, 2, 2, 2… It gets to exactly 2 and **doesn't escape**: it would have to go past that. With 0.5: 0, 0.5, 0.75, 1.0625, 1.63, 3.15… **It escapes** on turn 5.
2. It takes quite a bit longer, because each black point now costs 1000 turns and not 200. The black part **shrinks** a little: some that lasted 200 don't last 1000.
3. `cx = -0.8 + 0.1 * …` and `cy = 0.125 - 0.075 * …`. Near the edge, the points take longer to make up their minds. With a low limit, many that aren't black would be painted black.
4. Calculate rows 0 to 359 and copy each one onto its mirror image: row `r` goes to row `HEIGHT - 1 - r`.
5. `comptime LANES = 2 * simd_width_of[DType.float64]()`. 960 can be divided by 8 and by 16, so there's no remainder.

::::{div}
:class: afondo
6. The beginning of `turns` changes, and so does what you add. With x from −1.6 to 1.6 and 70 columns:

   ```text
   def julia(x0: Float64, y0: Float64, limit: Int) -> Int:
       var x = x0
       var y = y0
       for n in range(limit):
           if x * x + y * y > 4:
               return n
           var new_x = x * x - y * y - 0.8
           y = 2 * x * y + 0.156
           x = new_x
       return limit
   ```

7. Precision. `Float32` has about 7 good digits, and `Float64` has about 16. In the whole image you can't see the difference with the naked eye. If you zoom in a lot, two neighboring points would end up being **the same number**, and the picture would break up into squares.
::::
