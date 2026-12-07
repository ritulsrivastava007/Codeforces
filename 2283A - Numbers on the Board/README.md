
# 2283A - Numbers on the Board

**Platform:** Codeforces  
**Contest:** Educational Codeforces Round 196 (Rated for Div. 2)  
**Problem:** [2283A - Numbers on the Board](https://codeforces.com/problemset/problem/2283/A)  
**Rating:** 800  
**Tags:** Greedy, Math, Two Pointers  
**Language:** Python (PyPy 3)

## Problem Summary

All integers from `l` to `r` are initially written on a board.

A number is called beautiful if it is equal to the sum of all numbers remaining on the board, including itself.

You can erase any numbers, but at least one number must remain. Find the minimum number of erasures required to make at least one number beautiful.

## Approach

The goal is to retain the largest possible set of numbers while ensuring that their sum equals one of the retained numbers.

- If the entire range is negative or entirely positive, only one number can remain. Keep either endpoint and erase the rest.
- If the range contains zero, retain the symmetric numbers around zero along with the appropriate endpoint.
- Let `m = min(r, -l)`, representing the number of symmetric pairs available.
- The minimum number of erasures is:

`max(0, r - l - 2 * m - 1)`

This gives the answer in constant time for each test case.

## Complexity Analysis

- **Time Complexity:** O(1) per test case
- **Space Complexity:** O(1)
