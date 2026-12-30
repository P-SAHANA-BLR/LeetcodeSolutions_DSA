from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # Count occurrences of each string
        counts = Counter(arr)
        
        # Iterate through arr in original order to find the kth distinct string
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
                    
        return ""
