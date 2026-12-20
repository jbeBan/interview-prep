class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        pr = [i for i in range(len(edges) + 1)]
        rk = [1] * (len(edges) + 1)

        def find(n):
            p = pr[n]
            while p != pr[p]:
                pr[p] = pr[pr[p]]
                p = pr[p]
            return p

        def union(u, v):
            pu, pv = find(u), find(v)
            if pu == pv:
                return False
            if rk[pu] > rk[pv]:
                pr[pv] = pu
                rk[pu] += rk[pv]
            else:
                pr[pu] = pv
                rk[pv] += rk[pu]
            return True

        for u, v in edges:
            if not union(u, v):
                return [u, v]

# Time Complexity: O(n)
# Space Complexity: O(n)
