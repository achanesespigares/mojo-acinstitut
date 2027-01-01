---
title: Traits
subtitle: What does it need before you can plug it in?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

There's an outlet in the wall. It doesn't know whether you're going to plug in a lamp, a charger, or a toaster, and it doesn't care.

It only asks for one thing: whatever you bring has to have **a plug with two prongs**. Whoever invented the outlet had never seen your charger, and it still works.

A shoe, on the other hand, can't be plugged in. And you can see that before you try.

## The question

How do you write a function that works for things that don't exist yet, and that turns away the ones that don't fit **before** it starts?

## The idea

| The outlet | In Mojo |
|---|---|
| “Two prongs” | A **`trait`**: the list of what you have to know how to do |
| The lamp has a plug | `struct Square(Shape):` |
| The outlet takes anything that has one | `def paint[S: Shape](wall: S)` |
| A shoe | An error at compile time |

A *trait* does nothing by itself. It's a promise: “whoever carries this name will know how to do this”.

## Building it

### 1 · One function for many shapes

A liter of paint covers ten square meters. The shape of the wall doesn't matter: it just has to be able to tell you **its area**.

:::{tip} Predict
There's only one `paint` function. How will it know which formula to use?
:::

```{literalinclude} ../programs/11-traits-1.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/11-traits-1.json","titulo":"Two walls, one function","etiqueta":"1 · Traits","idea":"Look at the title of the `paint` box: it says which shape it's working for.",
"notas":{
"28":"A square with 5-meter sides. The program calls the `paint` for squares.",
"23":["It asks for the area. Since the wall is a `Square`, it goes to its `area`.","Now the wall is a `Rectangle`, and the same line goes to another `area`."],
"10":"Side times side.",
"19":"Base times height.",
"24":["The square meters, at ten per liter: it takes {a} liters.","And for this one, {b}."],
"29":"A 6 by 3 rectangle. The same function, for another type.",
"30":"The liters for each one."}}
```

`trait Shape` asks for just one thing: an `area` method that returns a decimal number. The three dots mean “how to do it is up to each one”.

And you read `[S: Shape]` as “`S` is any type, as long as it's a `Shape`”. The compiler works out what `S` is when it sees what you give it.

### 2 · You can't paint a point

```{literalinclude} ../programs/11-traits-2.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/11-traits-2.json","titulo":"A shoe in the outlet","etiqueta":"2 · It doesn't fit","idea":"`Point` hasn't promised to be a `Shape`.",
"traduce":"`paint` takes any `S` that's a `Shape`, and `Point` isn't one."}
```

The error is in the call, not inside the function. In Python it would show up inside, when the function asks for an area that doesn't exist, and only if the program gets that far.

### 3 · Promising and not delivering

```{literalinclude} ../programs/11-traits-3.mojo
:language: text
```

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/11-traits-3.json","titulo":"A fake plug","etiqueta":"3 · The promise","idea":"`Circle` says it's a `Shape`, but it can't tell you its area.",
"traduce":"`Circle` doesn't have everything `Shape` asks for. The full message says what's missing: `area`."}
```

### 4 · The ones you already use

Mojo comes with many ready-made traits, and you've been using them since the first chapter:

| Trait | It promises | Who asks for it |
|---|---|---|
| `Writable` | It can be printed | `print` |
| `Copyable` | It has `.copy()` | A `List`, to be copied |
| `Comparable` | You can tell which one is smaller | `sort` |
| `Hashable` | It can be turned into a number | The key of a `Dict` |

That's why `sort` sorts integers, strings, and, if you keep the promise, your students. Whoever wrote `sort` knows nothing about your students.

You can ask for two at once with `&`:

```text
def larger[T: Comparable & ImplicitlyCopyable](a: T, b: T) -> T:
    if a > b:
        return a
    return b
```

`larger(3, 8)` gives 8, `larger(2.5, 1.5)` gives 2.5, and with two strings you get the one that comes last in alphabetical order.

::::{div}
:class: afondo
### 5 · How many functions there actually are

I've written **one** `paint`. In the translated program there are **two**. The debugger calls them `paint<Square>` and `paint<Rectangle>`, and the viewer shows it in the title of the box.

The compiler writes a copy for each type you use, with the right formula already in place. While the program runs, nobody asks “which shape are you?”. That question was answered beforehand.

Python does it the other way around: a single function that asks every time. It's more flexible, because it accepts shapes that turn up halfway through the program. And it's slower.

The price Mojo pays is that the program takes up more room and takes longer to translate.

### 6 · A default answer

A *trait* can come with a method that's already written, for those who don't want to write their own:

```text
trait Shape:
    def area(self) -> Float64: ...

    def name(self) -> String:
        return "shape"
```

Any type that says nothing will be called “shape”. Any type that writes its own `name` will use its own.
::::

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Python | Rust |
|---|---|---|---|
| The promise | `trait Shape:` | Nothing: if it has `area`, that's enough | `trait Shape { … }` |
| Promising | `struct Square(Shape):` | — | `impl Shape for Square` |
| Asking for it | `[S: Shape]` | — | `<S: Shape>` |
| When it's checked | Before you start | When it gets to that line | Before you start |
:::

## Connections

- It's the same in math. A group is “anything with an operation that follows these rules”, and what you prove about groups holds for every one of them.
- `SIMD`, in chapter 14, uses square brackets in the same way: `SIMD[DType.float64, 4]`.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/en/chapters/traits","texto":"Traits, in the language Mojo takes the word from."},
{"libro":"haskell","ruta":"/en/chapters/classes","texto":"The original idea: type classes."},
{"libro":"go","ruta":"/en/chapters/interfaces","texto":"Promises you keep without saying so."}
]}
```

## What is still missing

The brackets of `paint[S: Shape]` hold a **type**. But in `SIMD[DType.float64, 4]` there's also a **number**, a 4.

A number, there? If brackets are for what gets settled before you start, that means the compiler can do calculations. How many? Can it get work done ahead of time?

## Exercises

1. **Another shape.** Write a `Circle` that does keep the promise. The area is π times the radius squared; use 3.14159.

2. **Who can?** With `trait Flyer: def fly(self): ...`, which of these calls compiles?

   ```text
   def launch[V: Flyer](v: V):

   launch(Pigeon())      # struct Pigeon(Flyer)
   launch(Rock())        # struct Rock
   ```

3. **Choose the trait.** What would your type have to promise so that you could…?
   - Print it with `print`.
   - Sort a list of them.
   - Use it as the key of a dictionary.

4. **The larger one.** Write `larger_area`, which takes two shapes, maybe of different types, and returns the larger area. Hint: you need two letters between the brackets.

::::{div}
:class: afondo
5. **Counting copies.** If you call `paint` with three squares and two rectangles, how many versions of the function does the compiler write?
::::

## Answers

1. The promise in parentheses and the method inside:

   ```text
   @fieldwise_init
   struct Circle(Shape):
       var radius: Float64

       def area(self) -> Float64:
           return 3.14159 * self.radius * self.radius
   ```

2. The first one. `Rock` hasn't promised to fly, and it wouldn't matter if it had a `fly` method: in Mojo you have to say so.
3. `Writable`, `Comparable`, and `Hashable`. To sort them, the type also has to be `Copyable`. And a key also has to be `Equatable`: able to tell whether it's equal to another one.
4. Each shape can be a different type, so each one gets its own letter:

   ```text
   def larger_area[S: Shape, T: Shape](a: S, b: T) -> Float64:
       if a.area() > b.area():
           return a.area()
       return b.area()
   ```

   With a single letter, both would have to be the same type.

::::{div}
:class: afondo
5. Two. One is written for each type, not for each call.
::::
