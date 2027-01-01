class Solution:
    def firstBadVersion(self, n: int) -> int:
        low, high = 1, n
        check = isBadVersion  # Local variable lookup is faster than global lookup
        
        while low < high:
            mid = (low + high) >> 1
            if check(mid):
                high = mid
            else:
                low = mid + 1
                
        return low
