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
        
     #Move Sonic twice safely twice using while
        while sonic.next is not None and sonic.next.next is not None:
            sonic = sonic.next.next
            tails = tails.next

            if sonic == tails:
                return True

        return False