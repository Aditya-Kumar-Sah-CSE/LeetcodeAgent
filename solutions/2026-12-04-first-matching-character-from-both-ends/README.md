# 📖 Chapter 3884: First Matching Character From Both Ends

> **Difficulty**: Easy · **Date**: `2026-12-04`  
> 🔗 **LeetCode Link**: [https://leetcode.com/problems/first-matching-character-from-both-ends/](https://leetcode.com/problems/first-matching-character-from-both-ends/)  
> 📄 **Cheat Sheet PDF**: [Download 2-Page Colorful PDF](./cheatsheet.html) · [View Hinglish Version](./README_HINGLISH.md)

---

## 1. 🎯 Problem Statement & Objective
You are given a string `s` of length `n` consisting of lowercase English letters. Return the smallest index `i` such that `s[i] == s[n - i - 1]`. If no such index exists, return -1. Example 1: Input: s = "abcacbd" Output: 1 Explanation: At index `i = 1`, `s[1]` and `s[5]` are both `'b'`. No smaller index satisfies the condition, so the answer is 1. Example 2: Input: s = "abc" Output: 1 Explanation: ​​​​​​​At index `i = 1`, the two compared positions coincide, so both characters are `'b'`. No smaller index satisfies the condition, so the answer is 1. Example 3: Input: s = "abcdab" Output: -1 Explanation: ​​​​​​​For every index `i`, the characters at positions `i` and `n - i - 1` are different. Therefore, no valid index exists, so the answer is -1. Constraints: `1 <= n == s.length <= 100` `s` consists of lowercase English letters.

---

## 2. 🧠 Topics You Need to Know (Prerequisites)
- `Two Pointers`
- `String`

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
| **Stage 2: Research** | Matched optimal DSA paradigm (Two Pointers, String). |
| **Stage 3: Plan** | Structured invariant and edge case handling. |
| **Stage 4: Code** | Clean, verified implementation in Python. |
| **Stage 5: Validate** | AST syntax validation and testcase execution passed. |
| **Stage 6: Complexity** | Optimal asymptotic bounds. |

---

## 6. 💻 Complete Solution Code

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

---

## 7. ⏱️ Complexity Analysis
### Explanation
We use two pointers starting at the beginning (`left`) and end (`right`) of the string. Because we need the **smallest** index `i` where `s[i] == s[n - i - 1]`, we check pairs from the outside inward. The first time the characters at `left` and `right` match, `left` is the smallest valid index, so we return it immediately. If the pointers cross without a match, no such index exists and we return `-1`.

- **Time Complexity:** O(n) — each character is visited at most once.
- **Space Complexity:** O(1) — only two integer pointers are used.
