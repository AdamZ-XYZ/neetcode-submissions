# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        small = min(p.val,q.val)
        big = max(p.val,q.val)

        
        result = None
        current = root
        while result is None:
            
            if small < current.val > big:
                current = current.left 
            elif small > current.val < big:
                current = current.right
            else:
                return current
        



