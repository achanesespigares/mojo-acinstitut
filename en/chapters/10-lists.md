---
title: Lists, dictionaries, and optionals
subtitle: Do you look it up by position or by name?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

At the movies, your seat is a **number**: row 5, seat 12. You go straight to it. But if somebody asks you where Ana is sitting, all you can do is look at the faces one by one.

At the coat check it's the other way around. You give a **name** and they bring you the coat. You don't know which hook it was on, and you don't need to.

And sometimes you give a name and they tell you: “there's nothing here under that name”. That's an answer too.

## The question

How do you store lots of data so that you can find it by position? What about by name? And what do you return when it isn't there?

## The idea

| Real life | In Mojo | You look it up by |
|---|---|---|
| The movies | `List[Int]` | The position, starting at 0 |
| The coat check | `Dict[String, Int]` | The **key** |
| “There's nothing here” | `Optional[Int]` | |

The type of what's inside goes in square brackets. A `Dict[String, Int]` has strings as keys and integers as values.

## Building it

### 1 · A list that grows

You've already used lists. Now watch what happens internally when something is added to them.

:::{tip} Predict
How many times will the list move to another block?
:::

```{literalinclude} ../programs/10-lists-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-lists-1.json","titulo":"The list moves","etiqueta":"1 · Growing","idea":"Follow the block's letter. It changes, but not every time.","monton":true,
"notas":{
"2":"A list with one number. Its block, A, has room for exactly one.",
"3":"There's no room for another one. The list asks for a bigger block, B, copies over what it had, and gives A back.",
"4":"Full again, and another move: to C. This time there's room to spare.",
"5":"Now there's room. Nobody moves.",
"6":"It prints the list."}}
```

Every time it fills up, the new block is **twice** as big. I added twenty numbers to an empty list, and it moved when it reached 1, 2, 3, 5, 9, and 17 elements, to blocks with room for 1, 2, 4, 8, 16, and 32.

It looks wasteful, but it saves work. If it grew one element at a time, getting to a thousand would take a thousand moves. By doubling, it only needs eleven.

What you'll use the most:

| Instruction | What it does |
|---|---|
| `v.append(5)` | Adds to the end |
| `v.pop()` | Removes the last one and gives it to you |
| `len(v)` | How many there are |
| `5 in v` | Is it there? |
| `sort(v)` | Sorts |
| `v[0]` | The first one |

Two things are different from Python:

- **There are no negative indexes.** The last one isn't `v[-1]`. It's `v[len(v) - 1]`. If you write `v[-1]`, it doesn't compile.
- If you ask for a position that doesn't exist, the program **stops** and says where: `index 10 is out of bounds, valid range is 0 to 2`. You can't catch it with `try`.

### 2 · By name

```{literalinclude} ../programs/10-lists-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-lists-2.json","titulo":"Ages","etiqueta":"2 · Dictionaries","idea":"On the left, the keys; on the right, the values.",
"notas":{
"2":"Two pairs, each with a key and a value.",
"3":"“Vic” wasn't there. It's added.",
"4":"“Ana” was already there. Her value changes, and no second “Ana” appears.",
"5":"You ask by name: {a}.",
"6":"It prints Ana's age and how many pairs there are."}}
```

Notice `def main() raises:`. Asking for a key **can fail**, because it might not be there. That's why `ages["Zoe"]` raises an error, and you have to say what to do with it, as in chapter 4.

There's another way, with no errors: `ages.get("Zoe", 0)` means “give me Zoe's age or, if she isn't there, a 0”.

### 3 · Counting words

With `get` and a zero you can write one of the most useful programs there is.

:::{tip} Predict
The word “sun” appears twice. How many pairs will there be at the end?
:::

```{literalinclude} ../programs/10-lists-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-lists-4.json","titulo":"How many times does each one appear?","etiqueta":"3 · Counting","idea":"One line does all the work: the count so far, or zero if it's new, plus one.",
"notas":{
"2":"Three words, one of them repeated.",
"3":"An empty dictionary.",
"4":["It takes {w}.","It takes {w}.","{w} again."],
"4fin":"There are none left.",
"5":["“sun” wasn't there: `get` gives 0, and 0 + 1 is 1.","“moon” wasn't either.","“sun” was there, with a 1. It goes up to 2."],
"6":"It prints the counts."}}
```

In chapter 21 we'll do the same thing with all of *Don Quixote*.

### 4 · “There's nothing here”

A function looks for a number in a list and says which position it's in. What if it isn't there? Some people return -1. The problem is that -1 is a number like any other, and somebody will end up adding it to something.

Mojo has a type for that: **`Optional[Int]`**, which is an integer **or nothing**. “Nothing” is written `None`.

```{literalinclude} ../programs/10-lists-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-lists-3.json","titulo":"Maybe yes, maybe no","etiqueta":"4 · Optional","idea":"Two searches: one finds its number and the other doesn't.",
"notas":{
"9":"The list we're going to search.",
"10":"First search: the {target}.",
"11":"Second search: the {target}.",
"2":"It tries position {i}.",
"2fin":"There are no positions left, and it hasn't turned up.",
"3":["Is it here? No.","Is it here? Yes.","Is it here? No.","Here? Not here either."],
"4":"It returns the position. The function ends here, without looking at the rest.",
"5":"It returns `None`: there's nothing to say.",
"12":"`if eight` asks whether there's a value. Yes.",
"13":"You get it out with `.value()`.",
"14":"`if not ten`: there's no value, so the block inside runs.",
"15":"And it says so."}}
```

The good thing is that you can't forget to check. `eight + 1` doesn't compile, because `eight` isn't a number: it's a maybe. Before you use it you have to open it:

- `if eight:` and, inside, `eight.value()`.
- `eight.or_else(0)`, if a backup value works for you.

What you shouldn't do is call `.value()` without asking. If there's nothing there, the program stops.

::::{div}
:class: afondo
### 5 · How it finds Leo without looking for him

The coat check has a trick. It doesn't look for your name among all the others: **it turns it into a number**, and the number tells it which hook.

```{literalinclude} ../programs/10-lists-5.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/10-lists-5.json","titulo":"From name to slot","etiqueta":"5 · In depth","idea":"The 16 slots are the actual ones, read from memory. See which one each name lands in.","tabla":true,
"notas":{
"2":"One pair. Why did it go to that slot? Look at the calculation below the table.",
"3":"Leo goes to another slot: not after Ana, but wherever his number says.",
"4":"And Vic.",
"5":"And Pol.",
"6":"To find Pol, it works out his number and goes straight to his slot. It doesn't look at any others."}}
```

The big number comes from mixing the letters of the name, always in the same way. It's called a **hash**. Then it's divided by 16, and the remainder is the slot.

With four names it doesn't matter. With a million, a list would have to look at half a million on average, and the dictionary still goes straight to the spot.

What if two names land in the same slot? It happens. The second one goes in another free slot, following a fixed order, and when you search, the name is checked. To keep it from happening too often, the table grows before it fills up.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | C++ |
|---|---|---|---|
| List | `List[Int]` | `list` | `std::vector<int>` |
| Dictionary | `Dict[String, Int]` | `dict` | `std::unordered_map` |
| The last one | `v[len(v) - 1]` | `v[-1]` | `v.back()` |
| Going past the end | It stops | `IndexError` | Anything can happen |
| It might not be there | `Optional[Int]` | `None`, with no warning | `std::optional<int>` |
:::

## Connections

- A list can hold whatever you like: `List[Student]` is a whole class.
- If all you care about is whether something is there or not, and not how many times, there's `Set`. You bring it in with `from std.collections import Set`.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/dictionaries","texto":"Dictionaries, from scratch and more slowly."},
{"libro":"c","ruta":"/en/chapters/hash-tables","texto":"A hash table made by hand, slot by slot."},
{"libro":"rust","ruta":"/en/chapters/option","texto":"`Option`: the same maybe, and everything you can do with it."}
]}
```

## What is still missing

`sort` sorts a list of numbers and also a list of strings. `print` prints nearly anything. A `List` takes whatever you give it.

But when I write a function, I have to say the type. If I write `larger(a: Int, b: Int)`, I can't use it for decimal numbers. How do you write a function that works for many types, but not for just any type?

## Exercises

1. **List, dictionary, or optional?**
   - The temperature on each day of the week.
   - The price of each product in a store.
   - A person's second last name. (In Spain most people have two; elsewhere, many have only one.)

2. **What does it print?**

   ```text
   def main():
       var v: List[Int] = [5, 3, 8]
       v.append(1)
       var u = v.pop()
       sort(v)
       print(u, v, len(v))
   ```

3. **Moves.** An empty list keeps doubling the room it has: 1, 2, 4, 8… If you add 100 numbers to it, how many times does it ask for a block?

4. **Counting grades.** Change the program in section 3 so that it counts the grades in a class: `[7, 5, 7, 9, 5, 7]`. What type will the dictionary have?

5. **The last one, if there is one.** Write `last(v)`, which returns an `Optional[Int]`: the last element, or `None` if the list is empty.

::::{div}
:class: afondo
6. **By hand.** The number for “Leo” is 375,411,445,529,564,341. In binary, dividing by 16 and keeping the remainder means looking at the last four digits. With a pencil: are the last four **decimal** digits of the number, 4341, enough to know the remainder when you divide by 16? What is it?
::::

## Answers

1. The temperatures go in a list: the order and the day matter. The prices go in a dictionary: you look them up by name. The second last name is an optional: some people don't have one.
2. **1 [3, 5, 8] 3**. `pop` removes the 1 that has just been added.
3. **Eight**: with room for 1, 2, 4, 8, 16, 32, 64, and 128.
4. `Dict[Int, Int]`: the keys are the grades and the values are how many times they appear.

   ```text
   def main():
       var grades: List[Int] = [7, 5, 7, 9, 5, 7]
       var counts: Dict[Int, Int] = {}
       for n in grades:
           counts[n] = counts.get(n, 0) + 1
       print(counts)
   ```

   It prints `{7: 3, 5: 2, 9: 1}`.

5. You have to check before you ask for the last one:

   ```text
   def last(v: List[Int]) -> Optional[Int]:
       if len(v) == 0:
           return None
       return v[len(v) - 1]
   ```

::::{div}
:class: afondo
6. Yes, because 10,000 is a multiple of 16 (625 · 16), and what comes before doesn't change the remainder. 4341 divided by 16 is 271, with **5** left over. That's the slot Leo is in.
::::
