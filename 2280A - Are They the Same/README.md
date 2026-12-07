
# 2280A - Are They the Same?

**Platform:** Codeforces  
**Contest:** Codeforces Round 1133 (Div. 2)  
**Problem:** [2280A - Are They the Same?](https://codeforces.com/problemset/problem/2280/A)  
**Rating:** 1000  
**Tags:** Brute Force, Implementation  
**Language:** Python (PyPy 3)

## Problem Summary

You are given two integer arrays `a` and `b`, each of length `n`, and an integer `k`.

You can perform these operations on any element of `a`:
- Replace it with `2 * a[i] + k`.
- Add 2 to it.
- Subtract 2 from it.

Determine whether `a` can be transformed into a permutation of `b`.

## Approach

Only the parity of each element matters.

- Adding or subtracting 2 does not change an element's parity.
- The operation `2 * a[i] + k` makes the element's parity equal to the parity of `k`.

Therefore:

- If `k` is even, odd elements can never become even, while even elements remain even. The number of even elements in `a` cannot exceed the number in `b`.
- If `k` is odd, every element can be made odd using the first operation. Thus, the number of even elements in `b` cannot exceed the number in `a`.

Check these conditions for each test case to determine the answer.

## Complexity Analysis

- **Time Complexity:** O(n) per test case
- **Space Complexity:** O(n) for storing the arrays
