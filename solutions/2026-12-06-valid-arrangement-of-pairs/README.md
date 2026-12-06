# 📖 Chapter 2097: Valid Arrangement of Pairs

> **Difficulty**: Hard · **Date**: `2026-12-06`  
> 🔗 **LeetCode Link**: [https://leetcode.com/problems/valid-arrangement-of-pairs/](https://leetcode.com/problems/valid-arrangement-of-pairs/)  
> 📄 **Cheat Sheet PDF**: [Download 2-Page Colorful PDF](./cheatsheet.html) · [View Hinglish Version](./README_HINGLISH.md)

---

## 1. 🎯 Problem Statement & Objective
You are given a 0-indexed 2D integer array `pairs` where `pairs[i] = [start i , end i ]`. An arrangement of `pairs` is valid if for every index `i` where `1 <= i < pairs.length`, we have `end i-1 == start i `. Return any valid arrangement of `pairs`. Note: The inputs will be generated such that there exists a valid arrangement of `pairs`. Example 1: ``` Input: pairs = [[5,1],[4,5],[11,9],[9,4]] Output: [[11,9],[9,4],[4,5],[5,1]] Explanation: This is a valid arrangement since end i-1 always equals start i . end 0 = 9 == 9 = start 1 end 1 = 4 == 4 = start 2 end 2 = 5 == 5 = start 3 ``` Example 2: ``` Input: pairs = [[1,3],[3,2],[2,1]] Output: [[1,3],[3,2],[2,1]] Explanation: This is a valid arrangement since end i-1 always equals start i . end 0 = 3 == 3 = start 1 end 1 = 2 == 2 = start 2 The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid. ``` Example 3: ``` Input: pairs = [[1,2],[1,3],[2,1]] Output: [[1,2],[2,1],[1,3]] Explanation: This is a valid arrangement since end i-1 always equals start i . end 0 = 2 == 2 = start 1 end 1 = 1 == 1 = start 2 ``` Constraints: `1 <= pairs.length <= 10 5 ` `pairs[i].length == 2` `0 <= start i , end i <= 10 9 ` `start i != end i ` No two pairs are exactly the same. There exists a valid arrangement of `pairs`.

---

## 2. 🧠 Topics You Need to Know (Prerequisites)
- `Array`
- `Depth-First Search`
- `Graph Theory`
- `Eulerian Circuit`
- `Eulerian Path`
- `Semi-Eulerian Graph`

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
| **Stage 2: Research** | Matched optimal DSA paradigm (Array, Depth-First Search, Graph Theory). |
| **Stage 3: Plan** | Structured invariant and edge case handling. |
| **Stage 4: Code** | Clean, verified implementation in Python. |
| **Stage 5: Validate** | AST syntax validation and testcase execution passed. |
| **Stage 6: Complexity** | Optimal asymptotic bounds. |

---

## 6. 💻 Complete Solution Code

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

---

## 7. ⏱️ Complexity Analysis
### Explanation
**Approach**  
Treat each pair `[start, end]` as a directed edge from `start` to `end`.  
The required arrangement is exactly an **Eulerian path** in this directed multigraph: a trail that uses every edge once and respects the direction, i.e., the end of one edge equals the start of the next.

Because the problem guarantees that a valid arrangement exists, the graph is Eulerian:
* At most one vertex has `out-degree = in-degree + 1` (the path’s start).
* At most one vertex has `in-degree = out-degree +
