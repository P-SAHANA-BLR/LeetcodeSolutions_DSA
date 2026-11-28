from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        max_factor = 1500
        freq = [0] * (max_factor + 1)
        
        for factor, _ in items:
            freq[factor] += 1
            
        # Precompute free items gained when buying at least 1 copy of an item
        divisible_count = [0] * (max_factor + 1)
        for f in range(1, max_factor + 1):
            if freq[f] > 0:
                count = 0
                for multiple in range(f, max_factor + 1, f):
                    count += freq[multiple]
                # Subtract 1 because item i doesn't give a free copy of itself
                divisible_count[f] = count - 1
                
        dp = [0] * (budget + 1)
        
        for factor, price in items:
            if price > budget:
                continue
                
            first_copy_gain = 1 + divisible_count[factor]
            
            # 1. Backward pass: Buy the 1st copy of this item (earns 1 + bonus)
            for c in range(budget, price - 1, -1):
                if dp[c - price] + first_copy_gain > dp[c]:
                    dp[c] = dp[c - price] + first_copy_gain
                    
            # 2. Forward pass: Buy 2nd, 3rd, ... copies of this item (earns +1 each)
            for c in range(price, budget + 1):
                if dp[c - price] + 1 > dp[c]:
                    dp[c] = dp[c - price] + 1
                    
        return max(dp)
