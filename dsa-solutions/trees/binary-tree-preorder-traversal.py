from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        s = []

        def preorder(n: TreeNode | None) -> None:
            if not n:
                return
            s.append(n.val)
            if n.left:
                preorder(n.left)
            if n.right:
                preorder(n.right)

        preorder(root)
        return s


# Time Complexity: O(n)
# Space Complexity: O(h) [h: tree height]
