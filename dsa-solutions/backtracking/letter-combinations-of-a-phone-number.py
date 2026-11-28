class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        M = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        r, c = [], []

        def dfs(i: int) -> None:
            if i == len(digits):
                r.append("".join(c))
                return
            for l in M[digits[i]]:
                c.append(l)
                dfs(i + 1)
                c.pop()

        if digits:
            dfs(0)
        return r



# Time Complexity: O(n * 4^n)
# Space Complexity: O(n)
