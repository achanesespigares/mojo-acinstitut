---
title: Mojo from Python
subtitle: Would you replace the whole car because of one wheel?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

You get a flat tire. Nobody buys a new car because of that. You change the wheel, and the car doesn't even notice: as long as the new one fits in the same place, it doesn't care who made it.

## The question

You have a Python program that does its job. You measure it, as in chapter 13, and it turns out that nearly all the time goes into **one** function.

Can you write just that one in Mojo and leave the rest as it is?

## The idea

| The car | Between Python and Mojo |
|---|---|
| The new wheel | A function written in Mojo |
| The place where it fits | It takes and returns `PythonObject` |
| The lug nuts | `PyInit_calc`, which introduces it to Python |
| Putting it on | `import mojo.importer` and `import calc` |

## Building it

### 1 · The wheel

This is the file `calc.mojo`. The function is an ordinary one, with two customs checks: on the way in, it translates from Python to Mojo; on the way out, the other way around.

```{literalinclude} ../programs/calc.mojo
:language: text
```

The second part looks scary, but it's always the same. Only the names change:

- `PyInit_` and the name of the module. Python looks for exactly that.
- One `def_function` line for each function you want Python to see. The name in square brackets is the Mojo one. The string is what Python will call it.
- `finalize` closes the module and hands it over.

### 2 · Putting it on

And now, from Python:

```{literalinclude} ../programs/19-from-python.py
:language: python
```

```text
25
```

`import mojo.importer` teaches Python to import `.mojo` files. The first time, it compiles the file and stores the result in a folder called `__mojocache__`. After that, it's already done.

For whoever uses `calc.primes`, it's just another function. They don't know it's written in Mojo.

### 3 · Was it worth it?

Here's the same function, written the same way in both languages. Both are called from Python.

:::{tip} Predict
With `primes(100000)`, how many times faster will Mojo be? And with `primes(3)`, which does hardly any work?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/19-comparar.json","tipo":"comparar","titulo":"The old wheel and the new one","etiqueta":"3 · Measuring","idea":"Python's bar always takes up the whole width. Look at Mojo's, and keep an eye on the units."}
```

From twice as fast to about twenty-five times as fast. Why does it change so much?

Because each call has a fixed part, the customs check. A function that only doubles a number takes 43 ns in Python and **51 in Mojo**. That's slower. It's all customs.

As soon as there's real work to do, the customs check gets lost in the total.

| Move it to Mojo if… | Leave it in Python if… |
|---|---|
| It's called a few times and does a lot of work | It's called a million times and does next to nothing |
| It's loops and calculations | It's reading a file or waiting for the internet |
| You've measured, and that's where the time goes | “I'm sure that's where it goes” |

### 4 · What Python sees when something goes wrong

Errors cross over too:

```text
calc.primes("hello")
```

```text
Exception: invalid literal for int() with base 10: 'hello'
```

But watch out for this one. `Int(py=n)` does the same thing as Python's `int()`, and `int(3.7)` is 3. So `primes(3.7)` doesn't complain: it counts the primes below 3.

If you don't want that to happen, you have to check it yourself.

::::{div}
:class: afondo
### 5 · A suitcase with a million numbers

What if you have to pass a whole vector? With the window from chapter 18, nothing is copied:

```text
def squares(v: PythonObject) raises -> PythonObject:
    var view = from_numpy_array[.float64](v)
    var p = view.unsafe_ptr()
    var total = 0.0

    def batch[width: Int](i: Int) {imm p, mut total}:
        var x = p.unsafe_load[width=width](i)
        total += (x * x).reduce_add()

    vectorize[8](len(view), batch)
    return PythonObject(total)
```

| Adding up the squares of a million numbers | Time |
|---|---:|
| Python, with a loop | 20 ms |
| NumPy, `(v * v).sum()` | 0.90 ms |
| Mojo, called from Python | 0.35 ms |

It even beats NumPy, and there's an explanation: NumPy first builds a new vector with all the squares and then adds it up. Mojo does it all in a single pass, without storing anything.

### 6 · Giving it to somebody else

Whoever gets your program doesn't have to compile it. You can hand it over already compiled:

```text
mojo build calc.mojo --emit shared-lib -o calc.so
```

With `calc.so` in the folder, `import calc` is enough, without `mojo.importer`. One thing, though: it only works on one kind of computer. A file you made on Linux won't work on a Mac. And it still needs a library that comes with Mojo: on a computer where Mojo isn't installed, the `import` fails.
::::

Measured with Mojo 1.3, Python 3.13, and NumPy 2.5 on a 2.3 GHz Intel Xeon.

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | C | Rust |
|---|---|---|---|
| A function for Python | `PythonModuleBuilder` | `ctypes`, or the Python API | The PyO3 package |
| Translating the data | `Int(py=n)` | By hand | PyO3 does it for you |
| Compiling on import | `mojo.importer` | No | No |
:::

## Connections

- It's the recommendation from [chapter 13](13-measuring.md) put into practice: measure, find the spot, and touch **only** that spot.
- NumPy is exactly this: a wheel written in C and bolted onto Python.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"rust","ruta":"/en/chapters/module","texto":"The same job, a module for Python, done with Rust."},
{"libro":"sage","ruta":"/en/chapters/doctests-cython","texto":"Cython: speeding up Python by adding types to it."},
{"libro":"python","ruta":"/en/chapters/how-python-works","texto":"Why a Python loop is slow."}
]}
```

## What is still missing

With lanes, threads, and the data close at hand, we've squeezed everything out of the processor. But many computers have **another one**, built to draw video games. It doesn't have eight cores, or sixteen. It has thousands.

Mojo was created largely with that one in mind.

## Exercises

1. **What would you move?** A Python program does this. What would you move to Mojo?
   - It downloads a file: 3 seconds.
   - It goes through it with a loop, doing calculations: 40 seconds.
   - It prints the result on the screen: 0.01 seconds.

2. **Change the names.** You want the module to be called `geometry` and to have a function `area`. Which three places in `calc.mojo` do you have to change, besides the function?

3. **Two in one.** Add to `calc` a function `is_prime(n)` that returns true or false.

4. **Counting the trips.** You need to know which numbers from 1 to 10,000 are prime. Which is better, calling `is_prime` 10,000 times, or making a single call to a function that returns them all? Why?

5. **No sneaking in.** Change `primes` so that, if it's given a negative number, you get an error with a message of your own. Hint: `raise Error("…")`.

::::{div}
:class: afondo
6. **How much, at most?** Your function takes 80% of the program's time, and in Mojo it's 25 times faster. How much faster is the whole program?
::::

## Answers

1. Only the loop. The download depends on the internet, and printing on the screen is already fast.
2. `PyInit_geometry`, `PythonModuleBuilder("geometry")`, and `def_function[area]("area")`. And the file, of course: `geometry.mojo`.
3. The function, and its line `m.def_function[is_prime]("is_prime")`:

   ```text
   def is_prime(n: PythonObject) raises -> PythonObject:
       var k = Int(py=n)
       if k < 2:
           return PythonObject(False)
       var d = 2
       while d * d <= k:
           if k % d == 0:
               return PythonObject(False)
           d += 1
       return PythonObject(True)
   ```

4. A single call. Every trip has to go through customs, and with numbers this small, customs costs more than the calculation.
5. Right after translating:

   ```text
   var limit = Int(py=n)
   if limit < 0:
       raise Error("primes: the number can't be negative")
   ```

::::{div}
:class: afondo
6. Out of 100 parts, 20 don't change and 80 become 80 / 25 = 3.2. That leaves 23.2, so it's **4.3 times** faster, not 25. It's the same ceiling as in exercise 6 of chapter 16.
::::
