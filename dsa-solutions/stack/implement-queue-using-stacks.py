class MyQueue:
    def __init__(self):
        self.s1 = []
        self.s2 = []
    
    # Space Complexity:
    #   s1: O(n)
    #   s2: O(n)

    def push(self, x: int) -> None:
        self.s1.append(x)
    
    # Time Complexity: O(1)
    # Space Complexity: O(1)

    def pop(self) -> int:
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2.pop()
    
    # Time Complexity: O(1) [amortized]
    # Space Complexity: O(1)

    def peek(self) -> int:
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2[-1]
    
    # Time Complexity: O(1) [amortized]
    # Space Complexity: O(1)

    def empty(self) -> bool:
        return not self.s1 and not self.s2
    
    # Time Complexity: O(1)
    # Space Complexity: O(1)
