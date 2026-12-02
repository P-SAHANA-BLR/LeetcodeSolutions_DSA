from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
            
        def union(i: int, j: int) -> None:
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        # 1. Build connected components
        for a, b in pairs:
            union(a, b)
            
        # 2. Group indices and characters by their root parent
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
            
        # 3. Sort characters within each component and rebuild the string
        res = list(s)
        for indices in groups.values():
            chars = [s[i] for i in indices]
            chars.sort()
            # Since `i` iterates from 0 to n-1, `indices` is already sorted
            for idx, char in zip(indices, chars):
                res[idx] = char
                
        return "".join(res)
