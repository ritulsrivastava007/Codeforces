
# 2292A - Picnic for Two

**Platform:** Codeforces  
**Contest:** Codeforces Round 1138 (Div. 3)  
**Problem:** [2292A - Picnic for Two](https://codeforces.com/problemset/problem/2292/A)  
**Tags:** Implementation, Math  
**Language:** Python (PyPy 3)

## Problem Summary

Sunny and Aubrey decorate a circular toast divided into `l` slices.

- Aubrey places strawberries at positions starting from `0`, moving `a` slices clockwise each time.
- Sunny places blueberries at positions starting from `0`, moving `b` slices clockwise each time.
- Both continue until their placement cycles repeat.

A slice is considered ideal if it contains both a strawberry and a blueberry.

The task is to count the number of ideal slices.

## Approach: Math + GCD

The positions visited by Aubrey are multiples of `a` modulo `l`, while Sunny visits multiples of `b` modulo `l`.

The number of distinct positions visited by each person is:

\[
A = \frac{l}{\gcd(l,a)}
\]

\[
B = \frac{l}{\gcd(l,b)}
\]

Since both start at position `0`, their visited positions form cyclic subgroups of the same group of integers modulo `l`.

The number of common positions is:

\[
\boxed{\gcd(A,B)}
\]

Therefore, the answer is:

\[
\boxed{
\gcd\left(
\frac{l}{\gcd(l,a)},
\frac{l}{\gcd(l,b)}
\right)
}
\]

## Complexity Analysis

- **Time Complexity:** O(log l) per test case due to GCD calculations.
- **Space Complexity:** O(1) — only a constant number of variables are used.

## Key Concepts Learned

- Greatest Common Divisor (GCD)
- Modular arithmetic
- Cyclic sequences
- Mathematical counting
- Number theory

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
