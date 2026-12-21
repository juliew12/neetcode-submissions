# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        '''

        1->2->3->4-  >5->6->7->8
        1->2->3->4    5<-6<-7<-8

        1. Understand:
          -input: the head of the linked list
          -output: the head of the reordered linked list
          -core logic: imagine that we have 2 lists we need to merge
        
        '''
        #1. If we only have 1 or 2 nodes, there is no merging needed
        if not head.next or not head.next.next:
            return
        
        #2. Find the middle node in the list and split it
        # Note: use fast and slow pointer to do this
        mid = end = head

        '''
        1->2->3
        1->2  None<-3<-4
        
        1->2->3->4   5<-6<-7<-8
          p1                p2
    
        '''

        while end.next and end.next.next:
            mid = mid.next
            end = end.next.next
        
        #setting the start of the second half
        p2 = mid.next 
        mid.next = None

        #reverse
        prev = None
        while p2 and p2.next:
            temp = p2.next
            p2.next = prev
            prev = p2
            p2 = temp

        p2.next = prev

        p1 = head

        while p1 and p2:
            p1next = p1.next
            p2next = p2.next

            p1.next = p2
            p2.next = p1next

            p1 = p1next
            p2 = p2next


        

        


        
        