# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        new = dummy
        rem = 0
        while l1 or l2 or rem:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            tot = v1 + v2 + rem
            digit = 0
            if tot >= 10:
                digit = tot % 10
                rem = tot // 10
            else:
                digit = tot
                rem = 0
            new.next = ListNode(digit, None)
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            new = new.next
        return dummy.next




        