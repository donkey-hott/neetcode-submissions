# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        values = []

        def bfs(r: Optional[TreeNode]):
            if not root: return None
            q = deque([r])

            while len(q) > 0:
                ql = len(q)
                for i in range(ql):
                    n = q.popleft()

                    if i == ql - 1: values.append(n.val)
                    if n.left: q.append(n.left)
                    if n.right: q.append(n.right)
        bfs(root)
        return values

