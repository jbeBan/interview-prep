class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        m, n = len(s1), len(s2)
        if n > m:
            s1, s2 = s2, s1
            m, n = n, m
        dp = [False] * (n + 1)
        for i in range(m, -1, -1):
            ndp = [False] * n + [i == m]
            for j in range(n, -1, -1):
                if i < m and s1[i] == s3[i + j] and dp[j]:
                    ndp[j] = True
                if j < n and s2[j] == s3[i + j] and ndp[j + 1]:
                    ndp[j] = True
            dp = ndp
        return dp[0]


# Time Complexity: O(m * n) [m: s1 length, n: s2 length]
# Space Complexity: O(min(m, n)) [m: s1 length, n: s2 length]
