import heapq
from collections import defaultdict


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        g = defaultdict(list)
        for u, v, t in times:
            g[u].append((v, t))
        d, h = {}, [(0, k)]
        while h:
            c, u = heapq.heappop(h)
            if u in d:
                continue
            d[u] = c
            for v, t in g[u]:
                if v not in d:
                    heapq.heappush(h, (c + t, v))
        return max(d.values()) if len(d) == n else -1


# Time Complexity: O(Elog(V))
# Space Complexity: O(V + E)
