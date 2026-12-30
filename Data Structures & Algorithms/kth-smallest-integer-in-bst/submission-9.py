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

            nonlocal counter

            if root is None:
                return None

        
            found = inOrderTraversal(root.left)        
            if found is not None:
                return found
        
            counter+=1
            if counter == k:
                return root.val
    
            return inOrderTraversal(root.right)
            

            
            
        return inOrderTraversal(root)
        

