---
title: Lending and changing
subtitle: Can I borrow your notes?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

A classmate asks you for your notes. There are two ways of saying yes.

One: “look at them, but don't write on them”. Your classmate reads them, learns whatever there is to learn, and gives them back just as they were.

The other: “here, and if you see anything wrong, correct it”. You trust your classmate. When you get the notes back, they're your notes, but they've changed.

In neither case have you made photocopies. And in neither case have the notes stopped being yours.

One thing, though: you can let ten people **read** them at once. But you can't let two people **correct** them at once. You'd end up with a mess.

## The question

If I give a list to a function, how do I say whether it's allowed to touch the list?

## The idea

| The notes | In Mojo |
|---|---|
| “Look at them, don't write on them” | `grades: List[Int]`, with nothing else |
| “Correct them” | `mut grades: List[Int]` |
| They're still yours | The **owner** doesn't change |
| Many can read; one can correct | The rule the compiler enforces |

`mut` comes from *mutable*, the word from chapter 2: it can be changed.

## Building it

### 1 · Just to look at

:::{tip} Predict
When `add_up` is called, will another block be requested from the heap?
:::

```{literalinclude} ../programs/06-borrowing-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-borrowing-1.json","titulo":"A function that looks","etiqueta":"1 · Looking","idea":"Two names, `group` and `grades`, and a single block. Notice who it belongs to.","monton":true,
"notas":{
"9":"Three grades, in block A. It belongs to `group`.",
"10":"`add_up` is called. `grades` points to the same block: nothing has been copied. And it still belongs to `group`.",
"2":"A box for the running total.",
"3":["It takes the first grade: {n}.","It takes the next one: {n}."],
"3fin":"There are no more.",
"4":"The total so far is {total}.",
"5":"It returns {t}. The loan ends, and the list is just as it was.",
"11":"It prints the list and the total."}}
```

That's the default in Mojo: unless you say otherwise, what goes into a function is **lent just to look at**. It doesn't matter whether the list has three grades or three million, because it isn't copied.

If the function tries to change it, for example with `grades[0] = 0`, the program doesn't compile. It's the same rule you saw with the exam grade in chapter 4.

### 2 · To correct

With `mut` in front, it can.

```{literalinclude} ../programs/06-borrowing-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-borrowing-2.json","titulo":"A function that corrects","etiqueta":"2 · mut","idea":"The same block, also borrowed. But now with permission to touch it.","monton":true,
"notas":{
"6":"Three grades, belonging to `group`.",
"7":"They're lent to `correct`, with permission to change them.",
"2":"It changes the first one. Since it's the same block, `group` sees it too: now it starts with 10.",
"8":"When the function returns, the list has changed, and it still belongs to `group`."}}
```

In Python, any function can do this to a list, and nothing warns you. Here, the sign on the door says so. If you see `mut`, you know that what you hand over may come back different.

### 3 · Never two at once

This function appends the grades in one list to another. Somebody gives it **the same list** twice.

:::{tip} Predict
It keeps reading from `source` and adding to `target`. If they're the same list, when does it end?
:::

```{literalinclude} ../programs/06-borrowing-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-borrowing-3.json","titulo":"Reading and correcting the same notes","etiqueta":"3 · The rule","idea":"One argument is there to change the list and the other one to look at it, at the same time.",
"traduce":"You've handed over the same list twice: as `target`, to be changed, and as `source`, to be looked at. You can't have both at once."}
```

The rule fits on one line:

> Lent just to look at: to as many as you like. Lent to change: **to only one**, and meanwhile nobody else looks.

Anyone who's reading counts on nobody changing the page. If somebody changes it halfway through, anything can happen, and something different each time. Mojo doesn't let that program exist.

### 4 · In a loop too

Let's give the whole class one more point.

```text
for n in grades:
    n += 1
```

It doesn't compile: in a `for`, each element is lent to you **just to look at**. If you want to change it, you ask for it with `ref`:

```{literalinclude} ../programs/06-borrowing-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-borrowing-4.json","titulo":"A point for everybody","etiqueta":"4 · ref","idea":"`n` isn't a copy of the grade: it is the grade. Watch how the list changes.","monton":true,
"notas":{
"2":"Three grades.",
"3":["`n` is the first grade, the one in the list: {n}.","`n` is now the next one: {n}."],
"3fin":"That's all of them.",
"4":"It adds one, and the change stays in the list. The pass ends, and `n` stops existing until the next one.",
"5":"All of them with one more point."}}
```

In Python, that first loop runs, but it does nothing: it adds one to `n` and the list stays the same. It's another one of those Friday surprises.

::::{div}
:class: afondo
### 5 · A loan that expires

`ref` is also useful outside a loop, to give an element a name. And then this can happen:

```{literalinclude} ../programs/06-borrowing-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/06-borrowing-5.json","titulo":"They've moved","etiqueta":"5 · In depth","idea":"`first` points to a place inside the list. Then the list grows.",
"traduce":"You're using a loan that's no longer valid. It stopped being valid on line 4, when an element was added to `grades`."}
```

When a list grows and no longer fits in its block, a bigger one is requested, all the elements move there, and the old one is given back. `first` would still be pointing to the empty house.

In C and in C++, that program compiles. Sometimes it works, sometimes it prints a strange number, and sometimes it crashes. It's one of the most expensive kinds of bug in the history of computing.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| To look at | `grades: List[Int]` | There's no way to say it | `grades: &Vec<i64>` |
| To change | `mut grades: List[Int]` | It's always possible | `grades: &mut Vec<i64>` |
| When you call it | `correct(group)` | `correct(group)` | `correct(&mut group)` |
| Who keeps watch | The compiler | Nobody | The compiler |
:::

## Connections

- The rule “many readers or one writer” is the same one that databases and shared documents use.
- With several threads working at once, breaking this rule costs you dearly. And there, for now, Mojo doesn't always warn you (chapter 16).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/en/chapters/borrowing","texto":"The same rule, in the language that made it famous."},
{"libro":"cpp","ruta":"/en/chapters/references","texto":"Lending with nobody keeping watch."},
{"libro":"c","ruta":"/en/chapters/pointers","texto":"What lies underneath a loan: an address."}
]}
```

## What is still missing

Lending works when you want the thing back afterward. But sometimes you don't.

I prepare a long list and give it to another part of the program, which is going to keep it. I don't need it anymore. If I lend it, it's still mine, and I'm the one who has to take care of it. If I give it a copy, there will be two, and one goes in the trash. Can't I just **give it away**?

## Exercises

1. **Read the sign.** You have `var v: List[Int] = [3, 1, 2]`. After calling each one, could `v` have changed?

   ```text
   def largest(v: List[Int]) -> Int:
   def double_all(mut v: List[Int]):
   ```

2. **Write `largest`.** It should return the largest number in the list. Hint: start with `v[0]`.

3. **Write `double_all`.** It should double every element of the list it's given.

4. **Find the error.** Why doesn't it compile? There are two ways to fix it. Which one is the right one?

   ```text
   def clear(grades: List[Int]):
       grades[0] = 0
   ```

5. **Is it allowed?** With a list `group`, say whether these calls follow the rule.
   - `compare(group, group)`, with `def compare(a: List[Int], b: List[Int]):`
   - `mix(group, group)`, with `def mix(mut a: List[Int], mut b: List[Int]):`

## Answers

1. With `largest`, no: it's just to look at. With `double_all`, yes: it says `mut`.
2. With 3, 1, and 2 it returns 3:

   ```text
   def largest(v: List[Int]) -> Int:
       var m = v[0]
       for n in v:
           if n > m:
               m = n
       return m
   ```

3. You need `mut` at the door and `ref` in the loop:

   ```text
   def double_all(mut v: List[Int]):
       for ref n in v:
           n *= 2
   ```

4. `grades` is only lent to look at. You can write `mut`, or make a copy inside and change the copy. The second way compiles, but it's useless: the copy disappears when the function ends, and the list outside stays the same. If what you want is to clear the one outside, you need `mut`.
5. The first one does: two readers don't get in each other's way. The second one doesn't: both would be changing the same thing at once.
