# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        prev = None 
        current = head
    
        while current is not None:
            
            next_node = current.next 
            #print("next: ",next_node.val)
            current.next = prev
            if prev != None:
                print("prev: ", prev.val)
            else: 
                print(None)
            prev = current

            
            current = next_node
            #print("Current: ",current.val)
        
        print(prev)
        return prev


             

              
              
         
                

        