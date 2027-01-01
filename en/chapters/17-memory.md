---
title: Keeping data close
subtitle: Would you go to the supermarket for one egg?
---

:::{note} An “In depth” chapter
This whole chapter is “In depth”. If you're following the core route, just remember one thing: **go through the data in the order it's stored in**.
:::

## Starting point

You're making an omelet. The eggs can be in three places: on the counter, in the fridge, or at the supermarket.

From the counter, one second. From the fridge, ten. From the supermarket, half an hour.

That's why nobody goes to the supermarket for **one** egg. You bring home a dozen, leave them in the fridge, and put a few on the counter.

## The question

In chapter 16, two threads took the same time as one. They weren't working: they were **waiting for the data**.

Where is the data, and why does some of it arrive before the rest?

## The idea

| The kitchen | The computer |
|---|---|
| The counter | The L1 **cache**: very close and very small |
| The fridge | The L2 cache: bigger and a little farther away |
| The supermarket | Main **memory**: enormous and far away |
| The dozen | A **line**: 64 bytes that travel together |

The processor never fetches just one number. It fetches the whole line. **Eight** decimal numbers fit in 64 bytes.

## Building it

### 1 · The dozen

A matrix with 6 rows and 16 columns. In memory there are no rows or columns: the 96 cells are one after another, one row after the next.

A program asks each cell for its address, and that tells you which line it falls in.

:::{tip} Predict
You're going to read all 96 cells. By rows, how many times will you have to change lines? And by columns?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/17-lineas.json","tipo":"lineas","titulo":"Reading a matrix, cell by cell","etiqueta":"1 · The lines","idea":"In burgundy, the cell being read. With a border, the line it's in. Press Play, and then switch to “By columns”."}
```

The same 96 cells. By rows, 12 line changes. By columns, **96**.

In a matrix this small it doesn't matter, because the twelve lines easily fit on the counter. In a big one, by the time you come back to a line it has already been removed to make room. And you have to go and get it again.

### 2 · Now, on a large scale

A 4096 by 4096 matrix. That's almost 17 million numbers and 128 MB. The two functions do **the same additions**. The only thing that changes is which loop goes on the outside.

:::{tip} Predict
How much longer will it take by columns? 10% more? Twice as long?
:::

```{literalinclude} ../programs/17-memory-1.mojo
:language: text
```

| | Time |
|---|---:|
| By rows | 20 ms |
| By columns | 160 ms |

**Eight times longer.** Just for swapping two lines of code.

It's the median of 15 runs, with Mojo 1.3 on a 2.3 GHz Intel Xeon. That eight agrees with the dozen: by rows you use all eight numbers in each line, and by columns you use just one. It isn't an exact law. On your computer you may get six or twelve.

### 3 · The staircase

How far away is each place? You can measure it from outside.

The trick is a treasure hunt: a list in which each element says **which one is next**, in jumbled order. That way the processor can't get ahead. You repeat it with bigger and bigger lists, and see how long each read takes.

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/17-escalera.json","tipo":"escalera","titulo":"One read, depending on how far away it is","etiqueta":"3 · The staircase","idea":"The program is always the same. Only the size of the list changes.",
"notas":[
"Up to 32 KB, 1.3 ns per read. The whole list fits on the counter: this processor's L1 is 48 KB.",
"From 64 KB on it no longer fits, and you have to go to the fridge: between 4 and 5 ns. The L2 is 2 MB.",
"Past the L2, it jumps to 19 ns and keeps going up. There's a third cache, bigger and shared.",
"And with lists of 16 MB or more, between 127 and 168 ns. That's **a hundred times** what the counter takes, or more."]}
```

A single processor, the same instruction, and it takes 1.3 or 168 nanoseconds. It depends on where the data is.

The first two steps agree with what the manufacturer says. The last ones mix several things together, and from outside I can't fully separate them.

A warning: this is the worst case. If you read **in order**, the processor sees what's coming and asks for it ahead of time. That's why going by rows is so fast, even if the matrix doesn't fit in any cache.

### 4 · What you don't use travels too

Two ways of storing two million students.

```text
var cards: List[Student]     # each card, 8 pieces of data: 64 bytes
var grades: List[Float64]    # just the grades, one after another
```

You want the average of the grades. With the cards, each grade arrives with seven pieces of data nobody asked for: that's a whole line for a single number.

| Adding up two million grades | Time |
|---|---:|
| From a list of cards | 7.7 ms |
| From a list of grades | 2.8 ms |

Almost three times longer. That doesn't mean the cards are a bad idea. If you're going to use all of a student's data, keeping it together is best.

The question is always the same: **is what I'm going to use together stored together?**

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python with NumPy | Julia |
|---|---|---|---|
| How a matrix is stored | However you write it; here, by rows | By rows | **By columns** |
| Which order is better | Rows on the outside | Rows on the outside | Columns on the outside |
| Adding up the 4096 × 4096 one, the right way and the wrong way | 20 and 160 ms | 12 and 204 ms | Not measured |

I measured the NumPy ones adding row by row and column by column. In Julia, in MATLAB, and in R it's **the other way around**: they store the whole first column first. The same loop that does well here does badly there.
:::

## Connections

- Copying means going to the supermarket too. Copying this matrix takes 20 ms, the same as adding it all up. That's why [chapter 5](05-copies.md) makes such a fuss about copies.
- A list stores its numbers one after another. That's why it nearly always beats other structures that look smarter on paper.
- Now [chapter 16](16-threads.md) makes sense: two cooks don't go any faster if they're both waiting for the same bread.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"c","ruta":"/en/chapters/performance","texto":"The cache seen from C, and an array versus a linked list."},
{"libro":"julia","ruta":"/en/chapters/matrices","texto":"The language that stores by columns."},
{"libro":"rust","ruta":"/en/chapters/measuring","texto":"The shelf: what's next to it arrives sooner."}
]}
```

## What is still missing

Now we know how to measure, fill the lanes, divide work among threads, and keep the data close. Our programs are fast.

But they're on their own. Plots, tables, artificial intelligence: nearly all of that is written in Python, and we're not going to rewrite it. Can you use Python's libraries from Mojo?

## Exercises

1. **How many fit.** In a 64-byte line, how many `Int8` values fit? What about `Float32` values, which take up 4 bytes each?

2. **Which loop on the outside?** A table has 1000 students (rows) and 10 subjects (columns), stored by rows. You want the average for each subject. Your first impulse is to go subject by subject. Is there a way to go through it by rows?

3. **Where does it fit?** The L1 is 48 KB. Does a list of 5000 `Float64` values fit? What about one of 10,000?

4. **Guess.** With the 4096 matrix, you change `Float64` to `Float32`. How many numbers fit in each line now? Will the difference between rows and columns be larger or smaller?

5. **Write it.** Do exercise 2 with a table of 3 students and 2 subjects, `[5, 6, 7, 8, 9, 10]`, going through it by rows.

6. **By blocks.** To flip a matrix (so that the rows become columns) you have to read by rows and write by columns. One of the two always does badly. What do you gain if you do it in 8 by 8 squares?

## Answers

1. **64** and **16**.
2. Yes: keep all ten totals at once, one per subject, and go through the table student by student. Each row is read in one stretch and each grade goes to its own total.
3. 5000 × 8 = 40,000 bytes: **it fits**. 10,000 × 8 = 80,000: **it doesn't**.
4. **Sixteen**. By rows you use all sixteen, and by columns you use just one. The difference should be larger.
5. It prints `[7.0, 8.0]`:

   ```text
   def main():
       var t: List[Float64] = [5, 6, 7, 8, 9, 10]
       var averages: List[Float64] = [0, 0]
       for a in range(3):
           for j in range(2):
               averages[j] += t[a * 2 + j] / 3
       print(averages)
   ```

6. In an 8 by 8 square there are eight lines for reading and eight for writing. All sixteen fit on the counter, and each one is used completely before you let it go.
