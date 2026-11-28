# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        groupPrev = ListNode(0, head)
        dummy = groupPrev

        while True:
            end = groupPrev
            for _ in range(k):
                end = end.next
                if not end:
                    return dummy.next
            nextGroup = end.next

            prev = nextGroup
            curr = groupPrev.next
            while curr != nextGroup:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            newTail = groupPrev.next
            groupPrev.next = end
            groupPrev = newTail

            




            


        