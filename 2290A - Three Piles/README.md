
# Codeforces — A. Three Piles

**Platform:** Codeforces  
**Problem:** A. Three Piles  
**Language:** Java  
**Topic:** Math, Implementation  
**Difficulty:** A

---

## 1. Problem Overview

There are three piles containing `a`, `b`, and `c` stones respectively.

We must perform **exactly one move**:

- Take one stone from one pile.
- Put it into another pile.

We need to determine whether it is possible to make all three piles contain the same number of stones after this move.

Print `YES` if possible; otherwise, print `NO`.

---

## 2. Understanding the Problem

The important observation is that transferring stones does not change the total number of stones.

Therefore, for all three piles to become equal:

\[
(a+b+c)\bmod 3=0
\]

Let the final number of stones in each pile be `x`.

Since exactly one stone is transferred:

- One pile must initially contain `x + 1` stones.
- One pile must initially contain `x - 1` stones.
- The remaining pile must initially contain `x` stones.

Thus, the difference between the maximum and minimum pile sizes must be exactly `2`.

---

## 3. Solution Approach

We only need to check two conditions:

**Condition 1: Total sum must be divisible by 3.**

```java
(a + b + c) % 3 == 0
```

**Condition 2: Difference between maximum and minimum must be 2.**

```java
max - min == 2
```

If both conditions are satisfied, print `YES`.

Otherwise, print `NO`.

---

## 4. Java Solution

```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int t = sc.nextInt();

        while (t-- > 0) {
            int a = sc.nextInt();
            int b = sc.nextInt();
            int c = sc.nextInt();

            int sum = a + b + c;

            int max = Math.max(a, Math.max(b, c));
            int min = Math.min(a, Math.min(b, c));

            if (sum % 3 == 0 && max - min == 2) {
                System.out.println("YES");
            } else {
                System.out.println("NO");
            }
        }

        sc.close();
    }
}
```

---

## 5. Example Walkthrough

**Input:**

```text
6
1 2 3
2 2 2
3 4 5
1 1 4
8 9 10
3 5 7
```

**Output:**

```text
YES
NO
YES
NO
YES
NO
```

### Example 1: `1 2 3`

Sum:

\[
1+2+3=6
\]

Since `6 % 3 == 0`, the first condition is satisfied.

Maximum − Minimum:

\[
3-1=2
\]

Both conditions are satisfied.

Transfer one stone from the third pile to the first:

```text
Before: 1 2 3
After:  2 2 2
```

Answer: `YES`

### Example 2: `2 2 2`

All piles are already equal, but we must perform exactly one move.

After transferring one stone, the piles will no longer be equal.

Answer: `NO`

---

## 6. Complexity Analysis

For each test case:

| Operation | Complexity |
|---|---|
| Calculate sum | O(1) |
| Find maximum | O(1) |
| Find minimum | O(1) |
| Check conditions | O(1) |

**Time Complexity:** O(1) per test case.

**Auxiliary Space Complexity:** O(1).

---

## 7. Key Learnings

- Read constraints and understand the requirement of exactly one move.
- Transferring stones preserves the total sum.
- Divisibility can help identify whether equal distribution is possible.
- Think about the initial state relative to the required final state.
- A mathematical observation can eliminate unnecessary simulation.

---

## 8. Final Approach

The solution uses two simple mathematical checks:

1. The sum of all three piles must be divisible by 3.
2. The difference between the largest and smallest pile must be exactly 2.

If both are true, print `YES`; otherwise, print `NO`.
