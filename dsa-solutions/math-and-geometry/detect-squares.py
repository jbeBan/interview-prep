from collections import Counter


class CountSquares:
    def __init__(self):
        self.pc = Counter()

    # Space Complexity:
    #   pc: O(n) [n: distinct points count]

    def add(self, point: list[int]) -> None:
        self.pc[tuple(point)] += 1

    # Time Complexity: O(1)
    # Space Complexity: O(1)

    def count(self, point: list[int]) -> int:
        r = 0
        px, py = point
        for (x, y), c in self.pc.items():
            if x == px or y == py or abs(py - y) != abs(px - x):
                continue
            r += c * self.pc.get((x, py), 0) * self.pc.get((px, y), 0)
        return r

    # Time Complexity: O(n) [n: distinct points count]
    # Space Complexity: O(1)
