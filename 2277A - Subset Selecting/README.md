
# 2277A - Subset Selecting

**Platform:** Codeforces  
**Contest:** Codeforces Round 1129 (Div. 2)  
**Problem:** [2277A - Subset Selecting](https://codeforces.com/problemset/problem/2277/A)  
**Rating:** 800  
**Tags:** Greedy  
**Language:** Python (PyPy 3)

## Problem Summary

You are given an array `a` of `n` integers and a positive integer `k`.

You need to divide some elements into groups such that:

- Every group contains at least `k` elements.
- Each array element can belong to at most one group.
- The maximum element of each group is recorded.

The objective is to maximize the MEX of the collection of group maximums.

MEX is the smallest non-negative integer that does not appear in a collection.

## Approach: Greedy + Frequency Counting

The key observation is that to maximize the MEX, we must construct groups whose maximum values are:

`0, 1, 2, 3, ...`

We process possible maximum values in increasing order.

### Steps

1. Build a frequency array to count the occurrences of each value.
2. Maintain a variable `available` representing the number of unused elements with values processed so far.
3. Iterate through values from `0` to `n`.
4. Add the frequency of the current value to `available`.
5. If the current value does not exist or fewer than `k` elements are available, stop.
6. Otherwise, form a group of exactly `k` elements with the current value as its maximum.
7. Subtract `k` from `available` and increment the answer.

The remaining unused elements can be used to construct subsequent groups.

## Complexity Analysis

- **Time Complexity:** O(n) per test case — frequency counting and a single traversal.
- **Space Complexity:** O(n) — storing the frequency array.

## Key Concepts Learned

- Greedy strategy
- Frequency counting
- MEX (Minimum Excluded Value)
- Array traversal
- Optimal resource allocation

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
