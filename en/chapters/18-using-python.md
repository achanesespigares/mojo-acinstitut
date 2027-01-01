---
title: Python from Mojo
subtitle: Why not ask someone who already knows?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You work in an office in Barcelona. On the other side of the border there's another office, an enormous one, with specialists in everything: plots, statistics, maps.

You can call and ask them for something. They do it over there, in their own language, and give you a **claim ticket**. With the claim ticket you can ask for more things about that job.

But if you want the number on your desk, it has to be brought over and **translated**.

## The question

Python has libraries for nearly everything, and years of work behind them. We're not going to rewrite them.

How do you use them from Mojo? And what gets lost along the way?

## The idea

| The two offices | In Mojo |
|---|---|
| Calling the other office | `Python.import_module("…")` |
| The claim ticket | A `PythonObject` |
| Bringing the number over and translating it | `Float64(py=m)` |
| “We can't do that” | An error, and that's why there's `raises` |

It isn't an imitation of Python. It's **the Python you have installed**, running alongside.

## Building it

### 1 · A claim ticket and a number

`statistics` is a library that comes with Python. Let's ask it for a mean.

:::{tip} Predict
`m` and `average` are both 6.25. Are they the same thing?
:::

```{literalinclude} ../programs/18-using-python-1.mojo
:language: text
```

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/18-frontera.json","tipo":"frontera","titulo":"On each side of the border","etiqueta":"1 · PythonObject","idea":"On the left, what Mojo has. On the right, what lives in Python.",
"notas":[
"Python starts up and loads `statistics`. Mojo keeps a claim ticket.",
"The list is created **over there**. The four numbers are inside it, and over here there's only an arrow.",
"Python calculates the mean. The 6.25 is on its side, and `m` is another claim ticket.",
"This time, the value itself is brought over and converted. `average` is a Mojo `Float64`, with no arrow. Python has nothing to do with it anymore.",
"Mojo does this calculation, with a number of its own."]}
```

`m` is a claim ticket and `average` is a number. They look the same when you print them, but for Mojo they're two different types.

Notice that the first three variables have **the same type**, even though one is a module, another a list, and another a decimal number. Mojo doesn't know what's on the other side. Only that it's something from Python.

### 2 · What Mojo stops checking

In chapter 2, a variable couldn't change its type. With a claim ticket, it can:

```text
var x: PythonObject = 7
x = "seven"
```

It compiles. Those are Python's rules: the type goes with the value, not with the variable.

That has a price. If you get a name wrong, the compiler doesn't notice:

```text
print(stats.average(grades))
```

```text
Unhandled exception caught during execution: module 'statistics' has no attribute 'average'
```

The function is called `mean`. In pure Mojo, the bug would have shown up before the program even started. Here it shows up **when the program gets to that line**.

That's why `main` has `raises`: anything that crosses the border can fail. And you can catch it:

```{literalinclude} ../programs/18-using-python-2.mojo
:language: text
```

```text
Python complains: mean requires at least one data point
And we're still here.
```

The message is Python's, word for word.

### 3 · The cost of crossing

:::{tip} Predict
We calculate a million square roots. First, asking Python for them one by one. Then, with Mojo's own square root. How many times longer will the first way take?
:::

| A million square roots | Time |
|---|---:|
| Asking Python for them, one by one | 172 ms |
| With Mojo's `sqrt` | 1.6 ms |

**More than a hundred times longer.** And Python isn't slow at calculating a square root. What costs you is the trip: preparing the claim ticket, calling, waiting, bringing the number over, and translating it. A million times.

So the rule is the same as for any trip: **go just a few times, and pack a full suitcase**. Instead of asking for a million square roots, ask for one big thing.

::::{div}
:class: afondo
### 4 · Looking through the window

NumPy stores its numbers the way Mojo does: one after another, in memory. Do you need to bring them over? No. You can look at them right where they are:

```text
from std.python.numpy import from_numpy_array

var np = Python.import_module("numpy")
var v = np.arange(1_000_000, dtype="float64")
var view = from_numpy_array[.float64](v)
```

`view` isn't a copy. It's a window onto NumPy's data, and you go through it like a Mojo list.

| Adding up a million NumPy numbers | Time |
|---|---:|
| Bringing them over one by one | 34 ms |
| Through the window | 1.2 ms |
| Letting NumPy add them up, with `v.sum()` | 0.6 ms |

The last one is the best. If the library already does what you want, **let it work**. The window is for what it can't do.

Two conditions: the type has to match (`.float64` with `"float64"`), and `v` has to stay alive while you look.
::::

Measured with Mojo 1.3, Python 3.13, and NumPy 2.5 on a 2.3 GHz Intel Xeon.

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | Julia | R |
|---|---|---|---|
| Loading a Python module | `Python.import_module("math")` | `pyimport("math")` | `import("math")` |
| Where that comes from | It comes with Mojo | The PythonCall package | The reticulate package |
| Bringing a number over | `Float64(py=x)` | `pyconvert(Float64, x)` | `py_to_r(x)` |
:::

## Connections

- A `PythonObject` takes up 8 bytes: it's an arrow, like the ones in [chapter 5](05-copies.md).
- `raises`, `try`, and `except` are written the same way as in Python.
- Through the window you see numbers one after another in memory. Everything in [chapter 17](17-memory.md) applies.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/en/chapters/how-python-works","texto":"What Python does internally when you ask it to add."},
{"libro":"sql","ruta":"/en/chapters/python-and-r","texto":"Another border: talking to a database from Python."},
{"libro":"rust","ruta":"/en/chapters/boundary","texto":"Rust and C, one on each side."}
]}
```

## What is still missing

We've called Python from Mojo. But think about real life: you already have a Python program, it works, and there's just **one function** that takes too long.

You don't want to change languages. You want to change that function.

## Exercises

1. **Claim ticket or number?** Say what type each variable is.

   ```text
   var math = Python.import_module("math")
   var a = math.pi
   var b = Float64(py=a)
   var c = a * 2
   var d = b * 2
   ```

2. **When does it fail?** For each line, say whether the error shows up at compile time or at runtime.
   - `var n: Int = math.pi`
   - `print(math.root(4))`

3. **The date.** Write a program that asks Python for today's date. Hint: in Python it would be `import datetime` and `datetime.date.today()`.

4. **Too many trips.** This loop makes a thousand trips. How would you do it with just one?

   ```text
   var stats = Python.import_module("statistics")
   var bi = Python.import_module("builtins")
   var total = PythonObject(0)
   for x in grades:
       total = bi.sum(Python.list(total, x))
   ```

5. **With a safety net.** Write a program that tries to load `numpy` and, if it isn't installed, says so with a friendly message instead of crashing.

::::{div}
:class: afondo
6. **The price of the trip.** With the times in section 3, how much does one square root cost if you ask Python for it? What about one from Mojo? If each call to Python did 1 ms of real work, would the trip matter?
::::

## Answers

1. `math`, `a`, and `c` are `PythonObject`. Calculating with a claim ticket gives another claim ticket. `b` and `d` are `Float64`.
2. The first one, at **compile time**: Mojo knows that a `PythonObject` isn't an `Int`. The second one, at **runtime**: until it asks, it doesn't know that `root` doesn't exist.
3. For example:

   ```text
   from std.python import Python

   def main() raises:
       var dates = Python.import_module("datetime")
       print(dates.date.today())
   ```

4. With `bi.sum(grades)`: a single trip, and Python goes through the list on its own side of the border.
5. For example:

   ```text
   from std.python import Python

   def main():
       try:
           var np = Python.import_module("numpy")
           print("NumPy", np.__version__)
       except:
           print("NumPy is missing. To install it: pip install numpy")
   ```

   Here `main` doesn't need `raises`, because everything that can fail is inside the `try`.

::::{div}
:class: afondo
6. 172 ms divided by a million is **172 ns** per square root. In Mojo, **1.6 ns**. With 1 ms of work per call, the trip would be less than 0.02%. It wouldn't matter at all.
::::
