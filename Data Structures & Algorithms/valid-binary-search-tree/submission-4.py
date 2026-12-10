# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def search(node: Optional[TreeNode], minV: int, maxV: int) -> bool:
            if not node: return True

            if not (minV < node.val < maxV): return False

            return search(node.left, minV, node.val) and search(node.right, node.val, maxV)
        return search(root, float('-inf'), float('inf'))