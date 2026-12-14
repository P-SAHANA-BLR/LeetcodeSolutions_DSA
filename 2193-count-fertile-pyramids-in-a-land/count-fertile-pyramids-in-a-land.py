class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_regular(g: list[list[int]]) -> int:
            m, n = len(g), len(g[0])
            # Copy the grid so we don't mutate the input
            dp = [row[:] for row in g]
            total = 0
            
            # Iterate bottom-up from the second-to-last row
            for r in range(m - 2, -1, -1):
                # Skip first and last columns since they can't be apices of height >= 2
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        # A max height of h yields (h - 1) valid pyramids (heights 2..h)
                        total += dp[r][c] - 1
                        
            return total

        # Count regular pyramids + inverse pyramids (regular pyramids on flipped grid)
        return count_regular(grid) + count_regular(grid[::-1])
