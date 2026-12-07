
# 2287A1 - Yukari Yakumo and the Boundary Stones (Easy Version)

**Platform:** Codeforces  
**Contest:** Codeforces Round 1136 (Div. 1 + Div. 2)  
**Problem:** [2287A1 - Yukari Yakumo and the Boundary Stones](https://codeforces.com/problemset/problem/2287/A1)  
**Tags:** Dynamic Programming, Greedy  
**Language:** Python (PyPy 3)

## Problem Summary

Yukari initially has:
- `x` boundary stones of power `1`.
- `y` boundary stones of power `2`.

She is given a spell string `s` containing `+` and `-`.

She can choose any prefix of the spell, including the empty prefix, and perform its operations in order.

The operations are:

- **Plus (+):**
  - If the selected stone has power `1`, its power becomes `2`.
  - If it already has power `2`, a new power-2 stone is created while the original remains unchanged.

- **Minus (-):**
  - If the selected stone has power `2`, its power becomes `1`.
  - If it has power `1`, the stone disappears.

The objective is to maximize the total number of stones remaining after performing the chosen prefix.

## Approach: Dynamic Programming

Instead of tracking every individual stone, we maintain the number of power-2 stones and the maximum total number of stones achievable for that state.

### DP State

Let:

`dp[i]` = maximum total number of stones when exactly `i` stones have power `2`.

An unreachable state is represented by `-1`.

### Initialization

Initially, there are `y` power-2 stones and `x + y` stones in total.

\[
dp[y] = x+y
\]

All other states are initially unreachable.

The answer starts at:

\[
ans = x+y
\]

This accounts for choosing the empty prefix.

### Transitions

For every character in the spell, create a new DP array.

**1. When the character is `+`:**

- If at least one power-2 stone exists, selecting it creates another power-2 stone.

\[
nd[i+1] = \max(nd[i+1], dp[i]+1)
\]

- Otherwise, select a power-1 stone and convert it into power 2. The total number of stones remains unchanged.

\[
nd[1] = \max(nd[1], dp[0])
\]

**2. When the character is `-`:**

- If a power-2 stone exists, convert it into a power-1 stone. The total number of stones remains unchanged.

\[
nd[i-1] = \max(nd[i-1], dp[i])
\]

- If a power-1 stone exists, select it and remove it. The total number of stones decreases by one.

\[
nd[i] = \max(nd[i], dp[i]-1)
\]

After processing each character, update the answer using the maximum reachable DP value.

The final answer is the maximum number of stones achievable across all processed prefixes.

## Complexity Analysis

Let:
- `n = x + y`
- `m = |s|`

- **Time Complexity:** O(m × (n + m)) — each character processes all possible DP states.
- **Space Complexity:** O(n + m) — two DP arrays are maintained.

## Key Concepts Learned

- Dynamic Programming
- State compression
- Transition optimization
- Maximum value tracking
- Handling multiple possible operations
- Prefix-based optimization

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
