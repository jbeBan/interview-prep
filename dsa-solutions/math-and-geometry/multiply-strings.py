class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        r = [0] * (len(num1) + len(num2))
        for i, a in enumerate(reversed(num1)):
            for j, b in enumerate(reversed(num2)):
                r[i + j] += int(a) * int(b)
                r[i + j + 1] += r[i + j] // 10
                r[i + j] %= 10
        return "".join(map(str, reversed(r))).lstrip("0")


# Time Complexity: O(m * n) [m: num1 length, n: num2 length]
# Space Complexity: O(m + n) [m: num1 length, n: num2 length]
