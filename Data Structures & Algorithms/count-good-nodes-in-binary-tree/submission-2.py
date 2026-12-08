# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        nodes = 0
        st = [(root, root)]

        while st:
            n, prev = st.pop()

            if n.val >= prev.val:
                nodes += 1
                prev = n
            
            if n.right: st.append((n.right, prev))
            if n.left: st.append((n.left, prev))
        return nodes