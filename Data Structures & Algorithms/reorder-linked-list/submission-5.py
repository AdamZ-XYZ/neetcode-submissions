# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        #Every other one go to end of list
        #Make sure to sever previous as end
        #link
        current = head
        previous = None
        start = current
        next_nat = start.next

       #How do I terminate when list < 2 ? 
        if current.next is None or current.next.next is None:
            return None

        while current.next is not previous and current is not current.next:

            while current.next is not None: 
                previous = current
                current = current.next

    
            previous.next = None # Set new Tail
           

            start.next = current  # Nat.next = current, i.e 8
            current.next = next_nat # Next nat is the new start , 8 -> 4
            current = current.next # Current is the new start -> 4
            start = current # 4 = 4


            if start is not None and start.next is not None:
                next_nat = start.next  #this will become out of bounds
            else: 
                return None


        
        return None

            
            
 
