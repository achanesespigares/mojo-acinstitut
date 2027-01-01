---
title: Reading a GPU program
subtitle: One star chef or a thousand helpers?
---

:::{note} An “In depth” chapter
This whole chapter is “In depth”. If you're following the core route, just remember one thing: **on a GPU you write what one thread does, and thousands do it at once, each one with its own number**.
:::

:::{warning} What I've been able to check and what I haven't
The computer I'm preparing this book on has no GPU. I've **compiled** the program for NVIDIA, AMD, and Apple cards, with no errors in any of the three. I haven't **run** it on any of them. That's why there are no times here. Let's read it.
:::

## Starting point

There are ten thousand potatoes to peel.

A star chef is extremely fast and can do anything. A thousand helpers are slower and can only peel. But there are a thousand of them, and the potatoes don't depend on one another.

To invent a dish, the chef. For the potatoes, the helpers.

## The question

The chef is your regular processor, the **CPU**. The helpers are the **GPU**, the graphics card.

How do you tell a thousand of them at once what they have to do, without writing a thousand orders?

## The idea

| The kitchen | On the GPU |
|---|---|
| A helper | A **thread** |
| A table of helpers | A **block** |
| The order, the same for everybody | The **kernel**: a normal function |
| The number on their T-shirt | `global_idx` |
| Taking the potatoes to their kitchen, and back | Copying the memory, there and back |

The key is the T-shirt. The order says: *“peel the potato with your number on it”*. A single sentence, and each one knows which potato is theirs.

## Building it

### 1 · The whole program

It adds two lists of fourteen numbers. That's ridiculously little for a GPU, but you can see everything.

```{literalinclude} ../programs/20-gpu-1.mojo
:language: text
```

It's long, but it has two parts that don't mix. `add` runs **on the card**. `main` runs on the computer, as usual.

### 2 · What one thread does

```text
var i = Int(global_idx.x)
if i < N:
    c[unsafe_offset=i] = a[unsafe_offset=i] + b[unsafe_offset=i]
```

Look for the loop. There isn't one. `add` doesn't loop over anything: **it adds two numbers and finishes**. The loop is sixteen threads doing it.

:::{tip} Predict
There are 4 blocks of 4 threads, and 14 numbers. Which number does thread 1 of block 3 have? What do the extra ones do?
:::

```{anywidget} ../widgets/deprisa.mjs
{"archivo":"datos/medidas/20-bloques.json","tipo":"gpu","titulo":"Sixteen threads, a single order","etiqueta":"2 · global_idx","idea":"The calculations are real, but done on the processor, one thread at a time. On a GPU, all sixteen would take each step at once.",
"notas":[
"They all have the same program. The only thing that's different is who they are: which block they're in and which place they have in it.",
"That gives them their number: **block times 4, plus their place**. Thread 1 of block 3 is 3 · 4 + 1 = 13. That's `global_idx`.",
"Each one reads its pair, `a[i]` and `b[i]`. The last two have 14 and 15, and there are only numbers up to 13. That's what the `if` is for.",
"And each one writes to its own element of `c`. No two threads write to the same place, so what happened with the whiteboard in chapter 16 can't happen here."]}
```

The `if i < N` is the **remainder** from chapter 14 in different clothes. The threads come in fours and the numbers don't, so the extra threads have to be told to keep still.

Forgetting it is just as dangerous here: they'd write outside the list.

### 3 · What the computer does

The card has **its own memory**. It can't see yours. That's why `main` looks like moving day:

1. `DeviceContext()`: it talks to the card.
2. `enqueue_create_buffer`: it asks for room **over there**, three times.
3. `map_to_host`: it opens that room from here so you can fill it. When the `with` ends, what you wrote is on the card.
4. `enqueue_function[add]`: it tells the threads to do `add`, in 4 blocks of 4.
5. `synchronize`: it waits for them to finish.
6. `map_to_host` again, to read the result.

On Macs with an Apple chip, the CPU and the GPU share the same memory. You write the program the same way.

*Enqueue* means **put in the queue**. Your program doesn't stand there waiting: it drops off the job and keeps going. If you read `c` too soon, it may not be there yet. That's what step 5 is for.

### 4 · What the card receives

This is the real thing: what Mojo generates for an NVIDIA card. I've kept only the lines that matter.

```text
mov.u32       %r1, %tid.x          my place in the block
mov.u32       %r2, %ctaid.x        my block
mov.u32       %r3, %ntid.x         how many of us per block
mul.wide.u32  %rd11, %r2, %r3      block × how many
add.s64       %rd12, %rd11, %rd10  + my place: now I have i
setp.gt.u64   %p1, %rd12, 13       is i greater than 13?
@%p1 bra      $L__BB0_2            then, to the exit
ld.global.b32 %r4, [%rd2]          I read a[i]
ld.global.b32 %r5, [%rd1]          I read b[i]
add.f32       %r6, %r4, %r5        I add
st.global.b32 [%rd3], %r6          I write c[i]
```

On the right, my translation. Compare it with the viewer: they're the same steps, one after another.

And look at the 13. `N` was a `comptime`, and the compiler has already done the calculation: `i < 14` has turned into “if it's greater than 13, out”.

### 5 · When to use it and when not to

The GPU is another kitchen, and you have to take the potatoes there. If there are only fourteen, the trip takes longer than the peeling.

| For the GPU | For the CPU |
|---|---|
| Millions of pieces of data | Just a few |
| The same calculation for all of them | Every case is different |
| The data stays there for a good while | It comes and goes at every step |
| Images, simulations, neural networks | A menu, a form, looking up a word |

Artificial intelligence falls in the first column: multiplying enormous tables of numbers, over and over. That's where the interest comes from.

### 6 · If you do have one

You need the `max` package, as in chapter 16. Save the program and run it:

```text
pip install mojo max
mojo run 20-gpu-1.mojo
```

If it prints “There's no GPU here”, it means that it can't find a compatible one. In this version, the list includes cards from NVIDIA and AMD, and Macs with an Apple chip. You get the full list with:

```text
mojo build --print-supported-accelerators
```

`comptime if not has_accelerator()` is decided **at compile time**. Without a card, the GPU part isn't even prepared. That's why the same file works on any computer.

:::{admonition} The same idea in three languages
:class: seealso
| | Mojo | CUDA (C++) | Julia |
|---|---|---|---|
| Marking what goes to the card | A normal function | `__global__` | A normal function |
| Launching it | `enqueue_function` | `add<<<4, 4>>>(…)` | `@cuda threads=4 blocks=4` |
| Which number I am | `global_idx.x` | `blockIdx.x * blockDim.x + threadIdx.x` | It's calculated the same way |
| Cards | NVIDIA, AMD, and Apple | NVIDIA | One package for each brand |
:::

## Connections

- Lanes, threads, and GPUs are the same question at three sizes: does one pass need the previous one? If not, you can divide up the work.
- `comptime` ([chapter 12](12-comptime.md)) decides here which part of the program exists.
- Moving data is the expensive part, as in [chapter 17](17-memory.md). Only now the supermarket is in another city.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"julia","ruta":"/en/chapters/parallelism","texto":"Dividing work among cores, the step before the card."},
{"libro":"matlab","ruta":"/en/chapters/performance","texto":"The ceiling of parallelism, with numbers."},
{"libro":"cpp","ruta":"/en/chapters/threads","texto":"Threads on the processor, with the language CUDA came from."}
]}
```

## What is still missing

Now you have all the pieces: types, loans, lists, traits, lanes, threads, Python on one side and the card on the other.

What's missing is what teaches you the most: a whole problem, from beginning to end, with nobody telling you which chapter it belongs to.

## Exercises

1. **Your number.** With blocks of 8 threads, what's the `global_idx` of thread 5 of block 2? And which block is thread 30 in?

2. **The extra ones.** You have 100 numbers and blocks of 16. How many blocks do you need? How many threads will do nothing?

3. **A new order.** Write the kernel `double`, which multiplies each number in `a` by 2 and leaves it in `c`.

4. **Find the error.** What can go wrong here?

   ```text
   gpu.enqueue_function[add](a, b, c, grid_dim=4, block_dim=4)
   with c.map_to_host() as here_c:
       print(here_c[0])
   ```

5. **Is it a job for the GPU?** Say yes or no, and why.
   - Brightening a photo with 12 million pixels.
   - Calculating the interest on an account, month by month.
   - Checking whether a password is correct.

6. **A race on the card.** Somebody wants to add up all the numbers in `a` and writes this in the kernel: `total[unsafe_offset=0] += a[unsafe_offset=i]`. What will happen?

## Answers

1. 2 × 8 + 5 = **21**. And 30 = 3 × 8 + 6: it's in block **3**, and it's thread 6 of that block.
2. **7** blocks, which is 112 threads. **12** will do nothing.
3. For example:

   ```text
   def double(a: Pointer[Float32, MutAnyOrigin], c: Pointer[Float32, MutAnyOrigin]):
       var i = Int(global_idx.x)
       if i < N:
           c[unsafe_offset=i] = a[unsafe_offset=i] * 2
   ```

4. It's missing `gpu.synchronize()`. The job is in the queue, and nobody has said to wait until it finishes. Here you'd get away with it, because `map_to_host` waits on its own. But not everything does, so it's best to always ask for it.
5. The photo, **yes**: the same calculation for each pixel, and there are lots of them. The interest, **no**: each month needs the previous one. The password, **no**: it's just one thing.
6. The whiteboard from chapter 16, with thousands of bouncers. Nearly all the additions are lost. You have to keep partial totals and bring them together afterward.
