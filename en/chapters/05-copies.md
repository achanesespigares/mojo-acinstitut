---
title: Values and copies
subtitle: Do you share the document or send a copy?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You're planning a trip with a friend, and you have the list of things to take.

You can **share** the document with her. There's only one, and you both see it. If she crosses out the umbrella, it disappears for you too.

Or you can send her a **copy**. Now there are two lists. Hers is hers, and yours stays as it was.

Both are fine. What isn't fine is thinking you've sent a copy when you've shared the original.

## The question

In Python, if `a` is a list and you write `b = a`, you've shared it. You change something in `b` and it changes in `a`. It has happened to everybody at some point, and always on a Friday.

What does Mojo do?

## The idea

| The trip | In Mojo |
|---|---|
| Something small, like the departure time | It's **copied** automatically |
| The list of things | It isn't copied without permission |
| “I'm sending you a copy” | `a.copy()` |
| Where the list is | On the **heap**; the box only holds the address |

## Building it

### 1 · Numbers are copied

:::{tip} Predict
We add one to `b`. Will `a` change?
:::

```{literalinclude} ../programs/05-copies-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copies-1.json","titulo":"Two boxes, two sevens","etiqueta":"1 · Numbers","idea":"`var b = a` doesn't give the same box another name: it makes a new box.",
"notas":{
"2":"A box with a {a}.",
"3":"Another box, with another 7. From now on they have nothing to do with each other.",
"4":"`b` changes to {b}. `a` doesn't even notice.",
"5":"It prints both of them."}}
```

Copying a number costs the same as looking at it, so Mojo does it without asking. The same goes for decimal numbers and for `Bool`.

### 2 · With a list, it asks

Now the same thing, with a list.

```{literalinclude} ../programs/05-copies-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copies-2.json","titulo":"Share or copy?","etiqueta":"2 · Lists","idea":"The same program, in Python, prints `[10, 8, 9] [10, 8, 9]`: it has changed both.",
"traduce":"A `List[Int]` isn't copied unless you say so. If you want to copy it, use `.copy()`; if you want to give it away, use `^`."}
```

Python **shares** and says nothing. Mojo stops and makes you choose. The full message gives you both options: copying it, which is this chapter, or giving it away, which is chapter 7.

### 3 · With permission

```{literalinclude} ../programs/05-copies-3.mojo
:language: text
```

:::{tip} Predict
Look at the heap panel. How many lists will there be at the end?
:::

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copies-3.json","titulo":"Two separate lists","etiqueta":"3 · copy","idea":"A list's box doesn't hold the numbers. It holds the address of the place where they live.","monton":true,
"notas":{
"2":"The three numbers go to the heap, to block A. Box `a` holds the address.",
"3":"`copy` asks for another block, B, and copies the numbers there. `b` stores the address of the new one.",
"4":"The first number in `b` changes. Only block B is touched.",
"5":"Two different lists."}}
```

Here's the answer I've owed you since chapter 2. A list of three numbers and one of three million take up the same room in their box: **24 bytes**. That's enough to store an address, how many elements there are, and how many there's room for.

The elements live somewhere else in memory, a place called the **heap**. That's where a program asks for as much space as it needs, and later that space has to be given back.

That's why you have to choose. Copying the box means copying 24 bytes. Copying the list means asking for another block and copying all the elements.

### 4 · Strings, somewhere in between

```{literalinclude} ../programs/05-copies-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/05-copies-4.json","titulo":"You can just copy a string","etiqueta":"4 · Strings","idea":"`var b = a` works with a `String`, and when you change one, the other doesn't change.",
"notas":{
"2":"A string: {a}.",
"3":"It's copied, without asking for permission.",
"4":"Something is added to `b`, which is now {b}.",
"5":"`a` is still {a}."}}
```

The result is what you'd get from a copy, just as with numbers. Whoever made Mojo's strings decided that they could be copied automatically, and whoever made the lists decided that they couldn't. When you make your own types, in chapter 9, you'll be the one who decides.

### 5 · Does it really cost that much?

I've measured how long it takes to copy a list of ten million decimal numbers, 80 megabytes, and how long it takes to look at it without copying it:

| | Time |
|---|---:|
| Copying the whole list | 12 ms |
| Looking at it where it is | Less than a millionth of a second |

Measured with Mojo 1.3 on a 2.3 GHz Intel Xeon; the median of fifteen runs.

Twelve milliseconds is nothing. But if it happens without you knowing, inside a loop with a thousand passes, that's twelve seconds.

::::{div}
:class: afondo
### 6 · The lazy copy

I said that strings are copied automatically. That's not quite true, and the reason is a nice one.

With a long string, `var b = a` doesn't copy the letters: both variables point to the same place. The actual copy is made the first time somebody **changes** one of the two. As long as nobody touches anything, it doesn't matter whether there's one or two, and the copy is free.

```text
var a = "hello everybody, this is a pretty long piece of text"
var b = a
print(Int(a.unsafe_ptr()) == Int(b.unsafe_ptr()))
b += "!"
print(Int(a.unsafe_ptr()) == Int(b.unsafe_ptr()))
```

It prints `True` and then `False`. It's called **copy-on-write**, and your operating system uses it too.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| `b = a`, with numbers | Copies | Shares, but you can't tell: a number doesn't change | Copies |
| `b = a`, with a list | Doesn't compile | **Shares** | **Gives it away**: `a` can no longer be used |
| Copying a list | `a.copy()` | `a.copy()` | `a.clone()` |
:::

## Connections

- In Python, the same nasty surprise shows up with lists inside lists: `copy` only copies the outer one.
- Knowing when things are copied means knowing where the time goes. We'll come back to this in chapter 17.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/lists-in-depth","texto":"The other way to do it: when two names are the same list."},
{"libro":"c","ruta":"/en/chapters/malloc","texto":"The heap by hand: asking for memory, and remembering to give it back."},
{"libro":"cpp","ruta":"/en/chapters/copying","texto":"Where `b = a` copies the whole list without telling you."}
]}
```

## What is still missing

No more nasty surprises, but we've paid a price: a copy for every little thing.

If I have a list of a million grades and I want a function that tells me the total, I don't want to copy it. Or give it away. I just want the function to **look at it for a moment** and leave it where it was.

## Exercises

1. **What does it print?** Without running it.

   ```text
   def main():
       var i = 3
       var j = i
       var k = j
       j = 10
       print(i, j, k)
   ```

2. **With a list.** What about this one?

   ```text
   def main():
       var x: List[Int] = [1, 2]
       var y = x.copy()
       x[0] = 9
       print(x, y)
   ```

3. **How many blocks?** You have a list `a` and you make three copies, `b`, `c`, and `d`. How many boxes are there? And how many blocks on the heap?

4. **In Python.** What would exercise 2 print in Python if, instead of `y = x.copy()`, it said `y = x`?

5. **Share or copy?** Say what you'd do in each case.
   - A function that calculates the average of an enormous list.
   - Saving what the board looked like before trying a move.
   - Two people adding to the same shopping list at the same time.

## Answers

1. **3 10 3**. There are three boxes. `k` copied the 3 that was in `j` at that moment, and whatever happens to `j` afterward doesn't affect it.
2. **[9, 2] [1, 2]**. `x` changes, and `y` keeps the copy made before the change.
3. Four boxes and four blocks, one for each list.
4. `[9, 2] [9, 2]`: it would be a single list with two names.
5. The average doesn't change anything, so don't even copy: just look (chapter 6). Copy the board: you want to keep the old one, no matter what happens next. Share the shopping list.
