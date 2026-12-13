class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)
        left , right = dummy, head

        for _ in range(0,n):
            right = right.next

        while left and right:
            left = left.next
            right = right.next

        left.next = left.next.next

        return dummy.next