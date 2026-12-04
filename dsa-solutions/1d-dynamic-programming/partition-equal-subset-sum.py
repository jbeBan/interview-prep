class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        if sum(nums) % 2:
            return False
        t = sum(nums) // 2
        dp = [False] * (t + 1)
        dp[0] = True
        for i in range(len(nums)):
            ndp = [False] * (t + 1)
            for j in range(1, t + 1):
                if j >= nums[i]:
                    ndp[j] = dp[j] or dp[j - nums[i]]
                else:
                    ndp[j] = dp[j]
            dp = ndp
        return dp[t]


# Time Complexity: O(n * t) [t: nums sum halved]
# Space Complexity: O(t) [t: nums sum halved]
