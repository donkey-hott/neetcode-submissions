# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        st = [root]

        while st:
            n = st.pop()
            
            if n.val == subRoot.val and self._sameTree(n, subRoot):
                return True
            if n.right: st.append(n.right)
            if n.left: st.append(n.left)
        return False


    def _sameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        st = [(p, q)]

        while st:
            p_n, q_n = st.pop()

            if not p_n and not q_n:
                continue
            if not p_n or not q_n or p_n.val != q_n.val:
                return False
            
            st.append((p_n.right, q_n.right))
            st.append((p_n.left, q_n.left))
        return True