# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        #use a tuple to record if something is downstream of x or not

    
        queue = deque()
        queue.append((root,"0"))

        encode_p = None
        encode_q = None

        encode_store ={}

        while queue:

            if encode_p and encode_q:
                break

            current, encode = queue.popleft()
            encode_store[encode] = current
            
            if current and current.val == p.val:
                encode_p = encode
            

            if current and current.val == q.val:
                encode_q = encode
           

            if current:
                queue.append((current.left,encode+"0"))
                queue.append((current.right,encode+"1"))

        
  
        i = 0
        while i < min(len(encode_p),len(encode_q)) and encode_p[i] == encode_q[i]:
            i+= 1
        
     
        return encode_store[encode_p[:i]]
        



