
# 2288A - Youmu Konpaku and the Duel

**Platform:** Codeforces  
**Contest:** Codeforces Round 1136 (Div. 1 + Div. 2)  
**Problem:** [2288A - Youmu Konpaku and the Duel](https://codeforces.com/problemset/problem/2288/A)  
**Tags:** Math, Greedy, Binary Search  
**Language:** Python (PyPy 3)

## Problem Summary

Youmu is fighting a youkai with `x` health. Her initial attack power is `1`.

She can perform two types of moves:

- **Charge:** Gain one stack, increasing her attack power by 1.
- **Attack:** Deal damage equal to her current attack power, then consume one stack if available.

The youkai is defeated when its health becomes zero or less.

The objective is to find the minimum number of moves required to defeat the youkai.

## Approach: Greedy + Binary Search

The key observation is that all charge operations can be moved before all attack operations without decreasing the total damage.

Let:
- `C` = number of charge operations.
- `A` = number of attack operations.

The total number of moves is:

\[
M = C + A
\]

After charging `C` times, the attack powers decrease with each attack until they reach 1.

### 1. Calculate Total Damage

If the number of attacks is at most `C + 1`:

\[
D = A(C+1)-\frac{A(A-1)}{2}
\]

Otherwise, all available stacks are consumed, and subsequent attacks deal 1 damage:

\[
D = \frac{(C+1)(C+2)}{2} + A-C-1
\]

### 2. Binary Search for Minimum Charges

For every possible number of attacks `A` from `1` to `x`:

1. Binary search the minimum number of charges `C` needed to deal at least `x` damage.
2. Calculate the total moves `A + C`.
3. Update the minimum answer.

The damage is monotonic with respect to `C`, making binary search possible.

### 3. Find the Minimum

The final answer is:

\[
\boxed{\min(A+C)}
\]

over all valid attack counts.

## Complexity Analysis

Let `x` be the health of the youkai.

- **Time Complexity:** O(x log x) per test case.
- **Space Complexity:** O(1) — only a constant number of variables are used.

## Key Concepts Learned

- Greedy optimization
- Binary search on the answer
- Arithmetic progression
- Mathematical observation
- Minimizing operations

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
