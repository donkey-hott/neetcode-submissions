# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        p_st = [p] if p else []
        p_values = []

        while len(p_st) > 0:
            p_n = p_st.pop()
            if p_n:
                p_values.append(p_n.val)
            else:
                p_values.append(None)
                continue

            p_st.append(p_n.right)
            p_st.append(p_n.left)

        q_st = [q] if q else []
        q_values = []

        while len(q_st) > 0:
            q_n = q_st.pop()
            if q_n:
                q_values.append(q_n.val)
            else:
                q_values.append(None)
                continue

            q_st.append(q_n.right)
            q_st.append(q_n.left)
        return q_values == p_values