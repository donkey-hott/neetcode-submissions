# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ans = float('-inf')

        def search(root: Optional[TreeNode]) -> int:
            if not root: return 0
            nonlocal ans
            maxLeft = max(0, search(root.left))
            maxRight = max(0, search(root.right))

            ans = max(ans, root.val + maxLeft + maxRight)

            return root.val + max(maxLeft, maxRight)
        search(root)
        return ans