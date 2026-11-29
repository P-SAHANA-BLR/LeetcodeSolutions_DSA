class Solution:

    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]  # Path compression
                i = parent[i]
            return i

        ans = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)

            # Already in the same friend group
            if root_u == root_v:
                ans.append(True)
                continue

            # Check if merging root_u and root_v connects any restricted pair
            can_merge = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                if (root_x == root_u and root_y == root_v) or (
                    root_x == root_v and root_y == root_u
                ):
                    can_merge = False
                    break

            if can_merge:
                parent[root_u] = root_v
                ans.append(True)
            else:
                ans.append(False)

        return ans
