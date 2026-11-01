# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        diff = 0

        def dfs(cur_node):
            if cur_node is None:
                return 0

            left = dfs(cur_node.left)
            right = dfs(cur_node.right)
            max_node = max(left, right)
            min_node = min(left,right)
            if left == -1 or right == -1 or (max_node -  min_node) > 1:
                return -1
            

            return 1 + max_node
    
        
        return dfs(root) != -1
        