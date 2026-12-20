# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hm = defaultdict(int)

        for k, v in enumerate(inorder):
            hm[v] = k
        
        p_idx = 0
        def build(left: int, right: int):
            if left > right: return None
            nonlocal p_idx

            val = preorder[p_idx]
            m = hm[val]
            node = TreeNode(val)
            p_idx += 1
            node.left = build(left, m - 1)
            node.right = build(m + 1, right)
            return node

        return build(0, len(inorder) - 1)