from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        s = []

        def postorder(n: TreeNode | None) -> None:
            if not n:
                return
            if n.left:
                postorder(n.left)
            if n.right:
                postorder(n.right)
            s.append(n.val)

        postorder(root)
        return s


# Time Complexity: O(n)
# Space Complexity: O(h) [h: tree height]
