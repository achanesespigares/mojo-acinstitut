---
title: Calculating at compile time
subtitle: What do you get done the night before?
---

:::{note} An In depth chapter
This whole chapter is “In depth”. If you're following the core route, just keep one sentence: **what goes in square brackets is decided before you start; what goes in parentheses, while the program runs**.
:::

## Starting point

A restaurant opens at one. At eleven there are already people in the kitchen: they chop onions, peel potatoes, and leave the broth ready.

At half past one a customer comes in and orders soup. It takes two minutes. Not because the cook works very fast, but because the broth was already there.

Not everything can be done ahead of time. You have to ask how they want their steak. But whatever **doesn't depend on the customer** gets done beforehand.

## The question

In a program there are also calculations that don't depend on anybody. Why do them every time it runs?

## The idea

| The restaurant | In Mojo |
|---|---|
| In the morning | At **compile time** |
| With the customer there | At **runtime** |
| “This one, ready beforehand” | `comptime` |
| What you need to know before opening | What goes in **square brackets** |

*Comptime* is short for *compile time*.

## Building it

### 1 · A factorial that was already done

:::{tip} Predict
Two factorials are requested. How many times will you see the function at work?
:::

```{literalinclude} ../programs/12-comptime-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/12-comptime-1.json","titulo":"One done beforehand and one done on the spot","etiqueta":"1 · comptime","idea":"Line 9 never runs. When the program starts, it's already done.",
"notas":{
"10":"`a` is already {a}, and `factorial` hasn't moved. The compiler calculated it.",
"11":"This one, on the other hand, is requested now: there's work to do.",
"2":"It starts at 1.",
"3":["It multiplies by {k}…","…and by {k}."],
"3fin":"There are no more.",
"4":"It's {f} so far.",
"5":"It returns {b}.",
"12":"Both of them, printed. Only one of them took any work."}}
```

Notice that `factorial` is **a normal function**. There's nothing special about it. The one who decides when the calculation is done is the one who asks for it: with `comptime`, beforehand; without it, now.

In chapter 2 we used `comptime VAT = 21`. It was this same thing, with a very easy calculation.

### 2 · Can you tell?

I've counted the prime numbers up to 200,000, of which there are 17,984, in both ways:

| | Compiling | Running |
|---|---:|---:|
| Without `comptime` | 0.77 s | 20 ms |
| With `comptime` | 0.82 s | 7 ms |

Measured with Mojo 1.3 on a 2.3 GHz Intel Xeon; medians.

Those 7 ms are what any program takes to start up and print a line. The calculation has disappeared from the second column and moved to the first. **It isn't free: you pay for it just once.**

### 3 · Brackets and parentheses

A Mojo function can have two doors:

```text
def repeat[times: Int](text: String):
```

- In **square brackets**, what has to be known before you start. They're called *parameters*.
- In **parentheses**, what arrives while it runs. They're the usual arguments.

You call it like this: `repeat[3]("hello")`. What if the 3 is in a variable?

```{literalinclude} ../programs/12-comptime-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/12-comptime-3.json","titulo":"The customer hasn't arrived yet","etiqueta":"3 · An error","idea":"Even though you can see that `n` is 3, it's a variable: it could change.",
"traduce":"A value that's only known at runtime can't go in square brackets. `n` is one of those."}
```

With `comptime n = 3` instead of `var n = 3`, it does work.

### 4 · Asking in the morning

If something is known before you start, it can also be **checked** before you start.

```{literalinclude} ../programs/12-comptime-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/12-comptime-2.json","titulo":"A one-sided die","etiqueta":"4 · Checking","idea":"`comptime assert` demands something at compile time. The six-sided die meets the condition. The other one doesn't.",
"traduce":"A condition isn't met, and it repeats the message we wrote ourselves: a die needs at least two sides. The culprit is `roll[1]`."}
```

The program with the impossible die **never comes into being**. It isn't that it fails when you roll it: it's that you can't build it.

### 5 · What it's actually used for

In programs that need to be fast, it shows up everywhere:

- `SIMD[DType.float64, 8]`: how many numbers go at once is decided at compile time, because each amount uses different processor instructions.
- `simd_width_of[DType.float64]()`: the compiler looks at your processor and fills in the number.
- `comptime for`: a loop that the compiler leaves already unrolled, pass by pass.

In Part IV you'll use it all the time.

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | C++ | Python |
|---|---|---|---|
| Done beforehand | `comptime A = factorial(5)` | `constexpr auto a = factorial(5);` | It doesn't exist |
| The function | A normal one | Marked with `constexpr` | — |
| Demanding something | `comptime assert` | `static_assert` | `assert`, at runtime |
| A number in brackets | `roll[6]` | `roll<6>` | — |
:::

## Connections

- The letters in *traits*, `[S: Shape]`, are the same thing: a parameter that, instead of a number, is a type.
- Doing beforehand what doesn't change is a general idea: a table of sines, an index, a cache.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/en/chapters/constexpr","texto":"`constexpr`: the same kitchen, in the morning."},
{"libro":"cpp","ruta":"/en/chapters/templates","texto":"Numbers and types in angle brackets."},
{"libro":"c","ruta":"/en/chapters/optimizer","texto":"What a compiler does ahead of time without being asked."}
]}
```

## What is still missing

For twelve chapters we've been saying that Mojo is fast, and I've given a few loose times. But times are deceptive: the first one you get is never the right one, and sometimes the compiler skips the very calculation you wanted to measure.

Before you run, you have to learn to measure.

## Exercises

1. **Beforehand or now?** Say which of these things could be done at compile time.
   - The squares of the numbers from 1 to 100.
   - The average of some grades that the user types in.
   - How many seconds there are in a year.

2. **Fix it.** What do you have to change so that it compiles?

   ```text
   def main():
       var sides = 20
       print(roll[sides](7))
   ```

3. **Brackets or parentheses?** You want a function that prints a string several times, with the user saying how many times at runtime. Where do you put the number of times?

4. **One more condition.** Write a function `average` that takes, in square brackets, how many grades there are, and that doesn't let the program compile if there are zero. The first line and the condition are enough.

5. **Do the math.** With the times in section 2, after how many runs does `comptime` pay off?

## Answers

1. The first one and the third one: they don't depend on anybody. The second one can't: until somebody types, there are no grades.
2. `sides` has to be known beforehand: `comptime sides = 20`.
3. In parentheses. It couldn't go in square brackets, because it isn't known yet.
4. For example:

   ```text
   def average[how_many: Int](grades: List[Float64]) -> Float64:
       comptime assert how_many > 0, "at least one grade is needed"
   ```

5. Compiling costs 50 ms more, and each run saves 13. By the **fourth** one it has paid off: 4 · 13 = 52.
