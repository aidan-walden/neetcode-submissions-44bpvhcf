# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []

        def dfs(root: Optional[TreeNode]):
            if root is None:
                res.append("N")
                return
            res.append(str(root.val))
            dfs(root.left)
            dfs(root.right)

        dfs(root)

        return ",".join(res)
        
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        ds_data = data.split(",")

        if len(ds_data) == 0:
            return None
        if len(ds_data) == 1 and ds_data[0] == "N":
            return None

        self.i = 0

        def dfs(root: str) -> Optional[TreeNode]:
            if root == "N":
                self.i += 1
                return None
            node = TreeNode(int(ds_data[self.i]))
            self.i += 1
            node.left = dfs(ds_data[self.i])
            node.right = dfs(ds_data[self.i])

            return node

        
            
        return dfs(ds_data[self.i])


