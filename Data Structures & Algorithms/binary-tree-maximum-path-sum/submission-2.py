# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        maximum = float('-inf')

        def search(root: Optional[TreeNode]) -> int:
            if not root: return 0

            nonlocal maximum

            left_path = max(0, search(root.left))
            right_path = max(0, search(root.right))

            maximum = max(maximum, root.val + left_path + right_path)
            return root.val + max(left_path, right_path)
        
        search(root)
        return maximum