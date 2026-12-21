# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        import heapq
        heap = []
        head = None

        for i,listx in enumerate(lists):
                if listx is not None:
                    entry = (listx.val,i,listx)
                    heapq.heappush(heap,entry)
        

        while heap:
            
            value, index, node = heapq.heappop(heap)
            if not head:
                head = node
                current = head
            else: 
                current.next = node
                current = current.next

            if current.next: 
                heapq.heappush(heap, (current.next.val, index, current.next))

        return head
        
    

        




