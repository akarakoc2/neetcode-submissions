# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p and q:
            if p.val != q.val:
                return False
        elif p is None and q is None:
            return True
        else:
            return False
        

        left1,left2 = p.left, q.left
        right1, right2= p.right, q.right
        
        if left1 and left2:
            if left1.val != left2.val:
                return False
        elif left1 is None and left2 is None:
            pass
        else:
            return False
        
        if right1 and right2:
            if right1.val != right2.val:
                return False
        elif right1 is None and right2 is None:
            pass
        else:
            return False
                
        if left1 and left2:
            ans1 = self.isSameTree(left1, left2)
            if ans1 is False:
                return False

        if right1 and right2:
            ans2 = self.isSameTree(right1, right2)
            if ans2 is False:
                return False
                
        return True
        

        

    

        