# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        positions = {v: i for i, v in enumerate(inorder)}
        pre_index = 0

        def build(left, right):
            nonlocal pre_index
        
            # Base case
            if left > right:
                return None

            # Create next node
            root = TreeNode(preorder[pre_index])
            pre_index += 1

            # Find its position in inorder
            index = positions[root.val]

            # Recursively construct children
            root.left = build(left, index - 1)
            root.right = build(index + 1, right)

            return root

        return build(0, len(inorder) - 1)



