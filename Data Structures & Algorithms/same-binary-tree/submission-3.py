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

      
        queue = deque()
        queue.append((p,q))
        
        while queue: 
            root1, root2,= queue.popleft()


            if root1 is not None and root2 is not None and root1.val == root2.val:
                #get left
                if root1.left and root2.left:
                    queue.append((root1.left,root2.left))
                elif root1.left or root2.left:
                    return False

                #get right
                if root1.right and root2.right:
                    queue.append((root1.right,root2.right))
                elif root1.right or root2.right:
                    return False

            elif root1 is None and root2 is None:
                continue
            else: 
                return False
        return True
       
   

