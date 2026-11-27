# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        if self.same_tree(root, subRoot):
            return True
        return (self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot))
    
    def same_tree(self, r, s):
        if not r and not s:
            return True
        if s and r and s.val == r.val:
            return (self.same_tree(r.right, s.right) and self.same_tree(r.left, s.left))
        return False
            
            

        
        