class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        L1, L2 = len(word1), len(word2)
        r = []
        for i in range(max(L1, L2)):
            if i < L1:
                r.append(word1[i])
            if i < L2:
                r.append(word2[i])
        return "".join(r)


# Time Complexity: O(n)
# Space Complexity: O(n)
