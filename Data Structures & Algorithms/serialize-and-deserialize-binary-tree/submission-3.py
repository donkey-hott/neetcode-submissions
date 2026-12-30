# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import json

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        st, values = [root], []

        while st:
            n = st.pop()

            if not n:
                values.append(None)
            else:
                values.append(n.val)
                st.append(n.right)
                st.append(n.left)
        
        return json.dumps(values)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        nodes = json.loads(data)
        length = len(nodes)
        i = 0

        def build():
            nonlocal i, length

            if i >= length: return None

            val = nodes[i]
            node = TreeNode(val) if val is not None else None
            i += 1

            if node:
                node.left = build()
                node.right = build()
            return node
        
        return build()
