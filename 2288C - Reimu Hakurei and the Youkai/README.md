
# 2288C - Reimu Hakurei and the Youkai

**Platform:** Codeforces  
**Contest:** Codeforces Round 1136  
**Problem:** [2288C - Reimu Hakurei and the Youkai](https://codeforces.com/problemset/problem/2288/C)  
**Submission:** [View Submission](https://codeforces.com/problemset/submission/2288/401204929)  
**Difficulty:** Check Codeforces  
**Tags:** Greedy, Sorting

## Problem Summary

There are `n` youkai, each having a certain amount of health, and Reimu has an attack power of `x`.

In each attack, she must choose a non-empty proper subset of the remaining youkai. Every selected youkai loses `x` health.

- If at least one youkai is defeated, the attack costs zero spell cards.
- Otherwise, the attack costs one spell card.

The objective is to leave exactly one youkai alive while minimizing the total number of spell cards used.

## Approach: Greedy + Sorting

Instead of simulating every attack, calculate how many hits are required to defeat each youkai.

For each health value `a[i]`:

\[
c[i] = \left\lceil \frac{a[i]}{x} \right\rceil
\]

Using integer arithmetic:

```cpp
c[i] = (a[i] + x - 1) / x;
```

Then:

1. Sort the calculated hit counts in ascending order.
2. Leave the youkai requiring the maximum number of hits alive.
3. Process the remaining `n - 1` youkai in sorted order.
4. For each position `i`, calculate the additional spell cards required:

\[
\max(0, c[i] - (i+1))
\]

5. The answer is the maximum value among these requirements.

## Complexity Analysis

Let `n` be the number of youkai in a test case.

- **Time Complexity:** \(O(n \log n)\) — sorting the hit counts.
- **Space Complexity:** \(O(n)\) — storing the calculated hit counts.

The sum of `n` across all test cases is at most \(10^5\).

## Key Concepts Learned

- Greedy strategy
- Sorting and ordering
- Ceiling division using integer arithmetic
- Optimization without simulating every operation

## Language

C++

## Author

**Ritul Srivastava**

GitHub: [ritulsrivastava007](https://github.com/ritulsrivastava007)
