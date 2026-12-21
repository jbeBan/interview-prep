from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        s = []

        def inorder(n: TreeNode | None) -> None:
            if not n:
                return
            if n.left:
                inorder(n.left)
            s.append(n.val)
            if n.right:
                inorder(n.right)

        inorder(root)
        return s


# Time Complexity: O(n)
# Space Complexity: O(h) [h: tree height]
