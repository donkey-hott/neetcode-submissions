# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        mini, maxi = min(p.val, q.val), max(p.val, q.val)

        def search(n: Optional[TreeNode]) -> TreeNode:
            if n.val > maxi > mini:
                return search(n.left)
            if n.val < mini < maxi:
                return search(n.right)
            else:
                return n
        return search(root)