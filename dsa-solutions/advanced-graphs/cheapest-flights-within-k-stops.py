from math import inf


class Solution:
    def findCheapestPrice(
        self, n: int, flights: list[list[int]], src: int, dst: int, k: int
    ) -> int:
        cc = [inf] * n
        cc[src] = 0
        for _ in range(k + 1):
            nc = cc.copy()
            for u, v, c in flights:
                if cc[u] == inf:
                    continue
                nc[v] = min(nc[v], cc[u] + c)
            cc = nc
        return -1 if cc[dst] == inf else cc[dst]


# Time Complexity: O(k * (n + E)) [E: flights length]
# Space Complexity: O(n)
