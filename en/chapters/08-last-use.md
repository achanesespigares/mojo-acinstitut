---
title: When a value dies
subtitle: Who turns off the light?
---

:::{note} An “In depth” chapter
This whole chapter is “In depth”. If you're following the core route, you can skip to the next one without missing anything. Just remember one thing: **in Mojo, each value disappears right after it's used for the last time**.
:::

## Starting point

At home there are three ways to turn off the lights.

One is for somebody to come by at night and turn off the ones nobody is using. It works, but until they come by, the lights stay on.

Another is to turn off the light in each room **when you leave it**. Better. But if you spend three hours reading in the kitchen with the oven on, the oven stays on too, because you haven't left.

The third is to turn off each thing **as soon as you're done with it**. You take out the tray and turn off the oven, even if you're staying in the kitchen.

## The question

A list takes up memory. An open file is in use. All of that has to be released.

Who does it, and when?

## The idea

| The house | Who does it this way |
|---|---|
| Somebody comes by and turns things off | Java, Go, Julia: the **garbage collector** |
| When you leave the room | C++ and Rust: when the block ends |
| As soon as you're done | **Mojo**: after the last use |

In C, by the way, it's up to you. And if you forget, nobody tells you.

## Building it

### 1 · A lamp that speaks up

To see it, we need a value that talks. This one says something when it's born and when it dies:

```text
struct Lamp:
    var name: String

    def __init__(out self, name: String):
        self.name = name
        print("Turning on the", self.name)

    def __deinit__(deinit self):
        print("Turning off the", self.name)
```

It's a type of our own, like the ones we'll make in chapter 9. Here you only need to know that Mojo calls `__init__` when a lamp is born and `__deinit__` when it dies. **We never call the second one ourselves.**

:::{tip} Predict
We turn on two lamps and use them. When exactly will the desk lamp go off?
:::

```text
def main():
    var a = Lamp("desk lamp")
    var b = Lamp("kitchen lamp")
    print("Reading by the", a.name)
    print("Off to have dinner")
    print("Having dinner by the", b.name)
    print("Done")
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/08-last-use-1.json","titulo":"It goes off by itself","etiqueta":"1 · The last use","idea":"Look at the screen: there are lines nobody asked for.","muertes":true,"desde":12,
"notas":{
"13":"The desk lamp is born, and says so.",
"14":"The kitchen lamp is born.",
"15":"The desk lamp is used. It's the **last time** `a` appears in the program, so it goes off at that very moment.",
"16":"The desk lamp no longer exists. And there's still more program to come.",
"17":"Last use of `b`, and it goes off.",
"18":"Done, with everything off."}}
```

The desk lamp went off **before** “Off to have dinner”. In C++ or in Rust it would have stayed on until the end of `main`.

How does it know? The compiler has read the whole program. It looks for the last line where each variable appears, and right there it puts the instruction to turn off the lamp. Nobody walks around the house while the program runs.

### 2 · If you give it away, you're not the one who turns it off

```text
def main():
    var a = Lamp("desk lamp")
    var b = a^
    print("Reading by the", b.name)
    print("Done")
```

:::{tip} Predict
How many times will “Turning off” appear?
:::

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/08-last-use-2.json","titulo":"Each lamp goes off once","etiqueta":"2 · Giving","idea":"There are two variables and only one lamp.","muertes":true,"desde":12,
"notas":{
"13":"A lamp is born, and it belongs to `a`.",
"14":"It goes to `b`. No other lamp is born, and none dies either: nothing is printed.",
"15":"Last use of `b`. It goes off, just once.",
"16":"`a` had nothing to turn off."}}
```

This is where you see what all that talk about owners was for. Each value has **one**, and it's the owner that turns it off. If there were two, it would be turned off twice. If there were none, it would stay on forever. With memory, those two bugs have names, *double free* and *memory leak*, and in C they're among the most common.

### 3 · Inside a function

```text
def put_away(var l: Lamp):
    print("Putting away the", l.name)
    print("Closing the door")


def main():
    var a = Lamp("desk lamp")
    put_away(a^)
    print("Done")
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/08-last-use-3.json","titulo":"The last one to use it","etiqueta":"3 · Functions","idea":"Now the owner is `l`, the one in the function.","muertes":true,"desde":12,
"notas":{
"18":"The lamp is born.",
"19":"`main` gives it to `put_away`. Now it belongs to `l`.",
"13":"Last use of `l`. It goes off here, without waiting for the function to end.",
"14":"The door closes with the light already off.",
"20":"`main` has nothing left to turn off."}}
```

If `put_away` had only borrowed it, without `var`, it wouldn't be the one to turn it off: the lamp would still belong to `main`. Whoever lends you something is counting on getting it back.

### 4 · What all the hurry is for

Memory is given back sooner. If a program creates an enormous list, uses it, and then works on something else for a good while, in Mojo that list is no longer taking up room.

And there's one consequence that you won't run into often, but should know about. If you keep something only because turning it off does something useful, like closing a file, it will be turned off as soon as you stop mentioning it. For those cases there's `with`, which works as in Python: it keeps the file open as long as its block lasts.

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | C++ |
|---|---|---|---|
| When it dies | After the last use | When nobody refers to it anymore | When the block ends |
| Who decides | The compiler, beforehand | A counter, at runtime | The compiler, beforehand |
| What you write | `__deinit__` | `__del__` | `~Lamp()` |
:::

## Connections

- Python's counter costs a little on every assignment. It's part of the difference in times you saw in chapter 1.
- “If you take it, you release it” also holds for files, locks between threads, and connections.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/en/chapters/destructor","texto":"The destructor, and turning things off when you leave the room."},
{"libro":"rust","ruta":"/en/chapters/ownership","texto":"One owner for each value, and when that owner lets it go."},
{"libro":"c","ruta":"/en/chapters/malloc","texto":"The same thing by hand, with `malloc` and `free`."}
]}
```

## What is still missing

I've used a `Lamp` without explaining where it came from. It had a piece of data inside, `name`, and it knew how to do two things.

Can you make a type like that for whatever you want: a fraction, a student, a point in the plane?

## Exercises

1. **In what order?** Without running it, write down what you'll see on the screen.

   ```text
   def main():
       var a = Lamp("desk lamp")
       print("One")
       print("This is the", a.name)
       print("Two")
   ```

2. **One more line.** At the end of the program in section 1 we add `print(a.name)`. What changes?

3. **The one nobody uses.** What do you think happens to this lamp?

   ```text
   def main():
       var a = Lamp("desk lamp")
       print("Done")
   ```

4. **Owners.** If in section 2 we wrote `var b = a`, without `^`, the program wouldn't compile. Why? And if it did compile, what would happen when it was time to turn off the lamp?

## Answers

1. “One” comes after the lamp goes on, because the lamp is born on the first line. And it goes off after its last use, before “Two”:

   ```text
   Turning on the desk lamp
   One
   This is the desk lamp
   Turning off the desk lamp
   Two
   ```

2. The desk lamp no longer goes off before dinner. Its last use is now the new line, so it stays on until the end. You've added a line at the end and something in the middle has changed.
3. It's born and goes off right away, before “Done”. Its last use is its birth. Mojo even warns you that you've created something you don't use.
4. Because a `Lamp` isn't copied without permission, just like a list. If `a` and `b` both owned the same lamp, each of them would turn it off when it was done: a single lamp, turned off twice.
