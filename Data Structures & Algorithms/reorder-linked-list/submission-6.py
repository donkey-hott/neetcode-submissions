# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. Find the middle point
        slow = fast = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        # 2. Detach first half from the second one
        second = slow.next
        slow.next = prev = None

        # 3. Revers the second half

        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        first, second = head, prev

        while second:
            tmp_f, tmp_s = first.next, second.next

            first.next = second
            second.next = tmp_f

            first = tmp_f
            second = tmp_s
        