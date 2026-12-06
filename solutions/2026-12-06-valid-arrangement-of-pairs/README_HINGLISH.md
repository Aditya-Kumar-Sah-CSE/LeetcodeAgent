# 📖 Chapter 2097: Valid Arrangement of Pairs (Hinglish Edition)

> **कठिनाई (Difficulty)**: Hard · **तारीख**: `2026-12-06`  
> 🔗 **LeetCode Link**: [https://leetcode.com/problems/valid-arrangement-of-pairs/](https://leetcode.com/problems/valid-arrangement-of-pairs/)  
> 📄 **Cheat Sheet PDF**: [2-Page Colorful PDF डाउनलोड करें](./cheatsheet.html) · [English Version](./README.md)

---

## 1. 🎯 Problem Ka Asaan Matlab
You are given a 0-indexed 2D integer array `pairs` where `pairs[i] = [start i , end i ]`. An arrangement of `pairs` is valid if for every index `i` where `1 <= i < pairs.length`, we have `end i-1 == start i `. Return any valid arrangement of `pairs`. Note: The inputs will be generated such that there exists a valid arrangement of `pairs`. Example 1: ``` Input: pairs = [[5,1],[4,5],[11,9],[9,4]] Ou...

---

## 2. 🧠 Kaunse Topics Pata Hone Chahiye?
- **Array**
- **Depth-First Search**
- **Graph Theory**
- **Eulerian Circuit**
- **Eulerian Path**
- **Semi-Eulerian Graph**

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
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        from collections import defaultdict
        import sys
        sys.setrecursionlimit(10**6)

        # build adjacency list: node -> list of (next_node, edge_index)
        adj = defaultdict(list)
        degree = defaultdict(int)          # out-degree - in-degree
        for idx, (a, b) in enumerate(pairs):
            adj[a].append((b, idx))
            degree[a] += 1
            degree[b] -= 1

        # find the start node of the Eulerian path
        start = None
        for node, d in degree.items():
            if d > 0:          # out-degree > in-degree
                start = node
                break
        if start is None:      # all degrees balanced -> any node with outgoing edges
            start = next(node for node in adj if adj[node])

        # reverse each adjacency list so we can pop from the end (O(1))
        for node in adj:
            adj[node].reverse()

        res = []               # will store edge indices in reverse order

        def dfs(v: int):
            while adj[v]:
                w, idx = adj[v].pop()   # take an edge
                dfs(w)
                res.append(idx)         # add edge after exploring its endpoint

        dfs(start)

        # reverse the collected indices to obtain the correct order
        order = res[::-1]
        return [pairs[i] for i in order]
```
