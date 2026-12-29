# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        queue = deque()
        queue.append((root,float('inf'),float('-inf')))
        
        while queue:

            current,upper,lower = queue.popleft()
            
            if current:

                if not (lower < current.val < upper):
                    return False

                if current.left and current.val > current.left.val:
                    queue.append((current.left,current.val,lower))
                elif current.left:
                    return False
                
                

                if current.right and current.val < current.right.val:
                    queue.append((current.right, upper, current.val))
                elif current.right:
                    
                    return False
           


        return True

            