---
title: From Python to Mojo
subtitle: What if you got it already translated?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Somebody gives you a recipe written in Japanese, and you have a friend who knows Japanese.

You can call your friend and have them read it to you while you cook: one sentence, you do it; another sentence, you do it. It works. But if the recipe says “stir a hundred times”, your friend translates “stir” a hundred times.

Or you can ask your friend to translate the whole thing before you start. You turn on the stove a little later. After that, you cook without stopping.

And there's another advantage: if the recipe is missing a page, you find out before you've cracked the eggs.

## The question

Python works the first way: it reads your program and translates it as it runs.

Can you write almost the same thing, and have it translated before you start?

## The idea

| The recipe | On the computer |
|---|---|
| Somebody reads it to you while you cook | Python **interprets** |
| You get it already translated | Mojo **compiles** |
| Whoever translates it | The **compiler** |
| A page is missing | An error, before you start |

Mojo looks almost like Python. What changes is when it gets translated.

## Building it

### 1 · The first program

:::{tip} Predict
If you know Python, nearly everything looks familiar. Which two things wouldn't you write in Python?
:::

```{literalinclude} ../programs/01-python-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/01-python-1.json","titulo":"Hi, Vic","etiqueta":"1 · The first one","idea":"Mojo always starts at `main`. Step forward and watch the data appear.",
"notas":{
"2":"It creates the variable `name` and stores {name} in it.",
"3":"It creates `grade` and stores {grade}.",
"4":"`print` works the way it does in Python: it puts a space between things.",
"5":"It prints the second line, and the program ends."}}
```

The two new things:

- **`def main():`**. In Python you write the instructions directly in the file. In Mojo they go inside a function called `main`, and that's where the program starts.
- **`var`**. When you create a variable, you have to say so.

### 2 · No `var`, no variable

What if you forget it?

```{literalinclude} ../programs/01-python-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/01-python-2.json","titulo":"The var is missing","etiqueta":"2 · An error","idea":"When a program doesn't compile, the viewer points to the spot and explains the message.",
"traduce":"You've used `grade` without creating it. If you want a new variable, put `var` in front of it."}
```

It may seem fussy, but it's looking out for you. In Python, if you write `garde = 9` when you meant to change `grade`, another variable is silently created and the program goes on with the old grade. Mojo asks you, “Where did this one come from?”

You only write `var` **the first time**. To change the value later, write `grade = 9` and that's it.

### 3 · Errors, before you start

This program has a typo in the last line: it says `totl` instead of `total`.

:::{tip} Predict
Will it get as far as printing “Adding...”? Think about it for Python and for Mojo.
:::

```{literalinclude} ../programs/01-python-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/01-python-3.json","titulo":"A typo in the last line","etiqueta":"3 · Before you start","idea":"The error is at the end, but the compiler reads the whole program before running anything.",
"traduce":"I don't know `totl`. Did you mean `total`?"}
```

Mojo doesn't print anything. Python, with the same program, does:

```text
Adding...
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

Here it doesn't matter. But imagine three hours of calculation before that line. In Python you lose the three hours. In Mojo you find out in a second.

### 4 · `run` and `build`

There are two ways to use the compiler:

| Command | What it does |
|---|---|
| `mojo hello.mojo` | Translates and runs, all in one step |
| `mojo build hello.mojo` | Translates and leaves you a file, `hello`, to run whenever you want |

The first one is good while you're writing. The second one is for when the program is finished: you run the file with `./hello`, and it doesn't get translated again.

### 5 · Can you tell the difference?

Let's give it some work. Take a number. If it's even, divide it by two; if it's odd, multiply it by three and add one. Repeat until you get to 1. With 6 it takes eight steps: 6, 3, 10, 5, 16, 8, 4, 2, 1.

Of all the numbers below 300,000, which one takes the most steps? The program tries them all. The function that counts the steps is almost the same in the two languages:

```python
def steps(n):
    s = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 else n // 2
        s += 1
    return s
```

```text
def steps(start: Int) -> Int:
    var n = start
    var s = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 == 1 else n // 2
        s += 1
    return s
```

First in Python, then in Mojo. The winner is 230,631, with 442 steps, and both of them find it. But not at the same time:

| | Time |
|---|---:|
| Python | 1.60 s |
| Mojo, already translated | 0.09 s |
| Mojo, translating first | 0.71 s |

Measured with Python 3.13 and Mojo 1.3 on a 2.3 GHz Intel Xeon. It's the median of several runs.

About **18 times** faster, with almost the same code. And look at the third row: translating has a cost too. For a program that takes an instant and that you use once, it isn't worth it.

::::{div}
:class: afondo
### 6 · Why such a big difference

When Python sees `3 * n + 1`, it doesn't know what `n` is. It could be an integer, a decimal number, or a list. So each time, on every pass, it checks what `n` is, looks up how to multiply that, and stores the result in a new object.

Mojo's compiler knows from the beginning that `n` is an integer, because the program says so: `start: Int`. It writes the right multiplication just once, and the processor does it without asking.

So the speed doesn't come only from translating beforehand. It comes from **knowing the types**. And that's what the next chapter is about.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | C |
|---|---|---|---|
| When it's translated | Before | While it runs | Before |
| Where it starts | `def main():` | The first line | `int main(void)` |
| Creating a variable | `var grade = 8.5` | `grade = 8.5` | `double grade = 8.5;` |
| A typo in a name | Doesn't compile | Fails when it gets there | Doesn't compile |
:::

## Connections

- Behind the calculation in section 5 is the **Collatz conjecture**: people believe you always get to 1, but nobody has proved it.
- You can speed up the Python loop without leaving Python: you write only the slow part in Mojo. We'll do it in chapter 19.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/how-python-works","texto":"The other side: what Python does internally while it reads your program."},
{"libro":"c","ruta":"/en/chapters/compiling","texto":"Compiling, step by step, in the language that made it famous."},
{"libro":"rust","ruta":"/en/chapters/compiling","texto":"Another compiler that reads everything before it starts, and it asks more questions."}
]}
```

## What is still missing

I've written `var name = "Vic"` and `var grade = 8.5`, and nowhere have I said what each thing was. But I've just told you that the speed comes from knowing the types.

So how did Mojo know?

## Exercises

1. **Turn it into Mojo.** This program is in Python. What do you have to add?

   ```text
   price = 20
   price = price + 5
   print("That's", price, "euros")
   ```

2. **Who prints what?** The program in section 3 has the typo in the last line. What would you see on the screen with Python? And with Mojo?

3. **Find the two errors.**

   ```text
   def main():
       var points = 10
       ponits = 20
       Print(points)
   ```

4. **Is it worth it?** Translating the program in section 5 takes about 0.6 s, and Mojo takes 0.09 s each time you use it. Python takes 1.6 s. If you use it just once, who finishes first? What if you use it ten times?

5. **By hand.** With the rule in section 5, how many steps are there from 7 to 1?

## Answers

1. You have to put it inside `main` and write `var` the first time. Only the first:

   ```text
   def main():
       var price = 20
       price = price + 5
       print("That's", price, "euros")
   ```

2. With Python, “Adding...” and then the error. With Mojo, only the error: nothing has run.
3. `ponits` doesn't exist: it's a typo for `points`, and Mojo thinks you want to create another variable. `Print` doesn't exist either: capital letters matter, so it has to be `print`.
4. Once: Mojo, with 0.71 s versus 1.60. Ten times: with Mojo it's 0.6 s to translate and ten times 0.09, **1.5 s** in all. With Python, **16 s**. You pay for the translation only once.
5. **16 steps**: 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1.
