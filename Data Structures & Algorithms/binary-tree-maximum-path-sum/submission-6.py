# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.global_max = root.val

        def dfs(node):
            if node is None:
                return 0
            max_left = max(dfs(node.left), 0)
            max_right = max(dfs(node.right), 0)

            # Can't extend this upward, but check if it's the best overall
            self.global_max = max(self.global_max, node.val + max_left + max_right)

            # What we return to the parent: one direction only
            return node.val + max(max_left, max_right)

        dfs(root)
        return self.global_max


        