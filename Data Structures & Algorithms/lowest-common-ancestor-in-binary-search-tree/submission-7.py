# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        big = max(p.val,q.val)
        small = min(p.val,q.val)
        current = root
        
        while current:
            
            if current.val > big:
                current = current.left 
            elif small > current.val:
                current = current.right
            else:
                return current
        



