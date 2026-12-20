# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        #Find middle
        sonic = head
        tails = head

        while sonic.next is not None and sonic.next.next is not None: 
            sonic = sonic.next.next
            tails = tails.next

        mid = tails
        print(mid.val)

        #Reverse second half
        start2 = mid.next
        mid.next = None

        current = start2
        prev = None 
          

        #at A and B exists
        while current is not None:
            next_node = current.next 
            current.next = prev
            prev = current
            current = next_node
    
        pointer2 = prev
        pointer1 = head

        #Alt Merge
        while pointer1 is not None and pointer2 is not None:
            keep = pointer1.next
            pointer1.next = pointer2
            pointer1 = keep
            keep2 = pointer2.next
            pointer2.next = pointer1
            pointer2 = keep2

        
            
           




        return None


        

        


            
            
 
