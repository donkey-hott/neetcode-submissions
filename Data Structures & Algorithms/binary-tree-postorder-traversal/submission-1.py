# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        vals, st = [], []
        last, cur = None, root

        while cur or st:
            if cur:
                st.append(cur)
                cur = cur.left
            else:
                peek = st[-1]

                if peek.right and last is not peek.right:
                    cur = peek.right
                else:
                    vals.append(peek.val)
                    last = st.pop()
        return vals
