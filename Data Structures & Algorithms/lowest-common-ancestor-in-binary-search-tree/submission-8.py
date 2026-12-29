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
   
        while root:
            if root.val > big:
                root = root.left 
            elif small > root.val:
                root = root.right
            else:
                return root
        



