# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root
        mini, maxi = min(p.val, q.val), max(p.val, q.val)

        while cur:
            if cur.val < mini < maxi:
                cur = cur.right
            elif cur.val > maxi > mini:
                cur = cur.left
            else:
                return cur