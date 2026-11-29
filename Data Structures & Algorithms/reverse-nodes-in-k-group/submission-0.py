# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]

        tc: o(n)
        sc: o(1)
        """
        if not head:
            return
        count = 1
        dummy = ListNode(next=head)
        end = cur = head
        old_tail = dummy
        while True:
            while count < k and end is not None:
                end = end.next
                count += 1
            if end is None:
                break
            new_tail = cur
            boundary = end.next
            prev = boundary
            while cur != boundary:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            old_tail.next = prev
            old_tail = new_tail
            count = 1
            end = boundary
        return dummy.next