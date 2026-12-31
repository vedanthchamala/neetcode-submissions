# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def dfs(node):
            if not node:
                return True
            left = self.height(node.left)
            right = self.height(node.right)
            if abs(left - right) > 1:
                return False
            left = dfs(node.left)
            right = dfs(node.right)
            return left and right
        return dfs(root)
        
        

    def height(self, node):
        if not node:
            return 0 
        left = self.height(node.left)
        right = self.height(node.right)
        return 1 + max(left, right)

        