# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        '''
        -optimized solution: Slow and fast pointer
        -slow pointer is shifted by 1
        -fast pointer is shifted by 2
        -if both pointers meet at the same position,
        there must be a cycle
        
        1->2->3->4->2
        s      f
        '''

        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True

        
        return False


