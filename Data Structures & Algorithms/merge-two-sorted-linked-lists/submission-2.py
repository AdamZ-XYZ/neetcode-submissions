# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        if list1 is None and list2 is None:
            return None
        
        if list1 is None or list2 is None:
            return list1 or list2

        lowest, alt = (list1, list2) if list1.val < list2.val else (list2,list1)
        start = lowest
        
        while lowest.next is not None and alt is not None:

            if lowest.next.val < alt.val:
                lowest = lowest.next
            else:
                preserve = lowest.next
                lowest.next = alt
                lowest = alt
                alt = preserve

        if lowest.next is None and alt:
                lowest.next = alt
    
        return start

         

            
            
        

        


