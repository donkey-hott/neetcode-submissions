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

            left_path = search(root.left)
            right_path = search(root.right)

            left_path_sum = 0 if left_path < 0 else left_path
            right_path_sum = 0 if right_path < 0 else right_path

            path_sum = root.val + max(left_path_sum, right_path_sum)
            maximum = max(maximum, root.val + left_path_sum + right_path_sum)
            return path_sum
        
        search(root)
        return maximum