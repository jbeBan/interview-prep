import itertools
from collections import deque


class Solution:
    def foreignDictionary(self, words: list[str]) -> str:
        g = {c: set() for w in words for c in w}
        d = {c: 0 for c in g}
        for w1, w2 in itertools.pairwise(words):
            ml = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:ml] == w2[:ml]:
                return ""
            for c1, c2 in zip(w1, w2):
                if c1 == c2:
                    continue
                if c2 not in g[c1]:
                    g[c1].add(c2)
                    d[c2] += 1
                break
        q = deque(c for c in d if not d[c])
        r = []
        while q:
            c = q.popleft()
            r.append(c)
            for n in g[c]:
                d[n] -= 1
                if not d[n]:
                    q.append(n)
        return "".join(r) if len(r) == len(d) else ""


# Time Complexity: O(n + V + E) [n: words character count, V: distinct letters, E: unique ordering rules]
# Space Complexity: O(V + E) [V: distinct letters, E: unique ordering rules]
