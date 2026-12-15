from collections import defaultdict


class TimeMap:
    def __init__(self):
        self.d: defaultdict[str, list[tuple[int, str]]] = defaultdict(list)
    
    # Space Complexity:
    #   d: O(k + N) [k: key count, N: total value/timestamp count]

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.d[key].append((timestamp, value))
    
    # Time Complexity: O(1)
    # Space Complexity: O(1)

    def get(self, key: str, timestamp: int) -> str:
        v, a = "", self.d.get(key, [])
        l, r = 0, len(a) - 1
        while l <= r:
            m = (l + r) // 2
            if a[m][0] <= timestamp:
                v = a[m][1]
                l = m + 1
            else:
                r = m - 1
        return v
    
    # Time Complexity: O(log(n)) [n: key's value/timestamp count]
    # Space Complexity: O(1)
