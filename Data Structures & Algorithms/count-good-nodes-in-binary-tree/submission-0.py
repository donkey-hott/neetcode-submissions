# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        nodes = 0

        def search(root: TreeNode, prev: TreeNode):
            if not root: return None
            nonlocal nodes

            if root.val >= prev.val: 
                nodes += 1
                prev = root
            
            search(root.left, prev)
            search(root.right, prev)

        search(root, root)
        return nodes