---
title: Several threads
subtitle: Two bouncers and a single whiteboard
---

:::{note} An “In depth” chapter
This whole chapter is “In depth”. If you're following the core route, just remember one thing: **dividing up the work is easy; the hard part is keeping two threads from writing to the same place at once**.
:::

## Starting point

A club has two doors and a bouncer at each one. They have to know how many people have come in, and there's only one whiteboard.

Somebody comes in through door A. The bouncer looks at the whiteboard: 41. Does the math: 42. And goes to write it.

But just then somebody comes in through B. The other bouncer looked at the whiteboard a second earlier, and also saw 41. That bouncer writes 42 too.

Two people have come in and the whiteboard has only gone up by one. Both of them did everything right.

## The question

Your computer has several **cores**, and each one can do its own job. Each job in progress is called a **thread**.

How do you divide the work among several threads? And how do you avoid what happened with the whiteboard?

## The idea

| The club | In Mojo |
|---|---|
| A bouncer | A **thread** |
| Assigning the doors | `parallelize(chunk, 8)` |
| Both see 41 and write 42 | A **race**: an addition is lost |
| Each one counts in their own notebook | One element per thread, and adding them up at the end |

## Building it

### 1 · Eight chunks, two threads

Let's count the prime numbers up to 400,000. It's a lot of work, and it splits up well: each chunk looks at 50,000 numbers.

:::{note} You need to install one more thing
`parallelize` isn't in Mojo 1.3's standard library. It's in the `max` package, from the same authors: `pip install max`. In old tutorials you'll see `from algorithm import parallelize`. It isn't there anymore.
:::

```{literalinclude} ../programs/16-threads-1.mojo
:language: text
```

```text
[5133, 4459, 4256, 4136, 4060, 3953, 3980, 3883]
33860
```

`parallelize(chunk, 8)` calls `chunk(0)`, `chunk(1)`… up to `chunk(7)`, and divides them among the available threads. By the time the program goes on to the next line, **all eight are done**.

Look at `parts`: it has eight elements, and each chunk writes **only to its own**. Nobody gets in anybody's way.

:::{tip} Predict
My computer has two cores. One after another, the eight chunks take 31 ms. With two threads, will they take half as long?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/16-hilos.json","tipo":"hilos","titulo":"Who does what, and when","etiqueta":"1 · Dividing up","idea":"The times are real: each chunk wrote down which thread it was in, and when it started and finished. Burgundy is one thread and blue is the other.",
"notas":[
"A single thread does all eight chunks: {uno}. Look at how wide each one is. Chunk 7 takes almost three times as long as chunk 0, because large numbers take longer to check.",
"Two threads. Burgundy got chunks 0 to 3, and blue got 4 to 7. They take {dos}, not half. Burgundy, with the easy ones, finishes early and spends **{libre} twiddling its thumbs**.",
"The third argument asks for eight separate jobs, and each thread takes the next one as soon as it finishes. Now both are busy to the end: {tres}, almost half."]}
```

From 31.1 to 16.6 ms. The program is the same. What has changed is **how the work is divided**.

When the chunks don't all cost the same, it's better to make quite a few small ones than two very big ones.

### 2 · The whiteboard

Another job. A list has a million grades, and we have to count the passing ones. Two threads, half the list each, and a single counter.

:::{tip} Predict
First the two halves are counted one after the other: 545,454 passing grades. What will you get with both at once?
:::

```{literalinclude} ../programs/16-threads-2.mojo
:language: text
```

```text
one after the other: 545454
both at once:        365188
```

About 180,000 passing grades are missing. And there was no error message.

`num_passed += 1` looks like one thing, but it's three: **reading** the number, **adding** one to it, and **writing** it. Between reading and writing there's room for another thread.

I put two threads to work adding to the same counter, and wrote down each read and each write with its time. This is a real slice of what happened:

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/16-carrera.json","tipo":"carrera","titulo":"Both of them have read the same thing","etiqueta":"2 · The race","idea":"Each step is a read or a write, in the order in which they happened. All of this takes less than 200 nanoseconds."}
```

This is called a **data race**. And there's something worse about it than a wrong result.

I ran the program a hundred times. The run that was furthest off counted 291,353. But **21 times it gave the right number**.

Think about it. You try it at home, it works, you hand it in. And it fails on Tuesday.

:::{warning}
Mojo 1.3 compiles this program without a word. In chapter 6 we saw that it doesn't let you lend something to be changed in two places at once. Here, the compiler misses it. Rust, on the other hand, refuses to compile it. In Mojo, for now, it's up to you to watch out for it.
:::

### 3 · A notebook for each bouncer

The solution isn't to go slower. It's to stop sharing the whiteboard.

Each thread counts in its own variable, `mine`, and when it finishes it writes the total to **its own** element. The elements are added up at the end, when nobody is running anymore.

```{literalinclude} ../programs/16-threads-3.mojo
:language: text
```

```text
[272729, 272725] 545454
```

Sound familiar? It's what we did with the lanes in chapter 14: several partial totals, brought together at the end. What changes is who does them.

### 4 · What if there's no choice but to share?

There's a counter that does all three things in a single step, without anybody cutting in. It's called **atomic**:

```text
from std.atomic import Atomic

var num_passed = Atomic[Int64](0)
_ = num_passed.fetch_add(1)
print(num_passed.load())
```

It always gives 545,454. But look at what it costs:

| Counting a million grades | Time | Is it right? |
|---|---:|---|
| A single thread | 0.5 ms | Yes |
| Two threads, one whiteboard | | Sometimes |
| Two threads, an atomic counter | 11 ms | Yes |
| Two threads, each with its own count | 0.5 ms | Yes |

The atomic one takes **twenty times longer** than a single thread. The two threads spend all their time asking each other for the whiteboard.

And there's another surprise: with each one keeping its own count the result is right, but **nothing is gained**. Looking at a grade is so fast that the time doesn't go into counting, but into fetching the grades. We'll see that in the next chapter.

### 5 · When it isn't worth it

Starting up the threads has a cost too. On my computer, `parallelize` with two chunks that do nothing takes about **24 µs**.

In that time, a single thread adds up more than forty thousand numbers. So, with a short list, dividing the work means losing time.

| Divide it up if… | Don't divide it up if… |
|---|---|
| Each chunk has real work to do, like the primes | It's a short calculation |
| The chunks don't need each other | Each one waits for the previous one |
| Each chunk writes to its own place | They all write to the same one |

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| Dividing up the work | `parallelize` | `ThreadPoolExecutor` | `thread::scope` |
| Counting primes with two threads | Half the time | The same as with one | Half the time |
| If two threads write to the same place | It compiles, and the result is wrong | The result may be wrong | It doesn't compile |

In standard Python, threads take turns: only one runs code at a time. I tried it with primes up to 100,000: 88 ms with one thread and 91 with two. There are versions of Python without that limitation, but they aren't what you get by default. What I say about Rust comes from how it works; I haven't measured it.
:::

## Connections

- “Many to look at, or one to change” is the rule from [chapter 6](06-borrowing.md). Here you see what happens when it's broken.
- Chunks that don't depend on one another: it's the same question as for [vectorizing](15-vectorizing.md). And you can put the two together: threads on the outside, lanes on the inside.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/en/chapters/threads","texto":"The compiler that doesn't let you share the whiteboard."},
{"libro":"go","ruta":"/en/chapters/races","texto":"The same race, with a detector that finds it."},
{"libro":"julia","ruta":"/en/chapters/parallelism","texto":"All the ways two threads can cross paths."},
{"libro":"cpp","ruta":"/en/chapters/threads","texto":"Threads, locks, and atomics, one by one."}
]}
```

## What is still missing

Counting a million grades takes the same time with one thread as with two. I said that the time goes into **fetching** the grades.

Fetching them from where? Weren't they already in memory?

## Exercises

1. **By hand.** The counter is at 10. Thread A reads. Thread B reads. A writes. B writes. A reads and writes. What's the value at the end? How many additions have been lost?

2. **Is there a race?** Two threads are working at once. Which of these cases are dangerous?
   - Both read the same list and nobody changes it.
   - One writes to `parts[0]` and the other to `parts[1]`.
   - One changes `total` while the other reads it.

3. **Dividing up the work.** Six jobs take 1, 1, 1, 1, 4, and 4 minutes. Two people. How long do they take if one does the first three and the other the last three? What if each one takes the next job as soon as they finish?

4. **The highest grade.** Write a program that finds the largest number in a list of a million with two threads and no races. What does each thread store in its element?

5. **The proof.** A classmate says: “I've run it ten times and it always works, so there's no race”. What do you tell them?

6. **The ceiling.** A program takes 10 seconds. Of those, 2 can't be divided up. How long will it take, at the very least, with four cores? And with a thousand?

## Answers

1. A and B read 10. A writes 11, and B writes 11. Then A reads 11 and writes **12**. That's three additions and the counter has gone up by two: **one** has been lost.
2. Only in the third. Reading at the same time bothers nobody, and different elements don't step on each other.
3. The first way, one finishes in 3 minutes and the other in 1 + 4 + 4 = **9**. Taking the next one when they finish: each one does two short jobs and a long one, **6** minutes.
4. Each thread stores the largest number **from its own half**:

   ```text
   def half(k: Int) {imm grades, mut parts}:
       var largest = grades[k * 500_000]
       for i in range(k * 500_000, (k + 1) * 500_000):
           largest = max(largest, grades[i])
       parts[k] = largest

   parallelize(half, 2)
   print(max(parts[0], parts[1]))
   ```

5. Ten runs don't prove anything. The program in section 2 gets it right one time in five, and it still has a bug. You have to look at the code: do two threads write to the same place?
6. With four: 2 + 8 / 4 = **4 seconds**. With a thousand, a little over **2**. The part that can't be divided up sets the ceiling.
