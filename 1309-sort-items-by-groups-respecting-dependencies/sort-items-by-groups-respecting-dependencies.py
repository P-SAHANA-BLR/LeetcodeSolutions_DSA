from collections import deque


class Solution:

  def sortItems(
      self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
  ) -> list[int]:
    # 1. Give every ungrouped item (-1) its own unique group ID
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    # 2. Build dependency graphs for items and groups
    item_graph = [[] for _ in range(n)]
    item_indegree = [0] * n

    group_graph = [[] for _ in range(group_id)]
    group_indegree = [0] * group_id

    for curr in range(n):
      for prev in beforeItems[curr]:
        # Item-level dependency
        item_graph[prev].append(curr)
        item_indegree[curr] += 1

        # Group-level dependency (only when items are in different groups)
        if group[prev] != group[curr]:
          group_graph[group[prev]].append(group[curr])
          group_indegree[group[curr]] += 1

    # Helper for Kahn's topological sort
    def topo_sort(graph: list[list[int]], indegree: list[int]) -> list[int]:
      q = deque(i for i, deg in enumerate(indegree) if deg == 0)
      order = []
      while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
          indegree[nxt] -= 1
          if indegree[nxt] == 0:
            q.append(nxt)
      return order if len(order) == len(graph) else []

    # 3. Sort groups and items independently
    sorted_groups = topo_sort(group_graph, group_indegree)
    if not sorted_groups:
      return []

    sorted_items = topo_sort(item_graph, item_indegree)
    if not sorted_items:
      return []

    # 4. Group sorted items into buckets, then flatten by sorted group order
    grouped_items = [[] for _ in range(group_id)]
    for item in sorted_items:
      grouped_items[group[item]].append(item)

    result = []
    for grp in sorted_groups:
      result.extend(grouped_items[grp])

    return result
    