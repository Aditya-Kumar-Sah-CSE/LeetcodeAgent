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
