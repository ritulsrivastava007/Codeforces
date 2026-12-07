
# 2285A - Composite Permutation

**Platform:** Codeforces  
**Contest:** Codeforces Round 1135 (Div. 2)  
**Problem:** [2285A - Composite Permutation](https://codeforces.com/problemset/problem/2285/A)  
**Rating:** 800  
**Tags:** Constructive Algorithms, Math  
**Language:** Python (PyPy 3)

## Problem Summary

Construct a permutation of length `n` such that the product of each index and its corresponding element is composite.

If no valid permutation exists, print `-1`.

## Approach

- If `n < 4`, no valid permutation exists, so print `-1`.
- Otherwise, start with the permutation `4 3 2 1`.
- Append all integers from `5` to `n` in increasing order.

This construction works because:
- `1 × 4 = 4`
- `2 × 3 = 6`
- `3 × 2 = 6`
- `4 × 1 = 4`

All these products are composite. For every remaining index `i ≥ 5`, the value at that position is also `i`, making the product `i²`, which is composite.

## Complexity Analysis

- **Time Complexity:** O(n) per test case
- **Space Complexity:** O(n) for storing the permutation
