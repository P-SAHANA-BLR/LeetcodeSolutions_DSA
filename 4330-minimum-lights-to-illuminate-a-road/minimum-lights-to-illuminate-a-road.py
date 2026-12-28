class Solution:

  def minLights(self, lights: list[int]) -> int:
    n = len(lights)
    diff = [0] * (n + 1)

    for i, v in enumerate(lights):
      if v > 0:
        left = max(0, i - v)
        right = min(n - 1, i + v)
        diff[left] += 1
        diff[right + 1] -= 1

    lit = [False] * n
    active = 0
    for i in range(n):
      active += diff[i]
      if active > 0:
        lit[i] = True

    added_bulbs = 0
    i = 0
    while i < n:
      if lit[i]:
        i += 1
      else:
        # Place a bulb at i + 1 to cover [i, i + 1, i + 2]
        added_bulbs += 1
        i += 3

    return added_bulbs
