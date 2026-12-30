# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, lim):
            if not node:
                return 0
            if node.val >= lim:
                left = dfs(node.left, node.val)
                right = dfs(node.right, node.val)
                return 1 + left + right
            else:
                left = dfs(node.left, lim)
                right = dfs(node.right, lim)
                return left + right

        return dfs(root, root.val)

            
            
        