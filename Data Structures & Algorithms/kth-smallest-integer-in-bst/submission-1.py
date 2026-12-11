# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def search(root: Optional[TreeNode]) -> int:
            nonlocal k
            if not root: return - 1

            res = search(root.left)
            if res >= 0: return res

            k -= 1
            if k == 0:
                return root.val
            
            return search(root.right)
        return search(root)
            

            

