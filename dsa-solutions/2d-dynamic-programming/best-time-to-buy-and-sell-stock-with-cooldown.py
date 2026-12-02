class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp1b = dp1s = dp2b = 0
        for i in range(n - 1, -1, -1):
            dpb = max(dp1s - prices[i], dp1b)
            dps = max(dp2b + prices[i], dp1s)
            dp2b = dp1b
            dp1b, dp1s = dpb, dps
        return dp1b


# Time Complexity: O(n)
# Space Complexity: O(1)
