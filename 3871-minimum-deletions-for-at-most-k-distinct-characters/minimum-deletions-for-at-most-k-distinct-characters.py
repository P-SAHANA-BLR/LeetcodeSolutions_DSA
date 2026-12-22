from collections import Counter


class Solution:

  def minDeletion(self, s: str, k: int) -> int:
    # Count frequency of each distinct character
    freqs = sorted(Counter(s).values())

    # If distinct characters are already <= k, no deletions needed
    if len(freqs) <= k:
      return 0

    # Delete all occurrences of the least frequent characters
    return sum(freqs[: len(freqs) - k])
