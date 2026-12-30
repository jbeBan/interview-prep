from collections import deque


class MyStack:
    def __init__(self):
        self.q = deque()

    # Space Complexity:
    #   q: O(n)

    def push(self, x: int) -> None:
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    # Time Complexity: O(n)
    # Space Complexity: O(1)

    def pop(self) -> int:
        return self.q.popleft()

    # Time Complexity: O(1)
    # Space Complexity: O(1)

    def top(self) -> int:
        return self.q[0]

    # Time Complexity: O(1)
    # Space Complexity: O(1)

    def empty(self) -> bool:
        return not self.q

    # Time Complexity: O(1)
    # Space Complexity: O(1)
