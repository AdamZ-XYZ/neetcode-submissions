# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:


        def sameTree(p,q):
            queue = deque()
            queue.append((p,q))
            
            while queue: 
                root1, root2,= queue.popleft()

                if root1 and root2 and root1.val == root2.val:
                    #get left
                    queue.append((root1.left,root2.left))

                    #get right
                    queue.append((root1.right,root2.right))
        

                elif root1 is None and root2 is None:
                    continue
                else: 
                    return False
            return True
        
        #use previous solution when we find subroot:
        initialq = deque()
        initialq.append(root)
        
        #Fails to account for duplicate

        while initialq:
            current = initialq.popleft()
        
            if current and subRoot and current.val == subRoot.val:
                if sameTree(current,subRoot):
                    return True
        
            if current is not None:
                initialq.append(current.left)
                initialq.append(current.right)
            else: 
                continue
        return False
        
       