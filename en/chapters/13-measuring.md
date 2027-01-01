---
title: Measure before you run
subtitle: How long does the elevator take?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

How long does the elevator in your building take to get to your floor? About twenty seconds.

One day, a neighbor held the door open while unloading the groceries. Ten minutes. Has the elevator changed? No. Something happened that has nothing to do with it.

If you had only measured that day, you'd say your elevator is a disaster.

## The question

In Part IV we're going to make programs run fast. But first we need a way to tell whether they really do.

How do you measure a program without letting the neighbor fool you?

## The idea

| The elevator | In Mojo |
|---|---|
| Looking at the clock when you get in and when you get out | `perf_counter_ns()`, before and after |
| Not trusting a single trip | Measuring many times |
| Ignoring the day the neighbor held the door | Using the **median** |
| Making sure it actually goes up | `keep`, so that the work doesn't get skipped |

## Building it

### 1 · A stopwatch

`perf_counter_ns` gives the time in **nanoseconds**. There are a billion of them in a second. You look twice and subtract.

```{literalinclude} ../programs/13-measuring-1.mojo
:language: text
```

I ran it four times in a row, without touching anything:

```text
5000.0 in 5997 ns
5000.0 in 5948 ns
5000.0 in 5796 ns
5000.0 in 6155 ns
```

About 6000 nanoseconds: six millionths of a second to add up ten thousand numbers. And every run gives a different time.

Which one is the right one?

### 2 · Sixty-one times

Let's measure the same thing 61 times, one after another. I'll explain `keep` in a moment.

:::{tip} Predict
Out of 61 measurements, a couple are sky-high because the computer was busy with something else. Which one gets thrown off more, the mean or the median?
:::

```{literalinclude} ../programs/13-measuring-2.mojo
:language: text
```

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/13-medidas.json","tipo":"medidas","titulo":"The same thing 61 times","etiqueta":"2 · Many times","idea":"These are three actual runs of the same program. Start with run 1.",
"notas":[
"The first measurement: {primera} ns. If you stop here, this is the number you take away. Is it a good one? You can't know yet.",
"Ten measurements. Nearly all of them are the same. That already tells you something.",
["All 61. And there's the neighbor, twice. The worst one took {mayor} ns, about fifty times longer. The program didn't change. The computer was doing something else.","All 61. Here the hiccup is smaller: {mayor} ns.","All 61, and not one hiccup. The slowest one was {mayor} ns. That happens too."],
["We line them up, from smallest to largest. The one in the middle is the **median**: {mediana} ns. The neighbor has gone to the far end and isn't in the way.","Lined up, from smallest to largest. The one in the middle is the **median**: {mediana} ns. The same as in run 1.","Lined up, from smallest to largest. The one in the middle is the **median**: {mediana} ns. The same as in the other two."],
["The mean is {media} ns. It's above **{bajo} of the 61** measurements. The two hiccups have dragged it up.","The mean is {media} ns, above {bajo} of the 61. It has moved too.","With no hiccups, the mean and the median are the same: {media} ns. But you only know that after you've looked."]]}
```

Switch from one run to another and look at the two figures. The median is the same in all three. The mean isn't.

I ran this program 60 times. In 29 of those runs there was at least one hiccup. That isn't bad luck: it's normal.

There's a reason to trust the low end. A program can take longer than it should for a thousand reasons, but **it never takes less time than the work needs**. Noise only adds.

### 3 · The compiler that skips the exam

Now for a nastier trap. This program measures the same sum twice.

:::{tip} Predict
The first time, the result isn't used for anything. Can you see it in the time?
:::

```{literalinclude} ../programs/13-measuring-3.mojo
:language: text
```

```text
not used:  31 ns
with keep: 5675 ns
```

Ten thousand additions in 31 nanoseconds? No. The thing is, **it hasn't done them**.

The compiler saw that nobody looks at the result and thought: why bother? It's right, and that's why Mojo programs are fast. But you wanted to measure that work.

`keep(x)` means “act as if somebody were going to look at `x`”. It doesn't change the value. It just keeps the calculation from being skipped.

:::{important}
If a measurement looks too good, the most likely thing is that the work hasn't been done.
:::

### 4 · Let Mojo measure it

Mojo comes with a benchmarking tool. It repeats the function until it has a stable measurement and gives you the summary.

```{literalinclude} ../programs/13-measuring-4.mojo
:language: text
```

```text
5.178795927698927 µs on average, in 1178793 runs
```

There's something new here: `trial` is **inside** `main`. A function like that can use what's around it, but it has to say so, in curly braces:

- `{imm v}`: it uses `v`, but only to look at it.
- `{mut v}`: it uses `v`, and can change it.

These are the loans from chapter 6. `imm` comes from *immutable*: it can't be changed. We'll use functions like this again in the coming chapters.

`run` gives the mean, and I've just been saying bad things about the mean. So what's going on? With more than a million repetitions, a hiccup hardly counts. With 61, it does.

### 5 · The recipe

Here's how the times in this part of the book were measured:

1. **Make sure it does the work.** Use `keep` on the result.
2. **Measure many times.** And take the median.
3. **Do it all on the same computer**, and say which one. On yours you'll get different numbers.
4. **With nothing else running.** While preparing chapter 16 I started two measurements at once and had to throw them out: they got in each other's way.

::::{div}
:class: afondo
### 6 · Which of the two is faster?

You have two versions. The medians are 5151 and 5163 ns. Does the first one win?

Look at how much each one moves when you repeat it. If the first one goes from 5148 to 5196 and the second one from 5150 to 5190, they overlap. The honest thing to say is “**I don't see a difference**”.

On the other hand, 5151 versus 1214 needs no discussion.

And another thing: even if the difference is real, does it matter? Gaining 2% in a function that takes a tenth of the program's time means gaining 0.2% overall. Before you speed something up, check whether that's where the time goes.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| A stopwatch | `perf_counter_ns()` | `time.perf_counter_ns()` | `Instant::now()` |
| A benchmarking tool | `std.benchmark`, with `run` | `timeit` | `criterion`, a separate library |
| Keeping the calculation from being skipped | `keep` | Not needed: Python doesn't skip it | `black_box` |
:::

## Connections

- The median holds up against outliers and the mean doesn't. It's basic statistics, and here you can see why it matters.
- Chapter 12 was about what the compiler does ahead of time. This one is about the work it saves itself.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/en/chapters/measuring","texto":"The work nobody looks at, told from Rust."},
{"libro":"go","ruta":"/en/chapters/measuring","texto":"A language with a built-in stopwatch."},
{"libro":"r","ruta":"/en/chapters/performance","texto":"Measuring before you speed things up, with vectors."},
{"libro":"julia","ruta":"/en/chapters/performance","texto":"Before you time it, count."}
]}
```

## What is still missing

Now we know how to measure: ten thousand additions, 5151 ns. More or less half a nanosecond per addition.

Is that a lot or a little? The loop takes a number, adds it, and goes back for the next one. One at a time. And it turns out that the processor has room for several.

## Exercises

1. **Mean and median.** Five measurements, in ns: 100, 101, 99, 100, and 600. Calculate the mean and the median. Which one would you report?

2. **What's wrong?** Somebody measures this and announces that they've found a way to add up ten thousand numbers in 40 ns.

   ```text
   var a = perf_counter_ns()
   _ = add_up(v)
   print(perf_counter_ns() - a)
   ```

3. **In seconds.** A program takes 2,500,000 ns. How many milliseconds is that? And how many times does it fit in a second?

4. **The fastest one.** Write `fastest(t)`, which takes the list of times and returns the smallest one. Why is that number useful too?

5. **Ten times more.** If adding up 10,000 numbers takes 5151 ns, how long do you expect adding up 100,000 to take? And what would you think if you got 5200?

::::{div}
:class: afondo
6. **Where to push.** A program takes 10 seconds. Function A takes 8 of them, and B takes 2. Which is better: making A twice as fast, or making B take no time at all?
::::

## Answers

1. The mean is 1000 / 5 = **200**. The median is **100**. I'd report the median: four of the five measurements are right next to it.
2. Nobody uses the result, so the compiler has skipped the sum. What's missing is `keep(add_up(v))`.
3. **2.5 ms**. It fits **400** times in a second.
4. For example:

   ```text
   def fastest(t: List[Int]) -> Int:
       var smallest = t[0]
       for x in t:
           if x < smallest:
               smallest = x
       return smallest
   ```

   It's useful because noise only adds: the smallest measurement is the one with the least noise.

5. About **51,500 ns**, ten times more. If I got 5200, I'd be suspicious: it probably hasn't done the work.

::::{div}
:class: afondo
6. With A twice as fast: 4 + 2 = **6 seconds**. With B at zero: **8 seconds**. A is better, even if the B option sounds more spectacular.
::::
