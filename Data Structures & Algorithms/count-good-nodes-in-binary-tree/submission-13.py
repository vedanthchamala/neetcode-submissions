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
            good = 0
            if node.val >= lim:
                good = 1
            left = dfs(node.left, max(lim, node.val))
            right = dfs(node.right, max(lim, node.val))
            return good + left + right


        return dfs(root, root.val)

            
            
        