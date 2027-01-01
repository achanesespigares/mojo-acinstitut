---
title: Variables and types
subtitle: What fits in this box?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You're moving to a new home. There's a box for the shoes, one for the books, and a long case for the guitar.

Each box has its own shape, and that's why it's useful. You know how much room it takes up before you open it, you know what's inside without looking, and you can stack them without leaving gaps.

The catch: you can't put the guitar in the shoe box. You can swap one pair of shoes for another, though.

## The question

In Python, a variable is a label: today you stick it on a number and tomorrow on a string. In Mojo it's a box with its own shape.

Who decides the shape? And what happens when something doesn't fit?

## The idea

| The move | In Mojo |
|---|---|
| The box | A **variable** |
| The shape of the box | Its **type** |
| How much room it takes up | Its **bytes** |
| Swapping one pair of shoes for another | Giving it another value of the same type |
| Putting the guitar in | An error, before you start |

## Building it

### 1 · Each piece of data, with its type

:::{tip} Predict
The program doesn't mention any types. How many different ones do you think there are?
:::

```{literalinclude} ../programs/02-variables-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-1.json","titulo":"Four boxes, four types","etiqueta":"1 · Types","idea":"Below each name, its type and the bytes it takes up. One little square is one byte.",
"notas":{
"2":"17 has no decimals: Mojo decides that `age` is an `Int`, an integer.",
"3":"1.72 does: `height` is a `Float64`, a number with decimals.",
"4":"In quotes, a string: `name` is a `String`.",
"5":"A comparison can only give two things, `True` or `False`. That's a `Bool`, and one byte is enough for it.",
"6":"Another value in the same box. `age` is now {age} and it's still an `Int`.",
"7":"It prints all four."}}
```

Here's the answer to the question we left open in the previous chapter. Mojo looks at the **first value** you give the variable, and gets the type from there.

If you'd rather choose the type yourself, put it after the name, with a colon:

```text
var height: Float64 = 2
```

Here you need it. With `var height = 2` you'd get an `Int`, and later a 1.72 wouldn't fit.

The types you'll use almost every day:

| Type | What for | Bytes |
|---|---|---:|
| `Int` | Counting | 8 |
| `Float64` | Measuring | 8 |
| `Bool` | Yes or no | 1 |
| `String` | Text | 24 |

A `String` takes up 24 bytes even if the text is enormous. Where's the rest? We'll see in chapter 5.

### 2 · The type doesn't change

```{literalinclude} ../programs/02-variables-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-2.json","titulo":"A guitar in the shoe box","etiqueta":"2 · It doesn't fit","idea":"`age` was created as an `Int`, and it will stay an `Int` to the end.",
"traduce":"`age` is an `Int`, and `\"eighteen\"` is a string. I can't convert one into the other on my own."}
```

In Python this works, and the problem shows up later, when somebody tries to add one to the age.

### 3 · Sharing seven candies

Seven candies for two friends.

:::{tip} Predict
In Python, `7 / 2` gives 3.5. What will `each` be here?
:::

```{literalinclude} ../programs/02-variables-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-3.json","titulo":"Dividing integers","etiqueta":"3 · Division","idea":"Look at the types before you look at the numbers.",
"notas":{
"2":"Seven candies, an `Int`.",
"3":"Two friends, another `Int`.",
"4":"An integer divided by an integer gives an integer: {each}. The half candy has been lost.",
"5":"`%` gives what's left over: {left_over}.",
"6":"If you want the decimals, convert before you divide. Now you get them: {exact}.",
"7":"It prints all three."}}
```

It's the biggest surprise for anyone coming from Python: **an integer divided by an integer gives an integer**. And Mojo doesn't warn you, because it isn't an error.

To avoid trouble, two habits:

- If you want whole shares, write `//`, as in Python. That shows you're doing it on purpose.
- If you want decimals, convert with `Float64(...)` **before** you divide. Afterward it's too late.

And Mojo doesn't convert on its own. If `k` is an integer and `m` is a decimal number, you can't even multiply them:

```text
error: invalid call to '__mul__': value passed to 'rhs' cannot be converted
from 'Float64' to 'Int'
```

You fix it by saying so: `Float64(k) * m`. The other way around, if `m` is 3.9, `Int(m)` cuts off the decimals, without rounding: 3.

### 4 · When the box fills up

Integers come in several sizes. `Int8` takes up just one byte: eight places for zeros and ones. That's enough for the numbers from -128 to 127.

:::{tip} Predict
`x` is 126. We add one, and then another one. What does the last line print?
:::

```{literalinclude} ../programs/02-variables-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-4.json","titulo":"One more, and it wraps around","etiqueta":"4 · Overflow","idea":"This time you can see the byte's eight places. Keep an eye on the first one from the left.","bits":true,
"notas":{
"2":"126 in eight places.",
"3":"One more: {x}. They're all full except the first one.",
"4":"Everything's normal.",
"5":"One more, and they all empty out except the first one. That place counts as **minus 128**, so now `x` is {x}.",
"6":"And nobody has said a word."}}
```

It's like the odometer in an old car: after 999,999 comes 000,000. This is called **overflow**.

It happens with `Int` too, but that box is huge: it goes up to 9,223,372,036,854,775,807. For counting things in this world, that's more than enough.

So why would I want a small box? You'll see in chapter 14: 64 bytes hold eight 8-byte numbers, or sixty-four one-byte numbers.

### 5 · What isn't going to change

Some values are fixed. If you say so, Mojo makes sure they stay that way. For example, VAT, the sales tax in Europe, is usually 21% in Spain:

```text
comptime VAT = 21
```

If somebody later writes `VAT = 10`, the program doesn't compile:

```text
error: expression must be mutable in assignment
```

*Mutable* means that it can be changed. Hold on to that word: you'll see it a lot.

::::{div}
:class: afondo
### 6 · 0.1 + 0.2

Try these two things:

```text
print(0.1 + 0.2)

var a = 0.1
var b = 0.2
print(a + b)
```

```text
0.3
0.30000000000000004
```

The same sum, and two results? You probably know the second one from Python: in binary, 0.1 doesn't fit exactly, just as one third doesn't fit exactly in decimal.

The first one is the compiler's doing. When it sees two numbers written in the program, it adds them itself before the program starts, with as many decimals as it takes, and puts the finished result in the box.

For the same reason, `print(7 / 2)` prints 3.5, while with the variables in section 3 you get 3. A bare number in the program has no type yet. It gets one when it goes into a variable.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| A variable | `var age = 17` | `age = 17` | `let mut age = 17;` |
| Giving it a string later | Doesn't compile | Works | Doesn't compile |
| 7 divided by 2, with variables | 3 | 3.5 | 3 |
| Going past the maximum | It wraps around | There's no maximum | It stops, or wraps around with `--release` |
:::

## Connections

- Integers that wrap around follow **modular arithmetic**: with eight bits, all the math is done modulo 256.
- Choosing the right size for each number is half the battle when you're after speed (chapters 14 and 17).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/data-types","texto":"The same types when the variable is a label and not a box."},
{"libro":"c","ruta":"/en/chapters/variables","texto":"The boxes, with their address in memory."},
{"libro":"go","ruta":"/en/chapters/numbers","texto":"Numbers of every size, and what happens when they don't fit."}
]}
```

## What is still missing

`var tall = height > 1.7` has stored a `True`. That's fine, but the program hasn't done anything with it: it has gone on to the next line, as usual.

How do you tell it “if the answer is yes, go this way; if not, go that way”?

## Exercises

1. **What type is it?** Say which type Mojo gets for each one: `var a = 3`, `var b = 3.0`, `var c = "3"`, `var d = 3 > 2`.

2. **Hours and minutes.** A movie is 135 minutes long. Write a program that says how many hours and how many minutes that is.

3. **Find the error.** The grades on three exams add up to 20, and somebody calculates the average. What does it print? How do you fix it?

   ```text
   def main():
       var total = 20
       var exams = 3
       var average = Float64(total / exams)
       print(average)
   ```

4. **From Celsius to Fahrenheit.** The formula is F = C · 9 / 5 + 32. With `var c = 26`, what's the difference between `c * 9 // 5 + 32` and `Float64(c) * 9 / 5 + 32`?

5. **Unsigned.** `UInt8` takes up one byte and doesn't store negative numbers: it goes from 0 to 255. If `u` is 250 and you add 10, what is it now?

::::{div}
:class: afondo
6. **Down, or toward zero.** With `var m = -7`, in Mojo `m // 2` gives -4 and `m / 2` gives -3. What does each one do? Which of the two always satisfies `m == 2 * quotient + m % 2`, if `m % 2` is 1?
::::

## Answers

1. `Int`, `Float64`, `String`, and `Bool`. The 3 in quotes is a string: you can't add one to it.
2. With integer division and the remainder. It prints `2 h 15 min`:

   ```text
   def main():
       var minutes = 135
       print(minutes // 60, "h", minutes % 60, "min")
   ```

3. It prints **6.0**. First it divides the integers, which gives 6, and then it converts the 6. The decimals were already lost. You have to convert first: `Float64(total) / Float64(exams)`, which gives 6.666666666666667.
4. The first one uses only integers: 26 · 9 = 234, divided by 5 gives 46, and you get **78**. The second one has decimals and gives **78.8**, which is the right answer.
5. It's **4**. It takes five to get to 255, the next one is 0, and there are four to go. Or: 260 − 256 = 4.

::::{div}
:class: afondo
6. −7 divided by 2 is −3.5. `//` goes down to the integer below, −4. `/` removes the decimals and gives −3. The one that agrees with the remainder is `//`: 2 · (−4) + 1 = −7. With `/` you'd get 2 · (−3) + 1 = −5.
::::
