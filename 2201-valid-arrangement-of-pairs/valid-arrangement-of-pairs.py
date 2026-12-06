from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        # 1. Build graph and record in/out degrees
        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1
            
        # 2. Find the starting node for the Eulerian path
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
                
        # 3. Hierholzer's algorithm (iterative DFS to avoid recursion limit)
        stack = [start_node]
        path = []
        
        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        # 4. Reverse path and pair consecutive vertices
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
