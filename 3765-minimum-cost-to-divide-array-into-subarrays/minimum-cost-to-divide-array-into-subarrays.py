from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # Prefix sums of nums
        pref_nums = [0] * (n + 1)
        for idx in range(n):
            pref_nums[idx + 1] = pref_nums[idx] + nums[idx]
            
        # Suffix sums of cost
        suff_cost = [0] * (n + 1)
        for idx in range(n - 1, -1, -1):
            suff_cost[idx] = suff_cost[idx + 1] + cost[idx]
            
        # dp[j]: minimum total cost to partition nums[j..n-1]
        # when adding a new cut at j shifts all subsequent subarrays' indices by +1
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        
        for j in range(n - 1, -1, -1):
            for r in range(j, n):
                # Cost of subarray [j..r] as the 1st subarray of suffix [j..n-1],
                # plus k * suff_cost[r + 1] for shifting all later subarrays' index i by +1
                subarray_cost = (pref_nums[r + 1] + k) * (suff_cost[j] - suff_cost[r + 1])
                shift_penalty = k * suff_cost[r + 1]
                dp[j] = min(dp[j], subarray_cost + shift_penalty + dp[r + 1])
                
        return dp[0]
