# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        def traverse(root: Optional[TreeNode], out: List[int]):
            if not root: return []

            traverse(root.left, out)
            traverse(root.right, out)
            out.append(root.val)
            return out

        return traverse(root, [])