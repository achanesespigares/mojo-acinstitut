---
title: "Several numbers at once: SIMD"
subtitle: How many slices do you toast at a time?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You have a toaster with four slots. You put in four slices, push down the lever and, two minutes later, you have four pieces of toast.

With a single slice you'd also have waited two minutes. So, to make eight pieces of toast, you don't push the lever down eight times: you push it down **twice**.

One thing, though: there's only one lever. The four slices do the same thing, at the same time. And if you have ten slices, some slots stay empty in the last batch.

## The question

So far, our loops have made toast one slice at a time: they take a number, multiply it, add it, and go back for the next one.

But your computer's processor has slots for several numbers. How do you ask it to push the lever down with all of them full?

## The idea

| The toaster | In Mojo |
|---|---|
| Four slots | `SIMD[DType.float64, 4]`: a single value with four **lanes** |
| One lever for all of them | One operation, `a * b`, for all four lanes |
| The slices that don't fill a batch | A second loop, one at a time |
| Keeping only the ones that are done | A **mask** and `select` |

SIMD stands for *single instruction, multiple data*. Nearly all processors have had it for years. What's special about Mojo is that it's right at hand, as just another type.

## Building it

### 1 · One value with four lanes

When you create the value you say two things: what type the numbers are and how many there are.

:::{tip} Predict
`a` is 1, 2, 3, and 4. What will be in each lane of `a * a`? How many multiplications can you see written in the program?
:::

```{literalinclude} ../programs/14-simd-1.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-1.json","titulo":"One operation, four results","etiqueta":"1 · Lanes","idea":"Each column is a lane. The calculations go down the columns, without mixing. Only `reduce_add` brings them together.",
"notas":{
"2":"A single value, `a`, with four numbers inside: {a}. Each one has its own lane.",
"3":"Only one multiplication is written, but four are done: each lane times itself. You get {b}.",
"4":"The 10 is a single number. Mojo copies it into all four lanes and adds: {c}.",
"5":"`reduce_add` is the exception: it adds the lanes together and leaves a single number, {total}.",
"6":"It prints `total`."}}
```

Two rules, and you know nearly everything:

- The usual operations (`+`, `-`, `*`, `/`) work **lane by lane**. Lane 0 knows nothing about what happens in lane 1.
- To bring the lanes together you have to ask for it, with `reduce_add`, `reduce_max`, and their family.

The width is part of the type. Four lanes and eight lanes are two different types, and you can't add them. Mojo tells you before it runs anything:

```text
error: invalid call to '__add__': value passed to 'rhs' cannot be converted
from 'SIMD[.float64, 8]' to 'SIMD[.float64, 4]'
```

Also, the width has to be a power of two: 1, 2, 4, 8, 16… With three lanes, it doesn't compile.

And a surprise: you've been using SIMD throughout the book. `Float64` is short for `SIMD[DType.float64, 1]`, a toaster with one slot.

### 2 · A list, four at a time

Now for a real job: adding up the squares of a list of eight numbers. First, the usual way:

```{literalinclude} ../programs/14-simd-2.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-2.json","titulo":"One at a time","etiqueta":"2 · One lane","idea":"Look at the pass counter, at the top right. We'll compare it later.","enCarril":["x","total"],
"notas":{
"2":"Eight numbers in a list.",
"3":"The total starts at {total}.",
"4":["The loop starts. `i` is {i}.","Another pass. `i` is {i}."],"4fin":"There are no numbers left. It has taken eight passes.",
"5":"It reads a number: {x}.",
"6":"It multiplies it by itself and adds it. The total so far is {total}.",
"7":"It prints the result."}}
```

Now, with a full toaster. It takes three changes: reading four numbers at once, keeping **four totals**, one per lane, and bringing them together at the end.

:::{tip} Predict
With eight numbers and four lanes, how many passes will the loop make? When it finishes, what will be in lane 0 of `sums`?
:::

```{literalinclude} ../programs/14-simd-3.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-3.json","titulo":"Four at a time","etiqueta":"3 · Four lanes","idea":"The numbers in burgundy are the ones just read from the list. Each one always lands in its own lane.",
"notas":{
"2":"The same list.",
"3":"`p` stores where the list starts in memory. You need it to read several numbers at once.",
"4":"Four totals, one per lane, all at zero.",
"5":["The loop starts. `i` is {i}.","`i` jumps four at a time. Now it's {i}."],"5fin":"There are no numbers left. Two passes were enough.",
"6":"A single read brings in four numbers: {x}.",
"7":["Each lane multiplies its number by itself and adds it to its own total: {sums}.","Again, on top of what was already there: {sums}. Lane 0 has the 1 and the 5: 1 + 25 = 26."],
"8":"And now all four are brought together: 26 + 40 + 58 + 80 = 204. The same as before."}}
```

Eight passes versus two, and the same 204.

Read it slowly, because it's the skeleton of nearly everything you'll do with SIMD: **read several, operate lane by lane, and bring them together at the end**.

### 3 · When they don't fit exactly

With ten numbers and four slots you get two full batches and two left over. What happens if we do nothing about it?

Something ugly. `unsafe_load` has the word *unsafe* in its name because **it doesn't check anything**: if you ask it for four numbers and there are two left, it reads the two that are there and another two from whatever comes after the list in memory. The result can be wrong, and nobody tells you.

The solution is the one you'd use in the kitchen: you do the full batches with the lever, and the leftover slices separately.

:::{tip} Predict
With ten numbers, how much is `len(v) // 4 * 4`? Which positions will the second loop go through?
:::

```{literalinclude} ../programs/14-simd-4.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-4.json","titulo":"Two full batches and two numbers left over","etiqueta":"4 · The remainder","idea":"Ten numbers and four lanes. The second loop picks up the two that don't fill a batch.",
"notas":{
"2":"Ten numbers. Ten isn't a multiple of four.",
"3":"Where the list starts in memory.",
"4":"Four totals at zero.",
"5":"10 divided by 4 makes 2 full batches; times 4, that's {full} numbers. Up to that point you can read four at a time without going past the end.",
"6":["First batch. `i` is {i}.","Second batch. `i` is {i}."],"6fin":"The next batch would start at 8 and there are only two numbers left. The loop stops here.",
"7":"It reads four: {x}.",
"8":"Each lane adds its square: {sums}.",
"9":"The lanes are brought together: {total}. The 9 and the 10 are still missing.",
"10":["Second loop, one at a time. `i` is {i}.","`i` is {i}, the last one."],"10fin":"That's all ten.",
"11":"It adds the square of a single number. The total so far is {total}.",
"12":"It prints the result."}}
```

That second loop takes care of **the remainder**. Forgetting it, or reading too much, is the most common mistake in this chapter.

### 4 · Each lane, its own way

There's only one lever, but sometimes you don't want the same thing for every lane. Say you only want to add up the passing grades.

Going one at a time, you'd write an `if`. With four lanes that doesn't work, and Mojo won't even let you compare:

```text
if grades > 5:
```

```text
note: constraint failed: Strict inequality is only defined for `Scalar`s;
did you mean to use `SIMD.gt(...)`?
```

It's right. There are four grades: some pass and others don't. What should the `if` do?

What you do is ask all four lanes and store the four answers. That's a **mask**: a `True` or a `False` per lane. `ge` means *greater than or equal to*.

:::{tip} Predict
The grades are 7, 3, 9, and 4. Which mask do you get? And what will be left in the lanes of the failing grades?
:::

```{literalinclude} ../programs/14-simd-5.mojo
:language: text
```

```{anywidget} ../widgets/carriles.mjs
{"archivo":"datos/trazas/14-simd-5.json","titulo":"A mask instead of an if","etiqueta":"5 · Mask","idea":"All four are asked at once, and each lane stores its own answer.",
"notas":{
"2":"Four grades: {grades}.",
"3":"Greater than or equal to 5? Each lane answers for itself: {passing}.",
"4":"`select` looks at the mask. Where there's a `True`, it leaves the grade; where there's a `False`, it puts a zero: {points}.",
"5":"The mask, just as Mojo prints it.",
"6":"The grades, now filtered.",
"7":"Adding the zeros changes nothing: 7 + 9 = 16."}}
```

Notice that no lane has been skipped. All four did the same work, and where we didn't want the grade, we put a zero.

### 5 · How many slots does your computer have?

It depends on the processor and on how much room each number takes up. You can ask your computer:

```text
from std.sys import simd_width_of

def main():
    print(simd_width_of[DType.float64]())
    print(simd_width_of[DType.float32]())
    print(simd_width_of[DType.int8]())
```

On the computer where I prepared this chapter you get 8, 16, and 64. That's 64 bytes in all three cases: enough for eight numbers of 8 bytes, sixteen of 4, or sixty-four of 1. On yours you may get something else.

And does it make a difference? I added up the squares of 8192 numbers with different widths, the way we learned in chapter 13: many times, and taking the median.

| Lanes | Time | Compared with one |
|---:|---:|---:|
| 1 | 9.96 µs | |
| 2 | 4.89 µs | 2.0 times faster |
| 4 | 2.49 µs | 4.0 times faster |
| 8 | 1.40 µs | 7.1 times faster |
| 16 | 0.72 µs | 13.8 times faster |
| 32 | 0.60 µs | 16.6 times faster |
| 64 | 0.63 µs | 15.8 times faster |

Measured with Mojo 1.3 on a 2.1 GHz Intel Xeon. A microsecond (µs) is a millionth of a second.

Up to eight, more or less what you'd expect: twice the lanes, half the time. The strange part comes next. If there are only eight slots, why is sixteen even faster?

Because Mojo splits the sixteen into two groups of eight, and that makes **two independent totals**. With only one, each addition has to wait for the previous one to finish. With two, while one waits, the other moves ahead. From 32 on there's nothing more to gain: the processor is full.

::::{div}
:class: afondo
### 6 · The order of the additions

The eight numbers in section 2 gave 204 both ways. That doesn't always happen. Add 0.1 a thousand times:

```text
one at a time:   99.9999999999986
four at a time:  100.00000000000034
```

Neither of them gives 100, and they don't agree with each other either. In binary, 0.1 doesn't fit exactly, and each addition rounds a little. If you change the order of the additions, the rounding changes.

The difference is ridiculously small, but it has consequences. A cautious compiler **can't change the order on its own**, because it would change your program's result. That's why a loop that adds up decimal numbers doesn't get faster by itself: you're the one who has to say that you don't care about the order. In Mojo you say so by writing four totals instead of one.

In C you say it with a compiler option. The same loop, with `gcc -O3`, takes about 5 µs. With `-ffast-math`, which gives it permission to reorder, it takes 1.5.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python with NumPy | C |
|---|---|---|---|
| Adding up the squares | The loop in section 3 | `(v * v).sum()` | The usual loop |
| Who divides it into lanes | You, or `vectorize` (chapter 15) | NumPy, internally | The compiler, with `-O3` |
| Who takes care of the remainder | You, or `vectorize` | NumPy | The compiler |
| Only the passing grades | A mask and `select` | A mask and `np.where` | An `if` in the loop |
| 8192 numbers | 1.4 µs with 8 lanes | 5.7 µs | 5 µs; 1.5 with `-ffast-math` |

Measured on the same computer, with Mojo 1.3, NumPy 2.5 on Python 3.13, and GCC 13.3. A Python loop, without NumPy, takes 175 µs.
:::

## Connections

- Thinking about the operation on all of them at once, and not about the loop, is what MATLAB calls **vectorizing**. There you do it for clarity. Here you see what's underneath.
- The masks are the same ones that filter a vector in R, in Julia, or in NumPy.
- Four partial totals brought together at the end: the same idea is used to divide work among several threads (chapter 16) and to program a GPU (chapter 20).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"c","ruta":"/en/chapters/optimizer","texto":"The other side of the lever: GCC puts in the lanes all by itself, and you can see them in the assembly."},
{"libro":"matlab","ruta":"/en/chapters/vectorizing","texto":"From the loop to the operation with the whole vector, and how much you actually gain."},
{"libro":"matlab","ruta":"/en/chapters/indices-and-masks","texto":"Masks, for asking every element at once."},
{"libro":"julia","ruta":"/en/chapters/performance","texto":"A language where writing the loop is already fast, and the reason why."}
]}
```

## What is still missing

I wrote the 4 by hand, and the loop for the remainder too. Both of them bother me.

On another computer, the right width will be different. And the loop for the remainder is always the same: if I have twenty functions like this, I'll copy it twenty times, and in one of them I'll make a mistake. Can't Mojo take care of dividing up the work, while I only say what has to be done with each batch?

## Exercises

1. **By hand.** `a` has the lanes 2, 4, 6, and 8, and `b` has 1, 1, 2, and 2. What's in each lane of `a * b + a`? And what does `reduce_add` give?

2. **Counting batches.** You have 100 numbers and eight lanes. How many full batches do you get? How many numbers are left for the remainder?

3. **The highest one.** This program looks for the highest temperature out of eight. Fill in the two blanks. Hint: `max(a, b)` also works lane by lane.

   ```text
   def main():
       var t: List[Float64] = [12, 31, 8, 25, 19, 28, 33, 7]
       var p = t.unsafe_ptr()
       var largest = p.unsafe_load[width=4](0)
       for i in range(4, len(t), 4):
           largest = ______
       print(______)
   ```

4. **Find the error.** Somebody adds up the squares of a list of ten numbers with this loop and nothing after it. What does it do on the third pass? Why is that worse than getting an error?

   ```text
   for i in range(0, len(v), 4):
       var x = p.unsafe_load[width=4](i)
       sums += x * x
   ```

5. **How many pass.** With the grades 7, 3, 9, 4, 5, 10, 2, and 6 in a value with eight lanes, count how many are 5 or more. Hint: what happens if `select` chooses between ones and zeros?

6. **Will the toaster do?** In which of these jobs can you use the lanes without changing the idea?
   - Converting a thousand temperatures from Celsius to Fahrenheit.
   - Counting how many days were hotter than 30 degrees.
   - A treasure hunt: each clue says where the next one is.

::::{div}
:class: afondo
7. **With integers.** Section 6 says that the compiler can't reorder a sum of decimal numbers on its own. What about a sum of integers? Why?
::::

## Answers

1. First `a * b`: 2, 4, 12, and 16. Then `a` is added: **4, 8, 18, and 24**. `reduce_add` gives 54.
2. `100 // 8` is **12** batches, which cover 96 numbers. There are **4** left for the remainder.
3. `largest = max(largest, p.unsafe_load[width=4](i))` and `largest.reduce_max()`. The four lanes end up with 19, 31, 33, and 25, the largest in each column, and the result is **33**.
4. On the third pass `i` is 8, and it reads positions 8, 9, 10, and 11. The last two aren't in the list: they're whatever comes after it in memory. It's worse than an error because the program can finish as if nothing had happened, with a wrong number. And maybe it's right today and wrong tomorrow. You fix it with `full` and the loop for the remainder.
5. **Five**: 7, 9, 5, 10, and 6. We put a one where the grade passes and a zero where it doesn't, and we add them up:

   ```text
   var ones = SIMD[DType.float64, 8](1)
   print(grades.ge(5).select(ones, 0).reduce_add())
   ```

6. In the first two. The temperatures don't depend on one another, so each one goes in its own lane. Counting days is exercise 5. It doesn't work for the treasure hunt: until you've read one clue, you don't know where the next one is.

::::{div}
:class: afondo
7. With integers, yes. Adding integers gives exactly the same result in any order, because there's no rounding. In the [C book](https://c.antonychanes.com/en/chapters/optimizer) you can see GCC do it without anybody asking.
::::
