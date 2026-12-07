
# 2284A1 - 15K4JR3B (Easy Version)

**Platform:** Codeforces  
**Contest:** Codeforces Round 1132 (Div. 2)  
**Problem:** [2284A1 - 15K4JR3B (Easy Version)](https://codeforces.com/problemset/problem/2284/A1)  
**Rating:** 800  
**Tags:** Greedy, Math, Number Theory  
**Language:** Python (PyPy 3)

## Problem Summary

Three points A, B, and C initially lie at the origin.

In exactly `n` operations, we can increase or decrease one coordinate of any point by 1.

The task is to maximize the doubled area of triangle ABC.

## Approach

The maximum doubled area is:

`floor(n² / 4)`

To achieve this, keep point A at the origin and distribute the operations between the other two points:

- Move B by `floor(n / 2)` units along the x-axis.
- Move C by `ceil(n / 2)` units along the y-axis.

The resulting triangle has perpendicular sides of lengths `floor(n / 2)` and `ceil(n / 2)`.

Therefore, its doubled area is:

`floor(n / 2) * ceil(n / 2)`

This is equal to `floor(n² / 4)`.

## Complexity Analysis

- **Time Complexity:** O(1) per test case
- **Space Complexity:** O(1)
