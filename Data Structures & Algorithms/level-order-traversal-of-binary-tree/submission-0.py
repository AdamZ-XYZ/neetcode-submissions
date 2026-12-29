# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
from collections import defaultdict

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        queue = deque()
        level = 1
        result = defaultdict(list)
        
        queue.append((root,0))
        
        while queue:

            current, level = queue.popleft()

            if current:
                result[level].append(current.val)

                if current.left:
                    queue.append((current.left,level+1))
                
                if current.right:
                    queue.append((current.right,level+1))
        
        return list(result.values())