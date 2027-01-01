---
title: Your own types
subtitle: What does your card say?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

At the library there's a drawer full of cards. They all ask for the same things: name, phone number, books you have out.

There's only one **blank** card, and one day somebody decided which boxes it would have. There are thousands of filled-out ones.

What if there were no cards? There'd be a list of names, another of phone numbers, and another of books. Ana's phone number would be the seventh on the second list, and if you deleted a single name, every phone number after it would belong to somebody else.

## The question

Numbers, strings, and lists came ready-made. How do you make a card of your own, with the boxes you want?

## The idea

| The library | In Mojo |
|---|---|
| The blank card | A **`struct`** |
| The boxes | Its **fields**, each one with its type |
| A filled-out card | A **value** of that type |
| What it knows how to do | Its **methods** |

## Building it

### 1 · The blank card

:::{tip} Predict
We raise Ana's grade. Will anything change on Leo's card?
:::

```{literalinclude} ../programs/09-types-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-types-1.json","titulo":"Two cards","etiqueta":"1 · Fields","idea":"`Student` is now a type, like `Int` or `String`. It takes up as much as its fields do: 24 bytes for the string and 8 for the grade.",
"notas":{
"8":"Ana's card, with its two boxes filled in.",
"9":"Leo's card. It's a different one, even though it has the same boxes.",
"10":"A dot takes you to a box: `a.grade`. Only that one changes.",
"11":"It prints Ana's.",
"12":"And Leo's, which is just as it was."}}
```

Two things about the top part:

- Each field has `var` and its type. Here you can't leave the type out: there's no value yet to get it from.
- **`@fieldwise_init`** means “to fill it out, give me the fields in order”. Without that line you'd have to explain how a card is filled out. That's what comes next.

Those are all the boxes there are. If you write `a.color = "red"`, it doesn't compile, because nobody has added that box. In Python it would be created right then, only on Ana's card.

### 2 · Cards that know how to do things

A piggy bank remembers how much money it holds and how many times you've put some in. And it knows how to do two things: take in money and tell you the average.

```{literalinclude} ../programs/09-types-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-types-2.json","titulo":"A piggy bank","etiqueta":"2 · Methods","idea":"`self` is the piggy bank itself, seen from the inside. Notice whether it's borrowed to look at or to change.",
"notas":{
"18":"An empty piggy bank is born. `__init__` takes care of that.",
"19":"`h.deposit(10)`: `deposit` is called, and `self` is `h`. The same one, not a copy.",
"10":["10 euros go in.","5 more go in."],
"11":["And the count goes up to one. Since `self` is `h`, the change is visible outside.","That makes two."],
"20":"Another deposit.",
"21":"Now we ask for the average. This time, `self` is just to look at.",
"14":"15 divided by 2, with decimals: {m}.",
"22":"It prints how much money there is and the average."}}
```

A function that lives inside a `struct` is called a **method**. The first thing it receives is always `self`, and the doors are the ones from chapters 6 and 7:

| At the door | It means |
|---|---|
| `self` | It only looks at the card |
| `mut self` | It can change it |
| `out self` | It's making it right now: only in `__init__` |

`__init__` has to fill in **all** the boxes. If it leaves one out, the compiler says so:

```text
error: 'self.times' is uninitialized at the implicit return from this function
```

### 3 · If you forget the `mut`

```{literalinclude} ../programs/09-types-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-types-3.json","titulo":"Look, but don't touch","etiqueta":"3 · An error","idea":"`deposit` wants to change the piggy bank, but it doesn't say so at the door.",
"traduce":"`self.euros` can't be changed here. If you want to change it, write `mut self`."}
```

You see the advantage when you read the code. Just by looking at the first lines of the methods, you know which ones change the card and which ones don't.

### 4 · Teaching it to add

Can you add two fractions with a `+`? Mojo doesn't know what a fraction is. But you can tell it: when it sees `a + b`, it looks in `a` for a method called **`__add__`**.

```{literalinclude} ../programs/09-types-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/09-types-4.json","titulo":"A half plus a third","etiqueta":"4 · Operators","idea":"`a + b` is a call in different clothes. `self` is the one on the left.",
"notas":{
"13":"A half.",
"14":"A third.",
"15":"When it sees the `+`, it calls `__add__`: `self` is `a` and `other` is `b`.",
"7":"You cross-multiply and add: {n}.",
"8":"The new denominator: {d}.",
"9":"With the two numbers it makes a new fraction and returns it: five sixths.",
"16":"It prints 5 and 6."}}
```

There's a name like this for every operation: `__eq__` for `==`, `__lt__` for `<`, `__mul__` for `*`. They're the same ones as in Python.

### 5 · What can be done with your card

By default, your own types are very cautious: they can't be copied, and they can't be printed. Whatever you want to allow goes **in parentheses**, next to the name:

| In parentheses | Allows |
|---|---|
| `Writable` | Printing it with `print` |
| `Copyable` | Copying it with `.copy()` |
| `ImplicitlyCopyable` | Copying it without asking, like numbers |

With `struct Student(Writable, Copyable):`, `print(a)` prints `Student(name=Ana, grade=7.5)`, and `a.copy()` gives you another card just like it.

Those words are called *traits*, and chapter 11 is about them.

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| The card | `struct Student:` | `class Student:` | `struct Student { … }` |
| The fields | Fixed, with a type | You can add them as you go | Fixed, with a type |
| The card itself | `self` | `self` | `self` |
| A method that changes it | `mut self` | Nothing says so | `&mut self` |
| `a + b` | `__add__` | `__add__` | `impl Add` |
:::

## Connections

- The `Lamp` from chapter 8 was exactly this: a `struct` with a field, an `__init__`, and a `__deinit__`.
- Fractions, complex numbers, vectors, and matrices are all cards with operations. We'll use complex numbers in the project in chapter 22.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/classes","texto":"Classes, where the card can grow as you go."},
{"libro":"rust","ruta":"/en/chapters/structs","texto":"The same `struct`, with the same doors."},
{"libro":"cpp","ruta":"/en/chapters/operators","texto":"Teaching a type to add, and how far it makes sense to go."}
]}
```

## What is still missing

Now I can make a card for a student. But there are thirty in the class, and every day somebody is absent.

Where do I keep them? And how do I find Leo without looking at all thirty?

## Exercises

1. **Make the card.** Write a `struct Book` with the title, the number of pages, and whether or not it's on loan. Create one.

2. **With `mut` or without it?** Say what goes at the door, `self` or `mut self`, in each method of `Book`.
   - `is_long`, which says whether it has more than 500 pages.
   - `lend`, which marks it as on loan.

3. **Find the error.**

   ```text
   struct Point:
       var x: Int
       var y: Int

       def __init__(out self, x: Int):
           self.x = x
   ```

4. **Multiplying fractions.** Write the `__mul__` method of `Fraction`. It's shorter than the one for adding.

5. **Are they equal?** Why aren't 1/2 and 2/4 equal if you compare them box by box? Write `__eq__` so that they are.

::::{div}
:class: afondo
6. **Sorting cards.** With `struct Student(Copyable, Comparable):`, `sort` can sort a list of students if you tell it what “less than” means. Write `__lt__` and `__eq__` to sort them by grade.
::::

## Answers

1. With `@fieldwise_init` you don't need to write the `__init__`:

   ```text
   @fieldwise_init
   struct Book:
       var title: String
       var pages: Int
       var on_loan: Bool


   def main():
       var q = Book("Don Quixote", 1250, False)
       print(q.title, q.pages)
   ```

2. `is_long` takes just `self`: it only looks. `lend` takes `mut self`: it changes a box.
3. Nobody fills in `y`. Either ask for it too, or give it a value: `self.y = 0`.
4. You multiply top by top and bottom by bottom:

   ```text
   def __mul__(self, other: Fraction) -> Fraction:
       return Fraction(self.top * other.top, self.bottom * other.bottom)
   ```

5. Because 1 isn't 2 and 2 isn't 4. But 1 · 4 = 2 · 2. You cross-multiply:

   ```text
   def __eq__(self, other: Fraction) -> Bool:
       return self.top * other.bottom == other.top * self.bottom
   ```

::::{div}
:class: afondo
6. Both methods go inside the `struct`:

   ```text
   def __lt__(self, other: Student) -> Bool:
       return self.grade < other.grade

   def __eq__(self, other: Student) -> Bool:
       return self.grade == other.grade
   ```

   With that, `sort(group)` puts the lowest grade first.
::::
