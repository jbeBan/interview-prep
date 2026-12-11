from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        m, d = [], deque()
        for r in range(len(nums)):
            while d and nums[d[-1]] < nums[r]:
                d.pop()
            d.append(r)
            if d[0] <= r - k:
                d.popleft()
            if r >= k - 1:
                m.append(nums[d[0]])
        return m


# Time Complexity: O(n)
# Space Complexity: O(k)
