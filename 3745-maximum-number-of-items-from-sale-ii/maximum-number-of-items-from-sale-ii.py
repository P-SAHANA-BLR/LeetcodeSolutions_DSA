from functools import cmp_to_key
from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1

        # Count how many other items have a factor divisible by f
        div_count = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                total = 0
                for mult in range(f, n + 1, f):
                    total += freq[mult]
                div_count[f] = total - 1

        # Each entry: (gain_per_copy, price, max_copies)
        tiers = []
        inf = budget + 1
        for factor, price in items:
            if price > budget:
                continue
            d = div_count[factor]
            if d > 0:
                tiers.append((2, price, d))
            tiers.append((1, price, inf))

        def cmp(a, b):
            g1, p1, _ = a
            g2, p2, _ = b
            # Compare g1 / p1 vs g2 / p2 without floating-point error
            lhs = g1 * p2
            rhs = g2 * p1
            if lhs != rhs:
                return -1 if lhs > rhs else 1
            return p1 - p2

        tiers.sort(key=cmp_to_key(cmp))

        rem_budget = budget
        total_items = 0

        for gain, price, max_copies in tiers:
            if rem_budget < price:
                continue
            take = min(max_copies, rem_budget // price)
            total_items += take * gain
            rem_budget -= take * price

        return total_items
