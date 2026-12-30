# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        counter = 0
        

        def inOrderTraversal(root):

            found = None
            nonlocal counter

            #Recursive
            if root.left:
                found = inOrderTraversal(root.left)
            
            if found is not None:
                return found
        
            counter+=1

            if counter == k:
                return root.val

           

            if root.right:
                found = inOrderTraversal(root.right)
            

            if found is not None:
                return found
            
            

 
        result = inOrderTraversal(root)
    

        return result
        

