
# 2280B - Secret String Patterns

**Platform:** Codeforces  
**Contest:** Codeforces Round 1133 (Div. 1 + Div. 2)  
**Problem:** [2280B - Secret String Patterns](https://codeforces.com/problemset/problem/2280/B)  
**Tags:** Interactive  
**Language:** Python (PyPy 3)

## Problem Summary

You are given a secret binary string `s` of length `n`.

The task is to determine whether there exists an index `i` such that:

- `s[i] = 0`
- `s[i+1] = 1`

In other words, check whether the substring `01` occurs anywhere in the string.

The original problem is interactive, where queries return the number of ones in a specified substring.

For the hack version, the complete binary string is provided as input.

## Approach: String Traversal

Since the complete string is available in the hack version, there is no need to perform interactive queries.

1. Read the binary string.
2. Check whether the substring `01` exists.
3. If it exists, print `YES`.
4. Otherwise, print `NO`.

A simple substring search is sufficient.

## Complexity Analysis

- **Time Complexity:** O(n) — checking the string for the required pattern.
- **Space Complexity:** O(1) — constant auxiliary space.

## Key Concepts Learned

- String manipulation
- Pattern matching
- Interactive problem conversion to hack format
- Basic string traversal

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
