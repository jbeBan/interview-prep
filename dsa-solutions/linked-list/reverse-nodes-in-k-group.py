from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: "ListNode | None" = None


class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        def kth_after(c: ListNode | None, s: int) -> ListNode | None:
            for _ in range(s):
                if c is None:
                    return None
                c = c.next
            return c

        def reverse(b: ListNode, e: ListNode | None) -> None:
            p, c = e, b
            while c != e:
                n = c.next
                c.next = p
                p, c = c, n

        d = ListNode(0, head)
        gp = d
        while True:
            kth = kth_after(gp, k)
            if kth is None:
                break
            gn = kth.next
            gh = gp.next
            reverse(gh, gn)
            gp.next = kth
            gp = gh
        return d.next


# Time Complexity: O(n)
# Space Complexity: O(1)
