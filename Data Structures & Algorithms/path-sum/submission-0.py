# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def dfs(node, sum_so_far):
            if not node:
                return False
            
            sum_so_far += node.val

            if not node.left and not node.right:
                return sum_so_far == targetSum
            
            return dfs(node.left, sum_so_far) or dfs(node.right, sum_so_far)
        
        return dfs(root, 0)