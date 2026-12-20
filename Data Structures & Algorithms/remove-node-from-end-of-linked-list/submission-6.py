# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        diff = n
        sonic = head
        tails = head
        tails_prev = None
        n = n-1 

        #move sonic to end, keep tails at Sonic-n

        while sonic.next is not None and n != 0:
            sonic = sonic.next 
            n -= 1
   
        while sonic.next is not None:
            sonic = sonic.next
            tails_prev = tails
            tails = tails.next

        print(tails.val, sonic.val, diff)
   
      
        if tails_prev is None:
            head = tails.next
        else:
            tails_prev.next = tails.next
    

        return head

