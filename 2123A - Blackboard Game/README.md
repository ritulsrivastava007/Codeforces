
# 2123A - Blackboard Game

**Platform:** Codeforces  
**Contest:** Codeforces Round 1034 (Div. 3)  
**Problem:** [2123A - Blackboard Game](https://codeforces.com/problemset/problem/2123/A)  
**Rating:** 800  
**Tags:** Math  
**Language:** Python (PyPy 3)

## Problem Summary

Initially, all integers from `0` to `n-1` are written on a blackboard.

The game is played in rounds:

1. Alice chooses and erases an integer `a`.
2. Bob must choose and erase another integer `b` such that:

\[
(a+b) \bmod 4 = 3
\]

The game continues until a player cannot make a valid move.

The player who cannot make a move loses.

Determine the winner assuming both players play optimally.

## Approach: Mathematical Observation

The key observation is that numbers can be grouped according to their remainder when divided by 4.

The possible remainders are:

- `0`
- `1`
- `2`
- `3`

For Bob to respond to Alice's choice, the required remainder pairs are:

- `0` and `3`
- `1` and `2`

These pairs must be available in equal quantities for Bob to always respond.

For the sequence of integers from `0` to `n-1`, this balance occurs exactly when `n` is divisible by `4`.

Therefore:

- If `n % 4 == 0`, Bob wins.
- Otherwise, Alice wins.

## Complexity Analysis

- **Time Complexity:** O(1) per test case.
- **Space Complexity:** O(1) — only the input integer is used.

## Key Concepts Learned

- Game Theory
- Modular Arithmetic
- Mathematical Observation
- Winning and Losing States
- Optimal Strategy

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
