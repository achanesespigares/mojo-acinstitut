---
title: "Project: the words of Don Quixote"
subtitle: Which word does Cervantes use the most?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Take a fat book and a pencil. You go word by word, and for each one you make a tally mark on its card. If it's new, you start a card.

With *Don Quixote*, in the original Spanish, that's 383,633 tally marks. At one per second, without sleeping, it would take you more than four days.

## The question

Which word does Cervantes use the most? How many times does Sancho appear? And how many different words are there?

There's no longer a chapter to tell you which tool to use. First, make it work. Then, **measure**. And only then, make it run fast.

## The idea

| With a pencil | In Mojo | From which chapter |
|---|---|---|
| Opening the book | `open` and `read` | New |
| Seeing where each word starts and ends | A loop that looks at the bytes | 3 |
| The cards | A `Dict` | 10 |
| Sorting them | A `struct` and `sort` | 9 and 10 |
| Where does the time go? | Measuring by stages | 13 |

We have to set the rules before we start:

- A **word** is a run of letters. Anything else ends it: spaces, commas, dashes, numbers.
- Uppercase and lowercase count as the same. Accents do make a difference: `el` (“the”) and `él` (“he”) are two words.
- They're sorted from most to least frequent and, if they tie, in alphabetical order.

The text is in `textos/quijote.txt`, in the [book's repository](https://github.com/achanesespigares/mojo-acinstitut/blob/main/textos/quijote.txt). It's in the public domain, and the transcription comes from [Project Gutenberg](https://www.gutenberg.org/ebooks/2000). The books on C, C++, Rust, Go, and Haskell in this collection use the same one, so **we have to get the same result**.

## Building it

### 1 · Where does a word end?

In memory there are no letters, only numbers: **bytes**. `a` is 97 and `z` is 122. So far, easy.

But `é` doesn't fit in one byte. It takes up two: 195 and another one. So does `ñ`. The 195 warns you that a special letter is coming, and then you have to move forward two bytes at once.

:::{tip} Predict
“¡Él, SEÑOR!” (“Him, SIR!”) has 11 characters. How many bytes will that be? The `¡` takes up two as well.
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/21-corte.json","tipo":"corte","titulo":"Cutting text into words","etiqueta":"1 · The bytes","idea":"On top, the letter. In the box, its byte. The dot is the second half of a two-byte letter."}
```

Two markers, `i` and `j`. `i` stays where the word starts and `j` moves forward as long as there are letters. When it stops, the word is whatever lies between the two.

### 2 · The whole program

```{literalinclude} ../programs/21-quixote-1.mojo
:language: text
```

```text
383633 words, 22943 different
20769 que
18410 de
18272 y
10492 la
9876 a
8285 en
8265 el
6346 no
4769 los
4752 se
```

The winner is **que** (“that”). It's the same result as in the other five books. After it come `de` (“of”), `y` (“and”), `la` (“the”), `a` (“to”), `en` (“in”), `el` (“the”), `no` (“not”), `los` (“the”), and `se` (“himself”, “herself”).

You'll recognize nearly everything: `with open` closes the file when it's done, as in Python. `counts.get(w, 0) + 1` is the counter from chapter 10. And `return counts^` hands over the dictionary without copying it, as in chapter 7.

Look up any word you like:

```{anywidget} ../widgets/buscador.mjs
{"archivo":"datos/medidas/21-palabras.txt","titulo":"How many times does it appear…?","etiqueta":"The 22,943 words","idea":"The program wrote the list. Try it with and without the accent: él is “he”, and el is “the”. And ordenador is “computer”.","prueba":["quijote","sancho","dulcinea","rocinante","él","barcelona","ordenador"]}
```

### 3 · Where does the time go?

It works. Now, let's measure: 60 ms in all.

:::{tip} Predict
The program does four things: it reads the file, converts it to lowercase, counts, and sorts. Which one takes the longest?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/21-etapas.json","tipo":"etapas","titulo":"Four versions of the same program","etiqueta":"3 and 4 · Measuring and changing","idea":"Each bar is a version, split into its four stages. Step forward along with the text below.",
"notas":[
"The surprise: what takes the longest is **converting to lowercase**: 34 of the 60 ms, more than half. Counting, which looked like the big one, takes 19.",
"Lowercase, with lanes: from 34 ms to **0.25**. You can hardly see the strip. The whole program goes down to 24.",
"Without copying each word: counting goes from 18 to 14 ms. In all, 19.",
"With two threads: a median of about 18 ms. But it's anywhere from 15 to 22, depending on the run. It isn't an improvement you can count on."]}
```

I would have bet on counting. I would have spent the afternoon fine-tuning the dictionary, to gain a few milliseconds, with the actual problem in a line I wasn't even looking at: `.lower()`.

That's why you measure **first**.

### 4 · Three changes

**Lowercase with lanes.** `lower` works for any language in the world, and that costs time. We only need Spanish: add 32 to the capital letters. It's the same work for every byte, so 64 fit at once.

```{literalinclude} ../programs/21-quixote-2.mojo
:language: text
```

`simple` and `double` are masks, like the ones in [chapter 14](14-simd.md). `simple` marks the letters from A to Z. `double` marks the second half of a letter with an accent, which you can recognize because the **previous** byte is a 195 (in the program, `0xC3`). That's why two batches are read, one of them shifted by one place.

From 34 ms to 0.25. More than **a hundred times** faster.

**Without copying words.** The line `String(text[byte=i:j])` makes a new string for each word: 383,633 strings. You don't need them. The word **is already** in the book, so you only have to say where it starts and where it ends. That's a `StringSpan`: a borrowed piece, with no copy.

```text
def count_words(text: StringSpan) raises -> Dict[StringSpan[text.origin], Int]:
```

The type says something more: `text.origin`. The cards are made of pieces **of that text**, and Mojo won't let the text die before they do. These are the loans from [chapter 6](06-borrowing.md), standing guard.

**Two threads.** Each one takes half the book, with its own cards, and at the end you bring the cards together. It's done right and it gives the correct result. But sometimes it gains 3 ms and sometimes it loses them: you have to start up the threads and then put together 16,000 cards. More code, more things that can fail, and nothing guaranteed in return.

So **I've taken it out**. Knowing when to leave something out is also part of writing fast programs.

### 5 · The scare

With the first version of the lowercase function, I got this:

```text
383633 words, 22943 different
...
8264 el
```

The total is right. The number of different words is right. But `el` appears 8264 times, and it should be 8265. **One** is missing.

Do you see it? Since each batch looks at the byte before, I started at the second one. And the first one was left untouched. The first byte of *Don Quixote* is the E in “**E**l ingenioso hidalgo”, the first words of its full title (“The Ingenious Gentleman”). It was still a capital letter, the program didn't recognize it as a letter, and it counted a word `l`.

That's where the last two lines of `lowercase` come from.

One mistake in 383,633, in a result that looked perfect. I caught it because I had **the slow version** to compare with. When you speed something up, don't throw away the slow version: it's your test.

### 6 · What about the others?

The whole program, from when it starts to when it prints:

| | Time |
|---|---:|
| Python, with `Counter` | 115 ms |
| Mojo, the first version | 65 ms |
| Mojo, the final version | 28 ms |
| Rust, the one from the Rust book | 28 ms |
| C, the one from the C book | 24 ms |

All five print the same thing. Mojo ends up next to Rust, and C is a little ahead, with a table made by hand for this. The Python version is seven lines long and takes five minutes to write: if you only need to do it **once**, Python wins.

Medians of 41 runs, with Mojo 1.3, Python 3.13, Rust 1.97, and GCC 13.3, on a 2.3 GHz Intel Xeon.

::::{div}
:class: afondo
### 7 · The final version

This is the program with the two changes that stay. The one with two threads is in [`en/programs/21-quixote-4.mojo`](https://github.com/achanesespigares/mojo-acinstitut/blob/main/en/programs/21-quixote-4.mojo), in case you want to look at it.

```{literalinclude} ../programs/21-quixote-3.mojo
:language: text
```
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| Reading | `open` and `read` | `open` and `read` | `fs::read_to_string` |
| Counting | `Dict` and `get` | `Counter` | `HashMap` and `entry` |
| Not copying words | `StringSpan` | With strings, it always copies | `&str` |
| Sorting | `sort` with `goes_first` | `most_common` | `sort_by` |
:::

## Connections

- A hundred words, out of almost 23,000, make up **more than half** of the book. It happens in every language, and it's called Zipf's law.
- Using the slow version as a test works for everything: it's the idea behind **testing**.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"c","ruta":"/en/chapters/words","texto":"The same job, with the hash table made by hand."},
{"libro":"rust","ruta":"/en/chapters/words","texto":"From C to Rust, without removing or adding anything."},
{"libro":"go","ruta":"/en/chapters/words","texto":"Don Quixote, counted by goroutines."},
{"libro":"cpp","ruta":"/en/chapters/words","texto":"And with the pieces from the C++ library."}
]}
```

## What is still missing

Here the lanes have worked miracles in one place and the threads haven't helped at all. The real work was going back and forth to the cards.

What's missing is the opposite kind of problem: no files, no cards, just calculations. An enormous number of them. And there's a prize: at the end you get a picture.

## Exercises

1. **The next ones.** Change the program so that it prints numbers 11 to 20.

2. **Just once.** How many words appear only once in the whole book? What share of the different ones is that?

3. **The longest one.** Find the word with the most bytes. Can you be sure it has more letters than any other?

4. **What about numbers?** What would you change in `letter_length` so that “1605” counted as a word?

5. **The scare again.** Somebody tests `lowercase` only with the phrase “hello WORLD”, and it works. Why haven't they seen the bug? Which phrase would you have tried?

6. **Is it worth it?** Counting and sorting now take 17 of the 19 ms. If somebody suggests reading the file twice as fast (it's 1.6 ms), what do you tell them?

## Answers

1. `for k in range(10, 20)`. You get con (“with”, 4275), por (“by”, 3945), lo (“it”, 3492), las (“the”, 3486), le (“him” or “her”, 3420), su (“his” or “her”, 3388), don (“Don”, 2714), del (“of the”, 2536), me (“me”, 2345), and como (“like”, 2270).
2. **11,151**, almost half of the different ones:

   ```text
   var only_once = 0
   for f in cards:
       if f.count == 1:
           only_once += 1
   ```

3. **bienintencionadamente** (“with good intentions”), with 21 bytes. In general, you can't be sure: a word with accents uses more bytes than letters. In this case you can, because it has no accents and the others have fewer bytes, and there are never more letters than bytes.
4. Make it return 1 between 48 and 57 as well, which are `0` to `9`.
5. Because its first letter was already lowercase. You have to test the **edge cases**: a phrase that starts with a capital letter, one that ends with an accented letter, a single letter, and an empty string.
6. It would save 0.8 ms out of 19, or 4%. There are better places to look.
