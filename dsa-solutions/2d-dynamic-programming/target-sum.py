from collections import defaultdict


class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        dp = defaultdict(int)
        dp[0] = 1
        for n in nums:
            ndp = defaultdict(int)
            for t, c in dp.items():
                ndp[t + n] += c
                ndp[t - n] += c
            dp = ndp
        return dp[target]


# Time Complexity: O(n * s) [n: nums length, s: nums sum]
# Space Complexity: O(s) [s: nums sum]
