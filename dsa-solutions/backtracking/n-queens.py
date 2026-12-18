class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        cl, pd, nd = set(), set(), set()
        s, b = [], [["."] * n for _ in range(n)]

        def solve(r: int) -> None:
            if r == n:
                s.append(["".join(row) for row in b])
                return
            for c in range(n):
                if c in cl or (r + c) in pd or (r - c) in nd:
                    continue
                cl.add(c)
                pd.add(r + c)
                nd.add(r - c)
                b[r][c] = "Q"
                solve(r + 1)
                cl.remove(c)
                pd.remove(r + c)
                nd.remove(r - c)
                b[r][c] = "."

        solve(0)
        return s


# Time Complexity: O(n!)
# Space Complexity: O(n^2)
