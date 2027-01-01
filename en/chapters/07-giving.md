---
title: Giving a value away
subtitle: What if it's yours to keep?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You sell your car. You sign the papers, hand over the keys, and walk home.

It's the same car. Nobody has built another one, and it hasn't moved from where it was parked. What has changed is **a name on a piece of paper**.

From that moment on, if something happens to it, that's the other person's problem. And you can't drive it anymore, even if you remember the license plate.

## The question

Copying leaves two. Lending leaves one, and it's still yours. How do you say “it's yours now”?

## The idea

| The car | In Mojo |
|---|---|
| Signing the papers | `a^` |
| The car doesn't move | The data stays in its block |
| You can't use it anymore | Using `a` afterward doesn't compile |
| The buyer | An argument with `var` |

The `^` symbol goes after the name. You read it as “I'm giving it to you”.

## Building it

### 1 · Changing owners

:::{tip} Predict
How many blocks will there be on the heap: one or two?
:::

```{literalinclude} ../programs/07-giving-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-giving-1.json","titulo":"The same block, another owner","etiqueta":"1 · Giving","idea":"Look at the block's letter before and after line 3.","monton":true,
"notas":{
"2":"Three numbers in block A. It belongs to `a`.",
"3":"`a` gives it to `b`. Block A hasn't moved; only its owner has changed.",
"4":"`b` does what it likes with it.",
"5":"It prints `b`'s list."}}
```

Giving costs the same with three numbers as with three million: only the 24 bytes in the box, address included, go from one variable to the other.

### 2 · No take-backs

```{literalinclude} ../programs/07-giving-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-giving-2.json","titulo":"Coming back for the car","etiqueta":"2 · Not yours anymore","idea":"`a` gave its list away on line 3. On line 5 it wants to use it.",
"traduce":"`a` has no value. It was created on line 2, but there's nothing inside anymore."}
```

The variable `a` hasn't disappeared: it has been left **empty**. If you give it a new value, `a = [1, 2]`, you can use it again.

### 3 · A function that keeps it

At the function's door you write `var`. It means: “whatever comes in here will be mine”.

```{literalinclude} ../programs/07-giving-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-giving-3.json","titulo":"A function with var","etiqueta":"3 · Keeping it","idea":"When the function ends, what happens to the list?","monton":true,
"notas":{
"7":"The list belongs to `a`.",
"8":"`a^`: the list is given to `store`. Now its owner is `grades`.",
"2":"The function owns it, so it can change it without asking permission.",
"3":"It returns how many there are, {how_many}. The function ends, and the list goes with it: the block is given back.",
"9":"Only the number is left."}}
```

What if I want the function to keep the list, but I want to keep it too? Then you give the function a copy: `store(a.copy())`. You decide, when you make the call, and it's there for everyone to see.

### 4 · A function that gives it to you

It works in the other direction too. The list is created inside the function, and the function gives it away on the way out.

```{literalinclude} ../programs/07-giving-4.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/07-giving-4.json","titulo":"Made inside, used outside","etiqueta":"4 · Returning","idea":"The list is created in a function and is still alive when the function is gone.","monton":true,
"notas":{
"7":"Somebody asks for the {n} times table.",
"2":"The list is created, and `v` owns it.",
"3":"`return v^` gives it to whoever made the call. The function closes, and block A is still there, now belonging to `seven`.",
"8":"It prints the table."}}
```

Without the `^` it doesn't compile: `return v` would try to copy it, and lists aren't copied without permission.

### 5 · The three doors

Now you have them all. What goes in front of the name says what's going to happen:

| At the door | It means | Your data, afterward |
|---|---|---|
| `grades: List[Int]` | Let me look | It's the same |
| `mut grades: List[Int]` | Let me change it | It's yours, and it may have changed |
| `var grades: List[Int]` | Give it to me, or give me a copy | You don't have it anymore, if you gave it with `^` |

Which one should you use? The first one that works for you, starting from the top.

::::{div}
:class: afondo
### 6 · Why not leave it to the computer

You might think Mojo could do this on its own: check whether `a` is used later and, if it isn't, give it away instead of copying it.

It does, in part. But if it always did it silently, one line added at the end of the program, an innocent `print(a)`, would turn a gift into an 80-megabyte copy, and nobody would know why the program is slower today.

With `^` in the code, that new line gives an error, and you're the one who decides.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | C++ | Rust |
|---|---|---|---|
| Giving | `var b = a^` | `auto b = std::move(a);` | `let b = a;` |
| Using `a` afterward | Doesn't compile | Compiles, and `a` is empty, or who knows what | Doesn't compile |
| Copying | `a.copy()` | `auto b = a;` | `a.clone()` |
| What you get if you write nothing | An error | A copy | It's given away |

In Python this doesn't exist: everything is shared.
:::

## Connections

- Giving is what makes it free to return an enormous list from a function.
- It's the same with an open file or a connection: some things make no sense to copy, and can only be given away.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"cpp","ruta":"/en/chapters/moving","texto":"`std::move`: the same thing, with less supervision."},
{"libro":"rust","ruta":"/en/chapters/ownership","texto":"Where giving is the default and copying is the exception."},
{"libro":"c","ruta":"/en/chapters/malloc","texto":"With no owners, whose job is it to give the memory back?"}
]}
```

## What is still missing

In section 3 I let something slip: “the function ends, and the list goes with it: the block is given back”.

Who gives it back? I haven't written anything. And if the list dies when nobody is going to use it anymore, when is that, exactly? When the function ends, or before?

## Exercises

1. **Who owns it?** At the end of this program, which variables have a list?

   ```text
   def main():
       var c: List[Int] = [1, 2]
       var d = c^
       c = [5]
       print(c, d)
   ```

2. **Find the error.** And fix it in two ways.

   ```text
   def main():
       var grades: List[Int] = [7, 8]
       print(store(grades))
   ```

   `store` is the function from section 3, with `var` at the door.

3. **Choose the door.** What would you put in front of the argument: nothing, `mut`, or `var`?
   - A function that counts how many words there are in a list.
   - One that removes the repeated words from a list.
   - One that takes the list of players and uses it to make a team, which keeps it.

4. **Sorting without messing up the original.** You have this function:

   ```text
   def in_order(var v: List[Int]) -> List[Int]:
       sort(v)
       return v^
   ```

   Write the call that leaves `a` as it was and makes `b` the sorted one. And another one that leaves `a` sorted without making any copies.

::::{div}
:class: afondo
5. **How many copies?** In exercise 4, how many blocks are there on the heap at the end in each case?
::::

## Answers

1. Both of them. `d` has the first one, `[1, 2]`, and `c` has a new one, `[5]`. It prints `[5] [1, 2]`.
2. `store` keeps what it receives, and `grades` isn't copied automatically. Either you give the list away, `store(grades^)`, and you don't have it anymore, or you give the function a copy, `store(grades.copy())`.
3. Counting: nothing, because it only looks. Removing the repeated words: `mut`, because it changes your list. The team: `var`, because it keeps the list.
4. With a copy: `var b = in_order(a.copy())`. Without a copy: `a = in_order(a^)`. You give the list away, the function sorts it, and you get it back.

::::{div}
:class: afondo
5. With a copy, two: `a`'s block and `b`'s block. Without a copy, one: it's the same one the whole time, and it has only changed owners.
::::
