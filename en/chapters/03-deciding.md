---
title: Deciding and repeating
subtitle: When do you stop stirring?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You're making a white sauce. The recipe says “stir until it thickens”.

It doesn't say how many times, because it doesn't know. What it gives you is a **question** to keep asking yourself: has it thickened? If not, stir once more. If it has, turn off the heat.

Other times it does give you the number: “add three tablespoons of flour, one at a time”. Then you don't ask anything. You count.

And now and then there's a detour: “if it gets too thick, a splash of milk”.

## The question

The programs so far go in a straight line, from the first line to the last. How do you write a detour, an “until”, and a “three times”?

## The idea

| The recipe | In Mojo |
|---|---|
| If it's too thick, milk | `if`, `elif`, `else` |
| Stir until it thickens | `while` |
| Three tablespoons, one at a time | `for` |
| The question you ask yourself | A **condition**: it's `True` or `False` |

You write them the same way as in Python: a colon at the end of the line, and whatever goes inside is indented four spaces.

## Building it

### 1 · A detour

A 4.5 on the exam and an extra point for the project. (In Spain, grades go from 0 to 10, and you pass with a 5.)

:::{tip} Predict
Which lines will the program skip?
:::

```{literalinclude} ../programs/03-deciding-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-deciding-1.json","titulo":"You only go in through one door","etiqueta":"1 · if","idea":"Watch the line numbers: some of them will never show up.",
"notas":{
"2":"The exam grade: {grade}.",
"3":"`+=` adds and stores the result in the same variable. Now it's {grade}.",
"4":"Is {grade} greater than or equal to 9? No. It skips the block inside.",
"6":"Is it greater than or equal to 5? Yes. It goes in.",
"7":"It prints the word.",
"10":"It has already gone in through one door, so it doesn't even look at the others. It continues after the whole block."}}
```

The order matters. Mojo tries the doors from top to bottom and goes in through **the first one** that gives `True`. With a 9.5 it's also true that `grade >= 5`, but Mojo never gets to ask that.

To combine conditions there are `and`, `or`, and `not`. And as in Python, you can write `5 <= grade < 9`.

### 2 · Until

You have 10 euros in a piggy bank and, every week, the money in it doubles. How many weeks does it take to get to 100?

We don't know how many passes it will take. That's what `while` is for: it repeats **as long as** the condition is true.

:::{tip} Predict
Will it stop at exactly 100?
:::

```{literalinclude} ../programs/03-deciding-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-deciding-2.json","titulo":"The piggy bank that doubles","etiqueta":"2 · while","idea":"The condition is checked before each pass. Not in the middle and not after: before.",
"notas":{
"2":"You start with {piggy_bank} euros.",
"3":"No weeks have gone by yet.",
"4":"Is {piggy_bank} less than 100? Yes: one more pass.",
"4fin":"Is {piggy_bank} less than 100? No. The loop is over.",
"5":"The money doubles: {piggy_bank}.",
"6":"And one more week has gone by. That makes {weeks}.",
"7":"It prints the result."}}
```

It goes over: it ends up with 160. With `while` you always have to allow for that.

And there's one more thing. Something inside has to **change the condition**. If you forget the line that doubles the money, it will always be true that 10 is less than 100, and the program will never end. You stop it with Control + C.

### 3 · A number of times

What do the numbers from 1 to 5 add up to?

```{literalinclude} ../programs/03-deciding-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-deciding-3.json","titulo":"Adding from 1 to 5","etiqueta":"3 · for","idea":"`n` changes by itself on each pass. `total` remembers everything that came before.",
"notas":{
"2":"The total starts at zero.",
"3":["First pass: `n` is {n}.","Next pass: `n` is {n}."],
"3fin":"After 5 there are no more numbers. The 6 isn't included.",
"4":"`n` is added to what was there: {total}.",
"5":"It prints the total."}}
```

`range(1, 6)` gives 1, 2, 3, 4, and 5. The second number **isn't included**, just as in Python. With a single number, `range(5)`, it starts at zero: 0, 1, 2, 3, and 4.

There's one small difference. In Python, when the loop ends, `n` is still alive and it's 5. In Mojo, `n` belongs to the loop and disappears with it.

### 4 · A list, and skipping some

The average of the grades, but only the passing ones.

:::{tip} Predict
The grades are 7, 3, 9, and 8. How many times will the line `total += grade` run?
:::

```{literalinclude} ../programs/03-deciding-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-deciding-4.json","titulo":"The average of the passing grades","etiqueta":"4 · Going through a list","idea":"The `for` goes through the list without you having to count positions.",
"notas":{
"2":"A list of four decimal numbers.",
"3":"The total starts at {total}. With decimals, because the grades have them.",
"4":"And the counter starts at zero.",
"5":["It takes the first grade: {grade}.","It takes the next one: {grade}."],
"5fin":"There are no grades left.",
"6":["Is {grade} less than 5? No. It continues below.","Is {grade} less than 5? Yes. It goes in.","Is {grade} less than 5? No. It continues below."],
"7":"`continue`: this pass ends here, and the loop moves on to the next grade. The 3 isn't added or counted.",
"8":"The grade is added to the total: {total}.",
"9":"And it's counted: {num_passed}.",
"10":"24.0 divided by 3. The 3 has to be converted to a decimal number, as we saw in chapter 2."}}
```

Two instructions for leaving the path:

- **`continue`** abandons this pass and goes on to the next one.
- **`break`** abandons the whole loop.

::::{div}
:class: afondo
### 5 · Leaving in the middle

Sometimes the question doesn't go at the beginning or at the end, but in the middle of the pass. Then you write an endless loop, `while True`, and you leave it with `break`.

The example is about 2300 years old: **Euclid's algorithm**, which finds the largest number that divides two others. Divide the larger one by the smaller one. If anything is left over, repeat with the smaller one and what was left over. If nothing is left over, you've got it.

```{literalinclude} ../programs/03-deciding-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/03-deciding-5.json","titulo":"Euclid's algorithm","etiqueta":"5 · break","idea":"48 tiles on one side and 18 on the other. What's the largest square that fits exactly along both?",
"notas":{
"2":"The larger one, {a}.",
"3":"The smaller one, {b}.",
"4":"`while True` doesn't ask anything: it always goes in.",
"5":"What's left over when you divide {a} by {b}: {remainder}.",
"6":["Is the remainder zero? No, it's {remainder}. We have to keep going.","Is the remainder zero? No, it's {remainder}. Another pass.","Is the remainder zero? Yes. `break` takes the program out of the loop."],
"8":"The smaller one becomes the larger one: {a}.",
"9":"And what was left over becomes the smaller one: {b}.",
"10":"The last divisor is the answer."}}
```

You can see something else here: `remainder` was created with `var` **inside** the loop. Outside the loop, it doesn't exist. A variable lives in its block, and on each pass it's created again.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | C |
|---|---|---|---|
| Another condition | `elif` | `elif` | `else if` |
| From 1 to 5 | `for n in range(1, 6):` | `for n in range(1, 6):` | `for (int n = 1; n <= 5; n++)` |
| What makes the block | The indentation | The indentation | The braces |
| `n` after the loop | Doesn't exist | It's 5 | Doesn't exist |
:::

## Connections

- The sum in section 3 is 5 · 6 / 2. Gauss did it without a loop.
- The loop that goes through a list and adds it up comes back in chapter 14, where it takes the numbers four at a time.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/loops","texto":"The same loops, from scratch and more slowly."},
{"libro":"haskell","ruta":"/en/chapters/recursion","texto":"A language with no loops. How does it repeat?"},
{"libro":"rust","ruta":"/en/chapters/deciding","texto":"Deciding in a language where an `if` can also give a value."}
]}
```

## What is still missing

I've calculated the average of the passing grades in one class. Tomorrow I'll be asked for another class. And the day after, for six more.

I can copy those nine lines eight times. And the day I find a mistake, I'll have to fix it eight times, if I remember them all. Can't you give a name to a piece of code?

## Exercises

1. **What does it print?** Without running it.

   ```text
   def main():
       for n in range(3):
           print(n * n)
   ```

2. **The order matters.** This program never says “Excellent”, not even with a 10. Why? Fix it.

   ```text
   if grade >= 5:
       print("Pass")
   elif grade >= 9:
       print("Excellent")
   ```

3. **The sum of the digits.** Fill in the two blanks so that it adds up the digits of 2026. Hint: `n % 10` is the last digit.

   ```text
   def main():
       var n = 2026
       var total = 0
       while ______:
           total += n % 10
           n = ______
       print(total)
   ```

4. **Fizz Buzz.** Print the numbers from 1 to 15, but put “Fizz” for the multiples of 3, “Buzz” for the multiples of 5, and “FizzBuzz” for the multiples of both. What do you have to ask first?

5. **It never ends.** What is this loop missing?

   ```text
   var tries = 0
   while tries < 3:
       print("Again")
   ```

::::{div}
:class: afondo
6. **21 factorial.** Multiply the numbers from 1 to 20 with a loop: you get 2,432,902,008,176,640,000. Multiply by 21 as well and you get -4,249,290,049,419,214,848. What happened?
::::

## Answers

1. 0, 1, and 4, one per line. `range(3)` starts at 0 and doesn't get to 3.
2. A 10 also satisfies `grade >= 5`, and you go in through the first door that opens. You have to ask about the 9 first and leave the 5 for the `elif`.
3. `n > 0` and `n // 10`, which removes the last digit. The result is **10**.
4. First, whether it's a multiple of both. If you ask about the 3 first, 15 gets stuck at “Fizz”:

   ```text
   def main():
       for n in range(1, 16):
           if n % 15 == 0:
               print("FizzBuzz")
           elif n % 3 == 0:
               print("Fizz")
           elif n % 5 == 0:
               print("Buzz")
           else:
               print(n)
   ```

5. Nothing inside changes `tries`, so it's always 0. It's missing `tries += 1`.

::::{div}
:class: afondo
6. It overflowed, like the `Int8` in chapter 2. The actual result, 51,090,942,171,709,440,000, is bigger than the largest `Int`. Mojo doesn't warn you. In Python you'd get it right, because integers there grow as much as they need to.
::::
