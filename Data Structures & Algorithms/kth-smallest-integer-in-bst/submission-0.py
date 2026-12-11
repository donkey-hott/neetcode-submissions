# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        candidate = root.val

        def search(root: Optional[TreeNode]) -> None:
            nonlocal candidate
            nonlocal k
            if not root: return None

            search(root.left)
            k -= 1
            if k == 0:
                candidate = root.val
            search(root.right)
        search(root)
        return candidate
        

