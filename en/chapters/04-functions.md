---
title: Functions
subtitle: What do you ask of someone who helps you?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You take a pair of shoes to the shoe repair shop. You hand them over, you say “new heels, please”, and you leave.

You don't know what glue they use, and you don't care. They don't know where you're going to wear them either. All there is between you is a counter: some shoes go in on one side, and they come out repaired on the other.

The sign on the door says what the shop does: *shoe repair*. If you bring in a watch, nobody has to start working on it to tell you no.

## The question

How do you set up a shop like that inside a program? And what should the sign on the door say?

## The idea

| The shop | In Mojo |
|---|---|
| The shop | A **function**, `def` |
| What goes in | The **arguments**, each one with its type |
| What comes out | What `return` gives, with its type after `->` |
| The sign on the door | The **first line** of the function |
| “I can't fix this” | An **error**, `raises` |

## Building it

### 1 · Handing over a job

:::{tip} Predict
Inside `average` there's a variable called `total`. Can `main` see it?
:::

```{literalinclude} ../programs/04-functions-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-functions-1.json","titulo":"A shop that makes averages","etiqueta":"1 · Calling","idea":"There are two boxes, one per function. The one that's working is in burgundy; the other one waits.",
"notas":{
"7":"`main` calls `average`. The program jumps to line 1 and leaves `main` waiting. {a} and {b} have gone in.",
"2":["Inside `average`, `total` is {total}.","Again, with other numbers: {total}."],
"3":["`return` gives back half of `total` and closes the shop. Everything that was inside disappears. `main` picks up the result: `ana` is {ana}.","And the second average goes to `leo`: {leo}."],
"8":"Second job, with {a} and {b}. The shop opens again, and it remembers nothing about the first one.",
"9":"It prints the two averages."}}
```

Three things you can see in the boxes:

- While `average` is running, `main` **waits** on the line where it made the call.
- Each function has **its own variables**. `total` belongs to `average`, and `main` can't see it.
- When a function finishes, everything inside it is erased. The only thing that gets out is what `return` carries.

### 2 · The sign on the door

In Python you can write `def average(a, b):` and that's it. In Mojo you can't: you have to say **what goes in and what comes out**.

```text
def average(a: Float64, b: Float64) -> Float64:
```

You read it like this: two decimal numbers go in and one decimal number comes out. You write a little more, and in exchange the compiler watches the door:

```{literalinclude} ../programs/04-functions-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-functions-2.json","titulo":"A watch at the shoe repair shop","etiqueta":"2 · Types","idea":"The error isn't inside the function. It's on the line that calls it.",
"traduce":"`average` asks for a `Float64` in `a`, and you've given it the string `\"seven\"`. I can't convert it."}
```

Notice where the compiler points: to line 7, where the wrong thing was handed over. In Python, the error would show up **inside** `average`, when it tries to add, and you'd have to track down who sent that.

If the function doesn't return anything, like `main`, you drop the arrow and you're done.

### 3 · Hands off what's borrowed

A teacher wants to raise an exam grade by one point.

:::{tip} Predict
In Python, what would this program print: 6.0 or 7.0?
:::

```{literalinclude} ../programs/04-functions-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-functions-3.json","titulo":"Changing an argument","etiqueta":"3 · Just looking","idea":"`grade` has come from outside. The function can read it, and that's all.",
"traduce":"`grade` can't be changed: it was only lent to you to look at."}
```

Python would print 6.0 without a peep: the teacher thinks the grade has gone up, and it hasn't. Mojo doesn't let you get into that mess.

The right way to do it is to calculate a new grade and **return it**:

```{literalinclude} ../programs/04-functions-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-functions-4.json","titulo":"A new grade","etiqueta":"4 · Returning","idea":"`exam` stays as it was. The result goes to another box.",
"notas":{
"7":"The exam grade is {exam}.",
"8":"`main` calls `add_point`. `grade` holds the same number as `exam`: {grade}.",
"2":"A new box, which belongs to the function: {new_grade}.",
"3":"`add_point` returns it, and `main` stores it in `final`: {final}.",
"9":"Both grades: before and after."}}
```

### 4 · With fewer words

An argument can come with a value already filled in, in case you don't say anything:

```text
def price(base: Float64, vat: Float64 = 21) -> Float64:
    return base * (1 + vat / 100)
```

`price(100)` gives 121.0. And `price(100, vat=4)` gives 104.0. You don't have to write the name, `vat=4`, but whoever reads it will thank you.

### 5 · “I can't fix this”

Some jobs can go wrong without anybody having made a programming mistake. For example, somebody else types a string, and you have to convert it to a number.

A function like that has to warn you on its sign, with **`raises`**. Whoever calls it has been warned, and prepares a plan B with `try` and `except`.

:::{tip} Predict
Will line 10, the second `print`, run?
:::

```{literalinclude} ../programs/04-functions-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/04-functions-5.json","titulo":"A string that isn't a number","etiqueta":"5 · Errors","idea":"The first time, it works. The second time, it doesn't.",
"notas":{
"7":"First job: the string {text}.",
"2":["It can be converted: `a` is {a}, and now it's a number.","`\"ten\"` has letters, not digits. `Int` doesn't know how, and it raises the error. The program leaves `parse` and the `try`, and goes straight to the `except`."],
"8":"17 + 1, printed.",
"9":"Second job: {text}.",
"12":"Plan B. Line 10 never ran."}}
```

If you forget the `try`, the compiler reminds you:

```text
error: cannot call function that may raise in a context that cannot raise
```

In other words: *this function can fail, and you haven't said what you'd do*. In Python you don't find out until the day it fails.

If your plan B is “let the program stop and that's that”, that works too. You say so by writing `raises` in `main`: `def main() raises:`.

::::{div}
:class: afondo
### 6 · The same name for two things

In Mojo there can be two functions with the same name, as long as what goes in is different:

```text
def double(x: Int) -> Int:
    return 2 * x


def double(x: String) -> String:
    return x + x
```

`double(4)` gives 8, and `double("ha")` gives `haha`. The compiler looks at the types and chooses. It's called **overloading**, and you already use it without knowing it: the `+` for numbers and the `+` for strings are two different functions.

### 7 · Returning two things

Sometimes there are two results. You put the two types inside `Tuple`:

```text
def split(total: Int, among: Int) -> Tuple[Int, Int]:
    return total // among, total % among
```

And you pick both up at once: with `var each, left_over = split(17, 5)`, `each` is 3 and `left_over` is 2.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| The first line | `def average(a: Float64, b: Float64) -> Float64:` | `def average(a, b):` | `fn average(a: f64, b: f64) -> f64` |
| Changing an argument | Doesn't compile | Only changes it inside the function | Doesn't compile |
| Warning that it can fail | `raises` | No warning | `-> Result<…>` |
| Forgetting the `return` | Doesn't compile | Returns `None` | Doesn't compile |
:::

## Connections

- A function that only looks at what goes in and only changes what it returns is the closest thing to a **function in math**: give it the same data, and you always get the same result.
- The sign on the door is also what you read when you use other people's code. The first line already tells you what to give it.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/functions","texto":"The same shop, with no sign on the door."},
{"libro":"haskell","ruta":"/en/chapters/types","texto":"Where the sign on the door says almost everything."},
{"libro":"rust","ruta":"/en/chapters/borrowing","texto":"Hands off what's borrowed, explained in full detail."}
]}
```

## What is still missing

In section 3 I said that the function has the grade “to look at”. And viewer 4 said that `grade` holds the same number as `exam`.

Is it the same one, or a copy? With a number it hardly matters. But if instead of one grade it were a list with a million grades, copying it would cost quite a bit. And if it isn't copied, then there are two names for a single list. Who owns it?

## Exercises

1. **The larger of two.** Write `larger(a, b)`, which takes two integers and returns the larger one.

2. **Read the sign.** What do you have to give each one, and what does it return? Which one can fail?

   ```text
   def area(base: Float64, height: Float64 = 1) -> Float64:
   def greet(name: String):
   def open_file(file: String) raises -> String:
   ```

3. **Find the error.** Why doesn't it compile?

   ```text
   def double(x: Int) -> Int:
       var y = 2 * x
   ```

4. **What does it print?** Without running it.

   ```text
   def change(x: Int) -> Int:
       var y = x * 10
       return y


   def main():
       var x = 3
       var z = change(x)
       print(x, z)
   ```

5. **The average of the passing grades.** Turn the program in section 4 of chapter 3 into a function. The first line will be `def passing_average(grades: List[Float64]) -> Float64:`. Try it with two classes.

::::{div}
:class: afondo
6. **A function that calls itself.** The factorial of 5 is 5 times the factorial of 4. And the factorial of 0 is 1. Write `factorial(n)` with that idea, with no loops.
::::

## Answers

1. If the first `return` runs, the function ends there, so you don't need an `else`:

   ```text
   def larger(a: Int, b: Int) -> Int:
       if a > b:
           return a
       return b
   ```

2. `area` asks for a decimal number, and for another one if you like (if not, it's 1), and returns a decimal number. `greet` asks for a string and returns nothing. `open_file` asks for a string and returns another one, and it's the one that can fail: it has `raises`.
3. It promises an `Int` on the sign and returns nothing. It's missing `return y`. The compiler puts it this way: `return expected at end of function with results`.
4. **3 30**. The `x` in `main` doesn't change: the function returns a new number.
5. It's the same code, with `return` instead of `print`:

   ```text
   def passing_average(grades: List[Float64]) -> Float64:
       var total = 0.0
       var num_passed = 0
       for grade in grades:
           if grade < 5:
               continue
           total += grade
           num_passed += 1
       return total / Float64(num_passed)


   def main():
       print(passing_average([7, 3, 9, 8]))
       print(passing_average([5, 4, 6]))
   ```

   It prints 8.0 and 5.5. Watch out: if nobody passes, it divides zero by zero, and you get `nan`, which means “this is not a number”.

::::{div}
:class: afondo
6. You need the case that stops the chain: 0. Without it, the chain would never end:

   ```text
   def factorial(n: Int) -> Int:
       if n == 0:
           return 1
       return n * factorial(n - 1)
   ```

   `factorial(5)` gives 120.
::::
