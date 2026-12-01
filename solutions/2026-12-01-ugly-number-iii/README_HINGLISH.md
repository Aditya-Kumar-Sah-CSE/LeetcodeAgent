# 📖 Chapter 1201: Ugly Number III (Hinglish Edition)

> **कठिनाई (Difficulty)**: Medium · **तारीख**: `2026-12-01`  
> 🔗 **LeetCode Link**: [https://leetcode.com/problems/ugly-number-iii/](https://leetcode.com/problems/ugly-number-iii/)  
> 📄 **Cheat Sheet PDF**: [2-Page Colorful PDF डाउनलोड करें](./cheatsheet.html) · [English Version](./README.md)

---

## 1. 🎯 Problem Ka Asaan Matlab
An ugly number is a positive integer that is divisible by `a`, `b`, or `c`. Given four integers `n`, `a`, `b`, and `c`, return the `n th ` ugly number . Example 1: ``` Input: n = 3, a = 2, b = 3, c = 5 Output: 4 Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3 rd is 4. ``` Example 2: ``` Input: n = 4, a = 2, b = 3, c = 4 Output: 6 Explanation: The ugly numbers are 2, 3, 4, 6, 8, ...

---

## 2. 🧠 Kaunse Topics Pata Hone Chahiye?
- **Math**
- **Binary Search**
- **Combinatorics**
- **Number Theory**
- **Least Common Multiple**
- **Euclidean Algorithm**
- **Greatest Common Divisor**
- **Inclusion-Exclusion Principle**

---

## 3. 💡 Main Concept
Optimal DSA pattern aur constraints ke anusaar solution.

---

## 4. ⚡ Yaad Rakhne Ki Mast Trick (Interview Formula)
> 💡 **Trick**:
> Problem ko step-by-step simplify karo aur extra work ko avoid karne ke liye in-place marking use karo!

---

## 5. 💻 Complete Code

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
