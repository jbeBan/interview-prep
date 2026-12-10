class Solution:
    def trap(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        t, lm, rm = 0, height[l], height[r]
        while l < r:
            if lm < rm:
                l += 1
                lm = max(lm, height[l])
                t += lm - height[l]
            else:
                r -= 1
                rm = max(rm, height[r])
                t += rm - height[r]
        return t


# Time Complexity: O(n)
# Space Complexity: O(1)
