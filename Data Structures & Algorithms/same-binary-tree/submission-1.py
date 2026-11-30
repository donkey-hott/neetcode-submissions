# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        st = [(p, q)]

        while st:
            pn, qn = st.pop()

            if not pn and not qn:
                continue
            if not pn or not qn or pn.val != qn.val:
                return False
            
            st.append((pn.right, qn.right))
            st.append((pn.left, qn.left))

        return True