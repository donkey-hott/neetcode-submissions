# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. Find the second half
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # 2. Detach the second half from the first one
        second = slow.next
        prev = slow.next = None

        # 3. Reverse the second half
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        # 4. Merge the second half into the first one

        first, second = head, prev

        while second:
            tmpF, tmpS = first.next, second.next
            
            first.next = second
            second.next = tmpF

            first = tmpF
            second = tmpS

