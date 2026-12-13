class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        count = 0
        dumb = head
        while dumb:
            count += 1
            dumb = dumb.next

        removeIdx = count - n
        
        if removeIdx == 0:
            return head.next
        else:
            node = head
            for _ in range(1, removeIdx):
                node = node.next
            node.next = node.next.next
        
        return head