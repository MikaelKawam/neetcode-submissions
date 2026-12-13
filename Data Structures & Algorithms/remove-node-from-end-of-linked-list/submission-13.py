class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        nodes = []
        dumb = head
        while dumb:
            nodes.append(dumb)
            dumb = dumb.next

        removeIdx = len(nodes) - n
        
        if removeIdx == 0:
            return head.next
        else:
            nodes[removeIdx - 1].next = nodes[removeIdx].next
        
        return head