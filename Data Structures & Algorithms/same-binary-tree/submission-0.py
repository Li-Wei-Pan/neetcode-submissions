# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #both sides are None
        if p is None and q is None:
            return True 


        #check one is None
        if p is None or q is None:
            return False
        

        #final check  base case
        if p.val != q.val:
            return False


    
        
        #compare the left side
        left_p = p.left
        left_q = q.left
        rec_left = self.isSameTree(left_p, left_q)

        #right
        right_p = p.right
        right_q = q.right
        rec_right= self.isSameTree(right_p, right_q)
        
        return (rec_left and rec_right)
        

        