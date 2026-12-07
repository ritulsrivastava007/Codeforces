
# 2290E - Avalanche

**Platform:** Codeforces  
**Contest:** Codeforces Round 1134 (Div. 4)  
**Problem:** [2290E - Avalanche](https://codeforces.com/problemset/problem/2290/E)  
**Tags:** Dynamic Programming, Games, Math  
**Language:** Python (PyPy 3)

## Problem Summary

There are `n` piles of stones arranged in a row. Alice and Bob take turns removing one stone from a non-empty pile.

Whenever a player removes a stone from pile `i`, one stone is added to each of the previous `k` piles (or all available piles to its left if fewer than `k` exist).

Alice moves first, and the player who cannot make a move loses.

Determine the winner assuming both players play optimally.

## Approach: Dynamic Programming + Parity

The key observation is that the total number of moves is independent of the order in which the players choose the piles.

Therefore:
- If the total number of moves is odd, Alice wins.
- If the total number of moves is even, Bob wins.

Instead of simulating the game, calculate the total number of times each pile will be emptied.

Process the piles from right to left.

Let `dp[i]` represent the parity of the total number of times pile `i` is used.

The recurrence is:

\[
dp[i] = \left(a[i] + \sum_{j=i+1}^{\min(n-1,i+k)} dp[j]\right) \bmod 2
\]

This works because every move in a pile adds one stone to each of the previous `k` piles.

Maintain a sliding window containing the parity of the next `k` piles to calculate each state efficiently.

Finally, XOR all the DP values to obtain the parity of the total number of moves.

- Odd parity → Alice
- Even parity → Bob

## Complexity Analysis

- **Time Complexity:** \(O(n)\) per test case.
- **Space Complexity:** \(O(n)\) for the DP array.

The sum of `n` across all test cases is at most \(2 \times 10^5\).

## Key Concepts Learned

- Game Theory
- Dynamic Programming
- Parity and XOR operations
- Right-to-left DP traversal
- Sliding window optimization

## Language

Python (PyPy 3)

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
