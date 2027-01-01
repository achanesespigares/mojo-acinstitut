---
title: Vectorizing a loop
subtitle: What if the toaster filled itself?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

In the previous chapter we filled the toaster by hand. Four slices, lever. Four more, lever. The two left over, separately.

In a hotel kitchen they don't do it that way. They put the bread on a conveyor belt and the machine divides it up: full batches as long as it can, and at the end whatever is left.

Whoever works there only has to decide one thing: **what gets done to a batch**.

## The question

The loop for the remainder is always the same, and it's always where you make mistakes. Can we leave it to Mojo?

## The idea

| The conveyor belt | In Mojo |
|---|---|
| The machine that divides the bread up | `vectorize` |
| The slots | What goes in square brackets: `vectorize[4]` |
| How much bread there is | The first argument: `len(v)` |
| What gets done to a batch | A function you write, with `width` in square brackets |

## Building it

### 1 · You say what, it says how many

The function `batch` receives two things. In parentheses, `i`: where the batch starts in the list. In square brackets, `width`: how many numbers it gets **this time**.

:::{tip} Predict
Ten numbers and four lanes. How many times will `vectorize` call `batch`? And with which widths?
:::

```{literalinclude} ../programs/15-vectorizing-1.mojo
:language: text
```

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/15-tandas.json","tipo":"tandas","titulo":"The belt divides it up","etiqueta":"1 · vectorize","idea":"Try other numbers of lanes. The program is the same: only the number in square brackets changes."}
```

There's no loop. Not the one for the batches, and not the one for the remainder. `vectorize` has made two calls with width 4 and two with width 1.

And the code in `batch` hasn't noticed. `x * x` works just as well with four numbers as with one, because a `Float64` is also SIMD, with one lane.

Look at the line with the curly braces, `{imm p, mut total}`. As in chapter 13, the function says what it uses from outside: `p`, just to look at, and `total`, to change it.

### 2 · Let the computer set the width

The first problem we left open in chapter 14 was that 4 written by hand. `simd_width_of`, which looks at your processor at compile time, solves it.

:::{tip} Predict
This program doesn't add anything up: it **changes** each temperature. What has to be done with the result of each batch?
:::

```{literalinclude} ../programs/15-vectorizing-2.mojo
:language: text
```

```text
[32.0, 50.0, 68.0, 86.0, 98.60000000000001, 212.0, -40.0, 59.0, 77.0, 41.0]
```

`unsafe_store` is the partner of `unsafe_load`: it writes the whole batch at once, in the same place it came from.

And now this function works on any computer, however many numbers you have. Ten, a thousand, or three.

### 3 · How much do you gain?

With 8192 numbers and the recipe from chapter 13:

| | Changing each number | Adding up the squares |
|---|---:|---:|
| The usual loop | 2.17 µs | 8.42 µs |
| `vectorize`, with 8 lanes | 1.14 µs | 1.21 µs |
| | 1.9 times faster | **6.9 times faster** |

Measured with Mojo 1.3 on a 2.3 GHz Intel Xeon. It isn't the same computer as in chapter 14, and that's why the numbers don't match.

By hand, with the loop for the remainder and everything, the first job takes the same time: 1.14 µs. The convenience costs nothing.

But there's something strange. Why is it only twice as fast in one column and almost seven times as fast in the other?

Because in the first one, **the usual loop was already fast**. Changing one number doesn't depend on the others, so the processor starts on the next one without waiting for the previous one to finish.

In the sum it does have to wait: each addition needs the previous total. With lanes, every wait covers eight numbers. But that changes the order of the additions, and with decimal numbers the result changes a little. That's for you to decide. Using `vectorize` is how you say yes.

### 4 · What you can't divide up

`vectorize` divides up work that can be done in any order. This loop isn't like that:

```text
for i in range(1, len(v)):
    v[i] = v[i] + v[i - 1]
```

Each element needs the previous one to be **already done**. If you take four at once, three of them read an old value.

The question you have to ask is a short one: *does this pass need anything from the previous pass?*

- If not, go ahead.
- If it's only for a running result (a total, a maximum), you can do it too.
- If it needs the exact result of the previous pass, you can't.

::::{div}
:class: afondo
### 5 · Why the width goes in square brackets

`batch[width: Int]` receives the width at compile time, as in chapter 12. There's a good reason for it.

`vectorize[8]` uses `batch[8]` and `batch[1]`. The compiler makes **two different functions**, each one with its own instructions. Neither of them asks “how many do I get?”. They already know.

Try this: ask for 16 lanes for ten numbers. Not even one batch fits, and you get ten calls of width 1. An enormous width isn't always better.

You can also ask it to do several batches per pass, with `vectorize[8, unroll_factor=4]`. In these two tests I saw no difference: 1.14 and 1.19 µs.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python with NumPy | Julia |
|---|---|---|---|
| Changing each number | `vectorize` and `batch` | `t * 1.8 + 32` | `t .* 1.8 .+ 32` |
| Who divides it up | `vectorize`, and you can see it | NumPy, internally | The compiler |
| Permission to reorder a sum | Using `vectorize` | `t.sum()` already does it its own way | `@simd` |
:::

## Connections

- [Chapter 14](14-simd.md) shows what happens inside each batch. This one shows who divides up the work.
- Before you divide work among several threads (chapter 16), you have to ask yourself the same question: does one pass need the previous one?

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"matlab","ruta":"/en/chapters/vectorizing","texto":"Writing the operation on the whole vector, without a loop."},
{"libro":"python","ruta":"/en/chapters/functions-as-values","texto":"Functions that are passed to other functions, and the ones that take something along from outside."},
{"libro":"c","ruta":"/en/chapters/optimizer","texto":"Which loops GCC vectorizes on its own, and which ones it doesn't."}
]}
```

## What is still missing

Our toaster is completely full. But look at the kitchen: there's another toaster next to it, turned off.

Your computer has several **cores**, and so far we've only used one. What if we put them all to work?

## Exercises

1. **The calls.** With `vectorize[8]` and 27 numbers, which calls are made? Give the width and the position of each one.

2. **Can it be done?** Which of these jobs can be divided into batches?
   - Raising all the prices by 10%.
   - Finding the highest price.
   - The balance of an account after each transaction.

3. **Twice as much.** Write `double(v)`, which multiplies each number in the list by 2, with `vectorize` and your computer's width.

4. **Find the error.** This doesn't compile. What's wrong?

   ```text
   def batch[width: Int](i: Int) {imm p, imm total}:
       total += p.unsafe_load[width=width](i).reduce_add()
   ```

5. **The distance.** Given two lists `a` and `b` of the same length, add up `(a - b)²` for all the pairs. Hint: you need two pointers.

::::{div}
:class: afondo
6. **The expensive remainder.** With 64 lanes and 63 numbers, how many calls are there? And with 8 lanes? What does that tell you about asking for a very large width when the list is short?
::::

## Answers

1. Three batches of 8, starting at 0, 8, and 16. And three of 1, at 24, 25, and 26. **Six** calls.
2. The first two. The balance needs the previous balance.
3. For example:

   ```text
   def double(mut v: List[Float64]):
       var p = v.unsafe_ptr()

       def batch[width: Int](i: Int) {mut p}:
           p.unsafe_store(i, p.unsafe_load[width=width](i) * 2)

       vectorize[simd_width_of[DType.float64]()](len(v), batch)
   ```

4. `total` changes, so it has to go with `mut`: `{imm p, mut total}`.
5. With `a` = 1, 2, 3, 4, 5 and `b` = 1, 1, 1, 1, 1 you get 0 + 1 + 4 + 9 + 16 = **30**:

   ```text
   def distance(a: List[Float64], b: List[Float64]) -> Float64:
       var p = a.unsafe_ptr()
       var q = b.unsafe_ptr()
       var total = 0.0

       def batch[width: Int](i: Int) {imm p, imm q, mut total}:
           var d = p.unsafe_load[width=width](i) - q.unsafe_load[width=width](i)
           total += (d * d).reduce_add()

       vectorize[4](len(a), batch)
       return total
   ```

::::{div}
:class: afondo
6. With 64 lanes, **63** calls, one at a time: not a single batch fits. With 8, seven batches and seven numbers left over: **14**. If the list is short, a large width gains you nothing.
::::
