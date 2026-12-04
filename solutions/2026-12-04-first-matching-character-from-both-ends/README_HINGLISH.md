# 📖 Chapter 3884: First Matching Character From Both Ends (Hinglish Edition)

> **कठिनाई (Difficulty)**: Easy · **तारीख**: `2026-12-04`  
> 🔗 **LeetCode Link**: [https://leetcode.com/problems/first-matching-character-from-both-ends/](https://leetcode.com/problems/first-matching-character-from-both-ends/)  
> 📄 **Cheat Sheet PDF**: [2-Page Colorful PDF डाउनलोड करें](./cheatsheet.html) · [English Version](./README.md)

---

## 1. 🎯 Problem Ka Asaan Matlab
You are given a string `s` of length `n` consisting of lowercase English letters. Return the smallest index `i` such that `s[i] == s[n - i - 1]`. If no such index exists, return -1. Example 1: Input: s = "abcacbd" Output: 1 Explanation: At index `i = 1`, `s[1]` and `s[5]` are both `'b'`. No smaller index satisfies the condition, so the answer is 1. Example 2: Input: s = "abc" Output: 1 Explanation...

---

## 2. 🧠 Kaunse Topics Pata Hone Chahiye?
- **Two Pointers**
- **String**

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
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        left, right = 0, len(s) - 1
        while left <= right:
            if s[left] == s[right]:
                return left
            left += 1
            right -= 1
        return -1
```
