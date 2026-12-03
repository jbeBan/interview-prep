class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if len(word1) < len(word2):
            word1, word2 = word2, word1
        m, n = len(word1), len(word2)
        dp = list(range(n, -1, -1))
        for i in range(m - 1, -1, -1):
            ndp = [0] * (n + 1)
            ndp[n] = m - i
            for j in range(n - 1, -1, -1):
                if word1[i] == word2[j]:
                    ndp[j] = dp[j + 1]
                else:
                    ndp[j] = 1 + min(dp[j], ndp[j + 1], dp[j + 1])
            dp = ndp
        return dp[0]


# Time Complexity: O(m * n) [m: word1 length, n: word2 length]
# Space Complexity: O(min(m, n)) [m: word1 length, n: word2 length]
