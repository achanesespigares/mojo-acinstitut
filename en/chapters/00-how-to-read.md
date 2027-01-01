---
title: How to read this book
subtitle: What you need and what you're going to see
---

## Who it's for

It's for you if you've already written a program or two in Python and you want them to run fast. You don't need to know much: variables, `if`, loops, and functions.

If you're just starting to program, begin with the [Python book](https://python.antonychanes.com/en/) and come back later. Mojo looks a lot like Python, but it asks for more: you have to say what type each thing is and, later on, who owns it.

## What each chapter is like

They all follow the same path:

1. A **starting point** from everyday life, with no code.
2. The **question** that comes out of it.
3. The **idea**, in a small table.
4. **Building it**, with short programs.
5. The **connections** with other topics and other books.
6. **What is still missing**: something left open, which leads to the next chapter.
7. The **exercises** and, at the very end, the **answers**.

## The two routes

Anything that isn't essential is marked **In depth**. With this switch you can hide it, and the book still makes sense:

```{anywidget} ../widgets/rutas.mjs
{}
```

::::{div}
:class: afondo
This is an “In depth” section. If you choose the core route, it disappears.
::::

## The viewers

Below each program there's a viewer. Press **Step ▶** and watch what changes.

```{anywidget} ../widgets/datos.mjs
{"archivo":"datos/trazas/02-variables-1.json","titulo":"A program, step by step","etiqueta":"Trial run","idea":"You don't need to understand the program yet: it's from chapter 2. Just look at how the viewer works.",
"notas":{
"2":"The highlighted line is the one that has just run. Next to the code is the program's data: `age` already has a value.",
"3":"Each piece of data shows its type and how many bytes it takes up. One little square is one byte.",
"4":"What has just changed is shown in burgundy.",
"5":"Data that doesn't exist yet has a dashed border. `tall` had one until this step.",
"6":"If a piece of data changes, it's highlighted again: now `age` is {age}.",
"7":"Down here you can see what the program prints."}}
```

**Prediction mode** hides the data before each step, so you have to say what's going to happen before you see it. That's how you learn the most.

The viewers don't calculate anything. They show what Mojo's debugger saw when it ran that same program, line by line.

## Installing Mojo

Mojo runs on Linux and Mac. On Windows, you use it inside WSL, a Linux system you can install on Windows.

The shortest way is with [uv](https://docs.astral.sh/uv/), a program that sets up Python projects:

```text
uv init trial
cd trial
uv add mojo
```

Create a file there called `hello.mojo`, with this in it:

```text
def main():
    print("Hello")
```

And run it:

```text
uv run mojo hello.mojo
```

The [official guide](https://docs.modular.com/mojo/manual/install) explains other ways to install it.

## Which version

The whole book was written and checked with **Mojo 1.3**. It's a young language and it changes fast. If something doesn't work for you, first check your version with `uv run mojo --version`. In the other chapters, the commands start with just `mojo`. If you installed it with uv, put `uv run` in front.
