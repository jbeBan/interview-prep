class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        a, s = 0, []
        for i, h in enumerate(heights):
            b = i
            while s and s[-1][1] > h:
                ri, rh = s.pop()
                a = max(a, rh * (i - ri))
                b = ri
            s.append((b, h))
        for ri, rh in s:
            a = max(a, rh * (len(heights) - ri))
        return a


# Time Complexity: O(n)
# Space Complexity: O(n)
