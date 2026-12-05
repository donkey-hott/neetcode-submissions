# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        # find the middle
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        
        # separate two halves
        second = slow.next
        prev = slow.next = None
        
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        first, second = head, prev

        while second:
            tmpFirst, tmpSec = first.next, second.next

            first.next = second
            second.next = tmpFirst

            first = tmpFirst
            second = tmpSec