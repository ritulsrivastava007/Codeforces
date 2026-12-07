
# 2294A - Domino String

**Platform:** Codeforces  
**Contest:** Codeforces Round 1139 (Div. 2)  
**Problem:** [2294A - Domino String](https://codeforces.com/problemset/problem/2294/A)  
**Tags:** Greedy, Strings

## Problem Summary

You are given a string `s` consisting of lowercase English letters.

In one operation, you can choose an index `i` such that `s[i] != s[i+1]` and delete the character at position `i+1`.

The objective is to find the minimum possible length of the string after performing the operation any number of times.

## Approach: Greedy

The key observation is that two adjacent identical characters can never be deleted from each other.

- If all characters in the string are identical, no operation is possible. The minimum length remains `n`.
- If the string contains at least one pair of adjacent different characters, we can repeatedly perform operations to reduce the entire string to a single character.

Therefore:

1. Check whether the string contains at least one adjacent pair of different characters.
2. If such a pair exists, the answer is `1`.
3. Otherwise, the answer is the original string length `n`.

## Complexity Analysis

- **Time Complexity:** \(O(n)\) — one traversal of the string.
- **Space Complexity:** \(O(1)\) — constant extra space.

## Key Concepts Learned

- Greedy observation
- String traversal
- Adjacent character comparison
- Identifying invariant elements

## Language

C++

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
