# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        def inOrderTraversal(root,result,k):
          
            if len(result) == k:
                return result

            self.result = result
            self.k = k
            #Recursive
            if root.left:
                inOrderTraversal(root.left,result,k)
           
            result.append(root.val)

            if root.right:
                inOrderTraversal(root.right, result,k)

        result = []

        inOrderTraversal(root,result,k)

        return result[k-1]
        

   
     

        
