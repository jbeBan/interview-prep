import heapq
from collections import defaultdict


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        N = len(points)
        g = defaultdict(list)
        for i in range(N):
            ux, uy = points[i]
            for j in range(i + 1, N):
                vx, vy = points[j]
                d = abs(ux - vx) + abs(uy - vy)
                g[i].append((d, j))
                g[j].append((d, i))
        r = 0
        h, v = [(0, 0)], set()
        while len(v) < N:
            ic, i = heapq.heappop(h)
            if i in v:
                continue
            r += ic
            v.add(i)
            for jc, j in g[i]:
                if j not in v:
                    heapq.heappush(h, (jc, j))
        return r


# Time Complexity: O(n^2 * log(n))
# Space Complexity: O(n^2)
