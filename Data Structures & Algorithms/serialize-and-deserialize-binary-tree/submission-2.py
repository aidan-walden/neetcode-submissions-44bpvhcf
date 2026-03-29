# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        print("serialize")
        if not root:
            return ""

        enc_result = []

        def _build_array(root: Optional[TreeNode], level: int):
            nonlocal enc_result
            
            if len(enc_result) < level + 1:
                enc_result.append([root.val if root else None])
            else:
                enc_result[level].append(root.val if root else None)

            if not root:
                return

            _build_array(root.left, level + 1)
            _build_array(root.right, level + 1)

        _build_array(root, 0)

        import json
        return json.dumps(enc_result)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        print("deserialize")
        import json

        flat = None

        try:
            flat = json.loads(data)
        except:
            return None

        if len(flat) == 0:
            return None

        root = TreeNode(flat[0][0])

        if len(flat) == 1:
            return root

        curr_level = 1
        last_level_nodes = [root]
        while curr_level < len(flat):
            i = 0
            this_level_nodes = []
            for node in last_level_nodes:
                if node is None:
                    continue
                new_left = TreeNode(flat[curr_level][i]) if flat[curr_level][i] is not None else None
                new_right = TreeNode(flat[curr_level][i + 1]) if flat[curr_level][i + 1] is not None else None
                node.left = new_left
                node.right = new_right
                this_level_nodes.append(new_left)
                this_level_nodes.append(new_right)
                i += 2
            last_level_nodes = this_level_nodes
            curr_level += 1
        return root
            

        

        