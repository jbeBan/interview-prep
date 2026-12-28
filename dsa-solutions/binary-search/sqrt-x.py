class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x
        while l < r:
            m = (l + r + 1) // 2
            if m * m > x:
                r = m - 1
            else:
                l = m
        return l


# Time Complexity: O(log(n))
# Space Complexity: O(1)
