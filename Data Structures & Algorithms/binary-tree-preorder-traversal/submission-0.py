# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []

        st, res = [root], []

        while st:
            n = st.pop()
            
            res.append(n.val)

            if n.right: st.append(n.right)
            if n.left: st.append(n.left)
        return res
