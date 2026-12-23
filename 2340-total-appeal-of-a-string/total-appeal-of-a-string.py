class Solution:

  def appealSum(self, s: str) -> int:
    n = len(s)
    last_seen = {}
    total_appeal = 0

    for i, ch in enumerate(s):
      prev = last_seen.get(ch, -1)
      # Number of substrings where s[i] is the leftmost occurrence of ch
      total_appeal += (i - prev) * (n - i)
      last_seen[ch] = i

    return total_appeal
