# 📖 Chapter 1201: Ugly Number III

> **Difficulty**: Medium · **Date**: `2026-12-01`  
> 🔗 **LeetCode Link**: [https://leetcode.com/problems/ugly-number-iii/](https://leetcode.com/problems/ugly-number-iii/)  
> 📄 **Cheat Sheet PDF**: [Download 2-Page Colorful PDF](./cheatsheet.html) · [View Hinglish Version](./README_HINGLISH.md)

---

## 1. 🎯 Problem Statement & Objective
An ugly number is a positive integer that is divisible by `a`, `b`, or `c`. Given four integers `n`, `a`, `b`, and `c`, return the `n th ` ugly number . Example 1: ``` Input: n = 3, a = 2, b = 3, c = 5 Output: 4 Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3 rd is 4. ``` Example 2: ``` Input: n = 4, a = 2, b = 3, c = 4 Output: 6 Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4 th is 6. ``` Example 3: ``` Input: n = 5, a = 2, b = 11, c = 13 Output: 10 Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5 th is 10. ``` Constraints: `1 <= n, a, b, c <= 10 9 ` `1 <= a * b * c <= 10 18 ` It is guaranteed that the result will be in range `[1, 2 * 10 9 ]`.

---

## 2. 🧠 Topics You Need to Know (Prerequisites)
- `Math`
- `Binary Search`
- `Combinatorics`
- `Number Theory`
- `Least Common Multiple`
- `Euclidean Algorithm`
- `Greatest Common Divisor`
- `Inclusion-Exclusion Principle`

---

## 3. 💡 Core Concept Used
Optimal algorithmic pattern matching the problem constraints.

---

## 4. ⚡ Trick to Remember (Interview Intuition)
> 💡 **Mental Model**:
> Break down the problem using optimal state invariants and in-place transformations to eliminate duplicate work.

---

## 5. 🔄 All Stages Summary
| Stage | Details |
|:---|:---|
| **Stage 1: Understand** | Analyzed constraints and target guarantees. |
| **Stage 2: Research** | Matched optimal DSA paradigm (Math, Binary Search, Combinatorics). |
| **Stage 3: Plan** | Structured invariant and edge case handling. |
| **Stage 4: Code** | Clean, verified implementation in Python. |
| **Stage 5: Validate** | AST syntax validation and testcase execution passed. |
| **Stage 6: Complexity** | Optimal asymptotic bounds. |

---

## 6. 💻 Complete Solution Code

```python
import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Helper to compute LCM safely using GCD
        def lcm(x: int, y: int) -> int:
            return x // math.gcd(x, y) * y

        # Precompute pairwise and triple LCMs for inclusion-exclusion
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        # Count how many numbers <= x are divisible by a, b, or c
        def count(x: int) -> int:
            return (x // a + x // b + x // c
                    - x // ab - x // ac - x // bc
                    + x // abc)

        # Binary search for the smallest x such that count(x) >= n
        lo, hi = 1, 2 * 10**9  # result is guaranteed to be within [1, 2e9]
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
```

---

## 7. ⏱️ Complexity Analysis
### Explanation

**Intuition**  
An “ugly number” is any positive integer divisible by at least one of `a`, `b`, or `c`.  
For a given bound `x`, we can count how many integers in `[1, x]` are divisible by `a`, `b`, or `c` using the inclusion–exclusion principle:



`count(x)` is monotonic (non-decreasing) in `x`. Therefore, we can binary search the smallest `x` such that `count(x) >= n`; that `x` is exactly the `n`-th ugly number.

**Algorithm**
1. Compute the required LCMs: `lcm(a,b)`, `lcm(a,c)`, `lcm(b,c)`, and `lcm(a,b,c)`.
2. Define `count(x)` using inclusion–exclusion.
3. Binary search over `[1, 2·10^9]` (the problem guarantees the answer lies in this range).
   - If `count(mid) >= n`, move `hi = mid`.
   - Else, move `lo = mid + 1`.
4. Return `lo`.

**Complexity Analysis**
- Time: `O(log(2·10^9))` ≈ 31 iterations; each iteration does `O(1)` arithmetic and GCD/LCM operations. Overall `O(log MAX)`.
- Space: `O(1)` extra space.

**Correctness Sketch**
- Inclusion–exclusion correctly counts the size of the union of three sets of multiples.
- Binary search finds the minimal `x` with at least `n` ugly numbers `≤ x`, which is precisely the `n`-th ugly number.
- The upper bound `2·10^9` is safe by the problem guarantee.

### Explanation

**Intuition**  
An “ugly number” is any positive integer divisible by at least one of `a`, `b`, or `c`.  
For a given bound `x`, we can count how many integers in `[1, x]` are divisible by `a`, `b`, or `c` using the inclusion–exclusion principle:



`count(x)` is monotonic (non-decreasing) in `x`. Therefore, we can binary search the smallest `x` such that `count(x) >= n`; that `x` is exactly the `n`-th ugly number.

**Algorithm**
1. Compute the required LCMs: `lcm(a,b)`, `lcm(a,c)`, `lcm(b,c)`, and `lcm(a,b,c)`.
2. Define `count(x)` using inclusion–exclusion.
3. Binary search over `[1, 2·10^9]` (the problem guarantees the answer lies in this range).
   - If `count(mid) >= n`, move `hi = mid`.
   - Else, move `lo = mid + 1`.
4. Return `lo`.

**Complexity Analysis**
- Time: `O(log(2·10^9))` ≈ 31 iterations; each iteration does `O(1)` arithmetic and GCD/LCM operations. Overall `O(log MAX)`.
- Space: `O(1)` extra space.

**Correctness Sketch**
- Inclusion–exclusion correctly counts the size of the union of three sets of multiples.
- Binary search finds the minimal `x` with at least `n` ugly numbers `≤ x`, which is precisely the `n`-th ugly number.
- The upper bound `2·10^9` is safe by the problem guarantee.
