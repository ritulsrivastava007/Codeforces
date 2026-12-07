
# 2290B - Stubborn Pen

**Platform:** Codeforces  
**Contest:** Codeforces Round 1134 (Div. 4)  
**Problem:** [2290B - Stubborn Pen](https://codeforces.com/problemset/problem/2290/B)  
**Tags:** Implementation, Strings  
**Language:** Python (PyPy 3)

## Problem Summary

A pen can write using two colors: Red (R) and Blue (B).

Initially, the pen is set to Red. After writing each character, its color automatically switches.

Before writing any character, you can manually switch the pen's color.

Given a string `s` consisting of `R` and `B`, determine the minimum number of manual switches required to write the entire string correctly.

## Approach: Greedy

The key observation is that the pen automatically changes its color after every character.

We only need to manually switch the pen whenever its current color does not match the required character.

Steps:

1. Initialize the current pen color as Red.
2. Traverse the string from left to right.
3. For each character:
   - If the current color matches the required character, no manual switch is needed.
   - Otherwise, increment the answer and manually switch the color.
4. After writing the character, switch the current color automatically.
5. Return the total number of manual switches.

## Complexity Analysis

- **Time Complexity:** O(n) — traverse the string once.
- **Space Complexity:** O(1) — only a few variables are used.

## Key Concepts Learned

- Greedy strategy
- String traversal
- State simulation
- Conditional operations

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
