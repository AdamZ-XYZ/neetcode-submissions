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

        if list1.val < list2.val:
            lowest = list1
            alt = list2
            start = list1
        else: 
            lowest = list2
            alt = list1
            start = list2
        
        

        while lowest.next is not None and alt is not None:
            print(lowest.val)

            if lowest.next.val < alt.val:
                print("norm")
                lowest = lowest.next
            else:
                print("alt")
                preserve = lowest.next
                lowest.next = alt
                lowest = alt
                alt = preserve

        if lowest.next is None and alt:
                lowest.next = alt
    
        return start

         

            
            
        

        


