# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        is_balanced = True
        def dfs(root: Optional[TreeNode]):
            if not root: return 0
            nonlocal is_balanced

            left_depth = dfs(root.left)
            right_depth = dfs(root.right)
            is_balanced = is_balanced and abs(left_depth - right_depth) <= 1
            return 1 + max(left_depth, right_depth)
        dfs(root)
        return is_balanced