from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            # Base case: both strings exhausted
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1[i] is a digit -> expand 1 to 3 consecutive digits
            if i < n1 and s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n1)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        return True
                return False

            # Case 2: s2[j] is a digit -> expand 1 to 3 consecutive digits
            if j < n2 and s2[j].isdigit():
                val = 0
                for k in range(j, min(j + 3, n2)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        return True
                return False

            # Case 3: Both current positions (if valid) are letters
            if diff > 0:
                return j < n2 and dfs(i, j + 1, diff - 1)
            if diff < 0:
                return i < n1 and dfs(i + 1, j, diff + 1)

            # diff == 0: letters must match directly
            return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
