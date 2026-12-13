from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        e = []

        def dfs(n: TreeNode | None) -> None:
            if not n:
                e.append("N")
                return
            e.append(str(n.val))
            dfs(n.left)
            dfs(n.right)

        dfs(root)
        return ":".join(e)

    def deserialize(self, data: str) -> TreeNode | None:
        d = iter(data.split(":"))

        def dfs() -> TreeNode | None:
            v = next(d)
            if v == "N":
                return None
            n = TreeNode(int(v))
            n.left = dfs()
            n.right = dfs()
            return n

        return dfs()


# Time Complexity: O(n)
# Space Complexity: O(h) [h: tree height]
