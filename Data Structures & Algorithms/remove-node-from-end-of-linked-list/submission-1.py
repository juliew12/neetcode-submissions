# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #handle edge cases
        if head is None or (head.next is None and n == 1):
            return None

        totalNodeCount = 0
        current = head

        #first traversal to get the total number nodes
        while current:
            totalNodeCount += 1
            current = current.next

        #calculate the node to stop right before the node
        nthNode = totalNodeCount - n

        #check if the node to remove is the head
        current = head
        if nthNode == 0:
            head = current.next
            return head
            
        #second traversal: to perform the removal
        count = 0
        while current:
            count += 1
            if count == nthNode:
                current.next = current.next.next
                return head
            
            current = current.next

        