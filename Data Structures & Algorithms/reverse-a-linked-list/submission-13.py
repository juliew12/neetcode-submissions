# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''
        1->2->3->4
        None<-1<-2<-3-<4
        Core logic: for each node, set its next to be the previous node
        '''
        prev = None
        curr = head
    

        if head is None:
            return None

        while curr:
           temp = curr.next
           curr.next = prev

           prev = curr
           curr = temp
          
        
        return prev



        