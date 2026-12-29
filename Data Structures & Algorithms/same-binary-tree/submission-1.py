# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        #Level order traversal
        # Go level, check level, move next, record nulls.
        # need to use queues

      

        tree1 = []
        root = p

        q1 = deque()
        q1.append(root)

        while q1:
            root = q1.popleft()
            if root is not None:
                tree1.append(root.val)
            else:
                continue
           
            if root.left or root.right:
                if root.left:
                    q1.append(root.left)
                else: 
                    tree1.append(-101)
                
                if root.right:
                    q1.append(root.right)
                else:
                    tree1.append(-102)

        tree2 = []
        root = q

        q2 = deque()
        q2.append(root)

        while q2:
            root = q2.popleft()
            if root is not None:
                tree2.append(root.val)
            else:
                continue
            

            if root.left or root.right:
                if root.left:
                    q2.append(root.left)
                else: 
                    tree2.append(-101)
                
                if root.right:
                    q2.append(root.right)
                else:
                    tree2.append(-102)

   
        return tree1 == tree2
   


        



            


        #base case: go up 1, right