# ⏱️ Time & Space Complexity

> *Master the efficiency of algorithms before mastering the algorithms
> themselves.*

## Table of Contents

-   What is Time Complexity?
-   Why Time Complexity Matters
-   Input Size (`n`)
-   Best, Average, and Worst Case
-   Asymptotic Notations
-   Common Time Complexities
-   Rules for Analyzing Time Complexity
-   Space Complexity
-   Auxiliary Space
-   Time vs Space Trade-off
-   Complexity Cheat Sheet
-   Practice Questions

------------------------------------------------------------------------

# What is Time Complexity?

Time complexity measures how the running time of an algorithm grows as
the input size (`n`) increases.

It does **not** measure the exact execution time in seconds. Instead, it
describes the algorithm's growth rate, allowing us to compare solutions
independently of hardware or programming language.

Example:

``` python
for i in range(n):
    print(i)
```

The loop executes `n` times.

**Time Complexity:** `O(n)`

------------------------------------------------------------------------

# Why Time Complexity Matters

A correct algorithm is not always an efficient one.

For very large inputs:

-   Efficient algorithms finish quickly.
-   Inefficient algorithms may become impractical.

Example:

  Algorithm       Complexity
  --------------- ------------
  Linear Search   O(n)
  Binary Search   O(log n)

------------------------------------------------------------------------

# Input Size (`n`)

`n` usually represents the size of the input.

Examples:

-   Array → number of elements
-   String → number of characters
-   Matrix → rows × columns
-   Graph → vertices and edges

------------------------------------------------------------------------

# Best, Average, and Worst Case

  Case      Meaning
  --------- -----------------------
  Best      Minimum work required
  Average   Typical running time
  Worst     Maximum work required

Interview discussions generally focus on **worst-case complexity**.

------------------------------------------------------------------------

# Asymptotic Notations

## Big O --- Upper Bound

Represents the maximum growth rate.

Example:

Binary Search → `O(log n)`

------------------------------------------------------------------------

## Big Ω (Omega) --- Lower Bound

Represents the minimum work required.

------------------------------------------------------------------------

## Big Θ (Theta) --- Tight Bound

Represents both upper and lower bounds when they are the same.

------------------------------------------------------------------------

# Common Time Complexities

  Complexity   Name           Example
  ------------ -------------- -----------------------------
  O(1)         Constant       Array indexing
  O(log n)     Logarithmic    Binary Search
  O(n)         Linear         Linear Search
  O(n log n)   Linearithmic   Merge Sort
  O(n²)        Quadratic      Nested loops
  O(n³)        Cubic          Triple nested loops
  O(2ⁿ)        Exponential    Recursive subset generation
  O(n!)        Factorial      Permutation generation

------------------------------------------------------------------------

# Rules for Analyzing Time Complexity

## Sequential Statements

``` python
a = 10
b = 20
print(a + b)
```

Complexity: **O(1)**

------------------------------------------------------------------------

## Single Loop

``` python
for i in range(n):
    pass
```

Complexity: **O(n)**

------------------------------------------------------------------------

## Nested Loops

``` python
for i in range(n):
    for j in range(n):
        pass
```

Complexity: **O(n²)**

------------------------------------------------------------------------

## Consecutive Loops

``` python
for i in range(n):
    pass

for j in range(n):
    pass
```

Complexity:

`O(n + n) = O(n)`

------------------------------------------------------------------------

## Different Input Sizes

``` python
for i in range(n):
    pass

for j in range(m):
    pass
```

Complexity:

`O(n + m)`

------------------------------------------------------------------------

## Logarithmic Loop

``` python
i = 1
while i < n:
    i *= 2
```

Complexity:

`O(log n)`

------------------------------------------------------------------------

## Recursive Algorithms

Example:

``` python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
```

Time Complexity:

`O(n)`

Space Complexity:

`O(n)` (call stack)

------------------------------------------------------------------------

# Space Complexity

Space complexity measures the amount of memory required by an algorithm.

It includes:

-   Input space
-   Auxiliary space

------------------------------------------------------------------------

# Auxiliary Space

Auxiliary space is the **extra memory** used apart from the input.

Examples:

``` python
total = 0
```

Auxiliary Space:

`O(1)`

------------------------------------------------------------------------

``` python
temp = [0] * n
```

Auxiliary Space:

`O(n)`

------------------------------------------------------------------------

# Time vs Space Trade-off

Sometimes an algorithm uses more memory to reduce execution time.

Examples:

-   Hash Maps
-   Prefix Sum Arrays
-   Dynamic Programming
-   Memoization

------------------------------------------------------------------------

# Complexity Cheat Sheet

  Operation              Complexity
  ---------------------- ------------
  Access Array           O(1)
  Linear Search          O(n)
  Binary Search          O(log n)
  Bubble Sort            O(n²)
  Merge Sort             O(n log n)
  Quick Sort (Average)   O(n log n)
  Quick Sort (Worst)     O(n²)
  DFS                    O(V + E)
  BFS                    O(V + E)

------------------------------------------------------------------------

# Tips

-   Ignore constants: `O(2n)` → `O(n)`
-   Ignore lower-order terms: `O(n² + n)` → `O(n²)`
-   Multiply nested loops.
-   Add consecutive independent operations.
-   Analyze recursive calls separately.

------------------------------------------------------------------------

# Practice Questions

1.  Find the complexity of linear search.
2.  Analyze nested loops with different bounds.
3.  Compare Merge Sort and Quick Sort.
4.  Determine recursion complexity.
5.  Compute the auxiliary space of common algorithms.

------------------------------------------------------------------------

## Summary

Understanding time and space complexity helps you choose scalable
algorithms, optimize code, and perform well in coding interviews and
competitive programming. Focus on recognizing common complexity patterns
and explaining your reasoning clearly.
