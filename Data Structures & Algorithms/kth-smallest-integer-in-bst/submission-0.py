# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        def inOrderTraversal(root,result):
          
            self.result = result
            #Recursive
            if root.left:
                inOrderTraversal(root.left,result)
           
            result.append(root.val)

            if root.right:
                inOrderTraversal(root.right, result)

        result = []

        inOrderTraversal(root,result)

        return result[k-1]
        

   
     

        
