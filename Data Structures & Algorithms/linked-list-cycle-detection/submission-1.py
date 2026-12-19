# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if head is None:
            return False

        sonic, tails = head, head
        
        def move(node,steps):
            for i in range(steps):
                if node.next is not None:
                    node = node.next
                else: return -1
            return node

        sonic = move(sonic,2)
        
        while sonic != tails and sonic != -1:
            sonic = move(sonic,2)
            tails = move(tails,1)
        
        if sonic == -1:
            return False

        if sonic == tails:
            return True