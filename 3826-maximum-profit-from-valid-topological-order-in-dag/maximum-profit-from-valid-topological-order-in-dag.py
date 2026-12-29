from typing import List


class Solution:

  def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
    prereq = [0] * n
    for u, v in edges:
      prereq[v] |= 1 << u

    full_mask = (1 << n) - 1
    dp = [-1] * (1 << n)
    dp[0] = 0

    for mask in range(full_mask):
      curr_profit = dp[mask]
      if curr_profit == -1:
        continue

      pos = mask.bit_count() + 1
      unvisited = full_mask ^ mask

      while unvisited:
        low_bit = unvisited & -unvisited
        v = low_bit.bit_length() - 1

        if (mask & prereq[v]) == prereq[v]:
          nxt_mask = mask | low_bit
          new_profit = curr_profit + score[v] * pos
          if new_profit > dp[nxt_mask]:
            dp[nxt_mask] = new_profit

        unvisited ^= low_bit

    return dp[full_mask]
