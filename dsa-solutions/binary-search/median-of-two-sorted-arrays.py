from math import inf


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a
        t = len(a) + len(b)
        h = t // 2
        l, r = 0, len(a) - 1
        while True:
            ai = (l + r) // 2
            bi = h - ai - 2
            al = a[ai] if ai >= 0 else -inf
            ar = a[ai + 1] if ai + 1 < len(a) else inf
            bl = b[bi] if bi >= 0 else -inf
            br = b[bi + 1] if bi + 1 < len(b) else inf
            if al > br:
                r = ai - 1
            elif bl > ar:
                l = ai + 1
            else:
                return min(ar, br) if t % 2 else (max(al, bl) + min(ar, br)) / 2


# Time Complexity: O(log(min(m, n)))
# Space Complexity: O(1)
