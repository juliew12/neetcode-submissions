# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''
        1. Understand(inputs, outputs, core logic, edge cases)
           -input: the head of the linked list
           -output: the head of the reversed linked list
           -core logic: keep traversing through the list and move each node's next pointer to be pointing to the prev's node
           -edge cases: empty linked list-> return null?
        2. Plan
           1. check for edge case(s): empty list
           2.
           curr = head
           prev = None
           in the loop:
             temp = curr.next
             curr.next = prev
             prev = curr
             curr = temp

        3. Implement

        '''

        if head is None:
            return None

        curr = head
        prev = None


        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev
        
        
        