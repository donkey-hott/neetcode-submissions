# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def search(node: Optional[TreeNode]) -> int:
            nonlocal diameter
            if not node: return 0

            left = search(node.left)
            right = search(node.right)
            diameter = max(diameter, left + right)
            return 1 + max(left, right)
            
        
        search(root)
        return diameter