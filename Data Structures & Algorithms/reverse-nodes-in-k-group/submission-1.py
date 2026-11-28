# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        tail = head
        dummy = ListNode(0, head)
        group_prev = dummy
        while tail:
            start = tail
            for i in range(k):
                if tail is None:
                    return dummy.next
                tail = tail.next
            end = self.reverse(start, tail)
            start.next = tail
            group_prev.next = end
            group_prev = start
        return dummy.next


        return head
    def reverse(self, node, end):
        prev = None
        tail = node
        while tail and tail != end:    
            temp = tail.next
            tail.next = prev
            prev = tail
            tail = temp
        return prev

        